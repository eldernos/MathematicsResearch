# Exact Extremal Discrepancies of Automatic and Morphic Constants and the Fermat-Order Rational-Scaling Dichotomy

**Phase 42, Campaign VII — Mandatory Protected Wildcard Track `W1-W-Wildcard-Gemini` (Independent Gemini Exploratory Discovery)**

**Companion exact zero-float verifier:** [`scripts/phase42_wildcard_gemini.py`](../../scripts/phase42_wildcard_gemini.py) (1,817 exact `int`/`Fraction` checks; embedded zero-float AST audit `PASS`).

> **Epistemic caveat.** **Cross-provider AI review is not independent human peer review.** Every theorem below carries an explicit evidence classification (`Paper proof`, `Finite certificate`, `External input`, `Conditional`, `Open`). Finite certificates verify only the stated finite inequalities and finite-automaton tables; all asymptotic and universal statements rest on the written proofs in §§1–6. All literature and priority assessments are provisional pending independent human peer review and comprehensive bibliographic search.

---

## §6 Research Header

1. **Exact target theorem.** Establish a general **Finite-Depth Extremal-Endpoint Principle** (Theorem 1) reducing the exact limiting extreme discrepancy $D_\infty(x; b) = \lim_{N \to \infty} D_N(x; b)$ of any linearly recurrent subshift constant to a finite cylinder-endpoint optimization, and use it to derive:
   - the exact closed-form base-$b$ discrepancy and three-regime phase transition for the Prouhet–Thue–Morse constant $\tau_b$, Mahler's binary-partition reciprocal $Y_b = 1/X_b$ (`EA-25` / `GF-32`), and all two-digit Thue–Morse constants (Theorem 2);
   - the complete **Fermat-order rational-scaling dichotomy** for $Y_b / d$ and $\tau_b / d$ across all coprime denominators $d$, showing that the single fixed transcendental constant $Y_b$ attains $\inf_{\gcd(d,b)=1} D_\infty(Y_b/d; b) = 0$ and $\sup_{\gcd(d,b)=1} D_\infty(Y_b/d; b) = 1$ at finite-state dimension $0$ and outside $K_b$ (Theorem 3);
   - the exact finite normality orders and exact base-$b$ discrepancies of the Rudin–Shapiro constant $\rho_b$ and the regular paperfolding constant $P_b$ for all $b \ge 2$ (Theorem 4);
   - the exact rational base-$b$ discrepancy $D_\infty(\Phi_b; b) = 1 - 1/b$ for the Fibonacci word constant $\Phi_b$ for all $b \ge 2$ (Theorem 5).
2. **Established inputs.** `GF-29` (universal discrepancy upper bound $D^+(x; b) \le 2/b^L$ for $L$-normal numbers), `GF-32` / `EA-25` (Mahler reciprocal identity $Y_b = 1/X_b = \prod_{j \ge 0}(1 - b^{-2^j}) = \sum_{m \ge 0} (-1)^{s_2(m)} b^{-m}$, simple normality of $Y_2, Y_3$, nonnormality and discrepancy brackets for $Y_b$), `GF-30` / Phase 41 Track Q (rational-scaling digit laws on quadratic theta series, motivating the contrasting dense automatic scaling problem). Classical external inputs used only for transcendence commentary and finite-state dimension: Mahler (1929) / Dekking (1977) (transcendence of $\tau_b$, $Y_b$), Adamczewski–Bugeaud (2007) (transcendence of non-eventually-periodic automatic/Sturmian numbers), Bourke–Hitchcock–Vinodchandran (2005) (aligned block-entropy characterization of finite-state dimension $\operatorname{Dim}_{FS}$). All five main discrepancy and scaling theorems are self-contained without external inputs.
3. **Decisive obstruction.** For dense automatic and morphic constants (linear subword complexity $p(n) = O(n)$, zero topological entropy), the limiting orbit measure $\nu = \pi_* \mu$ is a **continuous singular (Cantor-type) measure** supported on a totally disconnected fractal set, not a finite atomic measure as in lacunary Euler/theta series. Computing $D_\infty(x; b) = \max_{t \in [0, 1]}(F(t) - t) - \min_{t \in [0, 1]}(F(t) - t)$ therefore appears to require maximizing a nowhere-differentiable fractal function $g(t) = F(t) - t$ over a continuum of points; simultaneously, dividing a dense automatic constant $Y_b$ or $\tau_b$ by an integer $d$ introduces unbounded long-range carry propagation modulo $d$ across every scale.
4. **Proposed approach.**
   - *Extremal-endpoint collapse (Theorem 1):* Whenever every legal word $u$ of length $L > L_0$ has cylinder measure $\mu([u]) \ge b^{-(L-1)}$, the excess function $g(t) = F(t) - t$ is monotonically trapped between its cylinder endpoints on every $L_0$-cylinder $[a_w, b_w]$. Thus the continuum optimization collapses exactly to the finite set of extremal words $\{a_w, b_w : w \in \mathcal{L}_{L_0}(X)\}$, whose exact values are computed by order-preserving morphisms (Thue–Morse, Rudin–Shapiro, Fibonacci) or $2$-adic greedy recursion (Paperfolding).
   - *Rational-scaling dichotomy (Theorem 3):* Encode the signed partial sums $T_n(x) = \sum_{j=0}^{n-1} (-1)^{t_j} x^{n-1-j}$ on the pure squaring cycle $c_0, \dots, c_{m-1}$ of $b \bmod d$. When no prime $p \mid d$ has dyadic multiplicative order $\mathrm{ord}_p(b) = 2^r$, the induced digit-append maps $F_0, F_1$ are bijections whose explicit group commutator $C = [F_1 F_0^{-1}, F_0 F_1 F_0^{-2}]$ translates $\vec{y} \mapsto \vec{y} - 2(-1)^t \mathbf{1}$, forcing exact uniform $d$-fold tiling of the limit measure. Conversely, when every prime $p \mid d$ has dyadic order, $d \mid D_k(b) = \prod_{j=0}^{k-1}(b^{2^j} - 1)$ triggers an exact product cancellation $b^{2^k-1} Y_b / d = m Y_{b^{2^k}}$ that destroys equidistribution and drives $D_\infty \to 1$.
5. **Independent alternative approach.** Exact finite-precision symbolic cylinder-tree branch-and-bound at depths $L = 16, 20$ using outward-rounded `fractions.Fraction` intervals for every legal cylinder endpoint; direct enumeration of the finite Schreier graphs of $(F_0, F_1)$ on complete strongly connected components for small non-dyadic-order pairs $(b, d)$; and Faddeev–LeVerrier exact characteristic polynomials in $\mathbb{Z}[\omega]$ for transfer matrices modulo $3$ (used to falsify our initial Paperfolding $P_2/3$ conjecture).
6. **Weakest sufficient new result.** Establishing the exact closed-form binary discrepancy $D_\infty(\tau_2; 2) = D_\infty(Y_2; 2) = Y_2$ (a transcendental fixed point replacing `GF-32`'s bracket $[1/4, 14/15]$) together with the finite-depth endpoint criterion (Theorem 1). The full package goes substantially further, delivering exact closed-form discrepancies across all bases $b \ge 2$ for five classical families plus the Fermat-order scaling dichotomy and full-span zero-dimension spectrum.
7. **Evidence classification.**
   - **Paper proof:** Theorem 1 (Lemma 1.1, Theorem 1.2, Corollary 1.3), Theorem 2 (analytic proofs for all $b \ge 3$ and algebraic endpoint identities for all $b \ge 2$), Theorem 3 (Parts A, B, Corollary 3.3), Theorem 4 (analytic frequency floors, order-preserving / $2$-adic extremizer proofs, quartic Mahler equation, monotonicity for $b \ge 3$), Theorem 5 (universal Sturmian bound $1 - 1/b$ and exact $\mathbb{Q}(\sqrt{5})$ Fibonacci theorem), and the spectral-radius proof resolving $P_2 / 3$ in §6.2.
   - **Finite certificate:** [`scripts/phase42_wildcard_gemini.py`](../../scripts/phase42_wildcard_gemini.py) (1,817 exact zero-float checks certifying all finite cylinder-separation audits at $b = 2$ and $b = 3$ in Theorems 2, 4, 5, the commutator and complete SCC uniformity tests and Fermat-order one-frequencies in Theorem 3, the Christoffel rational-limit spikes in §6.1, and the Faddeev–LeVerrier $\mathbb{Z}[\omega]$ factorization in §6.2).
   - **External input:** Transcendence of $\tau_b, Y_b, \rho_b, P_b, \Phi_b$ (Mahler 1929; Dekking 1977; Adamczewski–Bugeaud 2007) and block-entropy characterization of $\operatorname{Dim}_{FS}$ (Bourke–Hitchcock–Vinodchandran 2005).
   - **Conditional:** None.
   - **Open:** Exact characterization of the Sturmian plateau set $\{\alpha \in (0, 1) \setminus \mathbb{Q} : D_\infty(x_{\alpha, 2}; 2) = 1/2\}$; complete rational-scaling dichotomy for $\rho_b / d$ and $P_b / d$ across all $d$; exact discrepancy formula for mixed Fermat/non-Fermat denominators $d = d_{\mathrm{F}} d_{\mathrm{nf}}$ on $Y_b / d$; normality and $D^+ < 1$ of Mahler's binary partition constant $X_b = 1/Y_b$ (`EA-26`).

---

## §W3 Opportunity-Selection Record

1. **What mathematical structure was noticed?**
   In a linearly recurrent subshift $(X, S, \mu)$ embedded in $[0, 1)$ by radix expansion $\pi(\omega) = \sum_{n \ge 1} \omega_n b^{-n}$, cylinder measures decay only polynomially ($\mu([u]) \ge C |u|^{-1}$), whereas base-$b$ cylinder diameters decay exponentially ($b^{-L}$). Once $L > L_0$, every cylinder measure strictly exceeds the diameter of its parent cylinder ($\mu([u]) \ge b^{-(L-1)}$), which forces the signed discrepancy function $g(t) = F(t) - t$ to achieve its global extrema strictly at the finite set of minimal and maximal cylinder endpoints of depth $L_0$. Simultaneously, on the Mahler–Thue–Morse product $Y_b = \prod_{j \ge 0} (1 - b^{-2^j}) = 1/X_b$, the finite polynomial truncations $T_n(x)$ obey $T_{2^k}(x) = \prod_{j=0}^{k-1}(x^{2^j} - 1)$, coupling division by $d$ directly to the $2$-adic structure of $\mathrm{ord}_p(b)$ (Fermat-number primes in base $2$).
2. **Which existing project theorem may apply?**
   `GF-32` / `EA-25` established $Y_b = 1/X_b \notin K_b$, base-$2$/base-$3$ simple normality, and discrepancy brackets $[1/4, 14/15]$ ($b = 2$) and $[2/9, 23/27]$ ($b = 3$, via Theorem A5.7); `GF-29` established the sharp bound $D^+(x; b) \le 2/b^L$ for $L$-normal numbers; and `GF-30` / Phase 41 Track Q studied rational scalings $a/d$ of lacunary quadratic theta series. None of these determined exact closed-form discrepancies for continuous singular automatic/morphic measures or the rational-scaling phase transition of dense automatic constants.
3. **Why is the question mathematically interesting?**
   Exact closed-form evaluations of limiting extreme discrepancy $D_\infty(x; b)$ for explicit transcendental constants with **continuous singular (non-atomic)** orbit measures are remarkably rare: prior exact discrepancies in the project (lacunary Euler/theta series, rational orbits, `GF-20`, `GF-30`, Phase 41 Track Q) all arise from finitely supported atomic measures, while dense automatic constants (`GF-32`) had only wide two-sided brackets. Here we discover:
   - a **self-referential transcendental fixed point**: $D_\infty(Y_2; 2) = Y_2$ (the binary discrepancy of Mahler's reciprocal equals itself!);
   - an arithmetic **Fermat-order phase transition** under rational division $Y_2 / d$: non-Fermat-order denominators shrink discrepancy by $1/d$ and preserve binary simple normality, whereas Fermat-order denominators ($3, 5, 15, 17, 51, 85, 255, 257, \dots$) collapse the infinite product, break binary simple normality, and drive discrepancy all the way to $1$ (with $1/2$ along $d = 2^{2^k} - 1$);
   - sharp **finite normality orders** at $\operatorname{Dim}_{FS} = 0$ with exact transcendental discrepancies for Rudin–Shapiro (order $3$, $(797 + \rho_2)/8192$) and Paperfolding (order $2$, $15/16 + P_2 - P_2^{(-1/3)}$), contrasting with the exact **rational** discrepancy $1 - 1/b$ of the Fibonacci word constant $\Phi_b$.
4. **What is known in the literature?**
   Allouche–Cosnard (1983) studied extremal elements of the Thue–Morse shift in connection with unimodal maps and iterations of $x \mapsto 1 - \mu x^2$ (identifying $S(\mathbf{t})$ and $\tau_2$ as extremal kneading coordinates). Mahler (1929) and Dekking (1977) proved transcendence of $\tau_b$ and $Y_b$; Adamczewski–Bugeaud (2007) proved transcendence of all non-periodic automatic and Sturmian real numbers. Word frequencies of Thue–Morse, Rudin–Shapiro, Paperfolding, and Sturmian words are classical (Queffélec 2010; Allouche–Shallit 2003), and Bugeaud (2012, *Distribution Modulo One and Diophantine Approximation*) surveys normality and discrepancy of automatic numbers. However, the Finite-Depth Extremal-Endpoint Principle for exact base-$b$ extreme discrepancy $D_\infty$, the explicit closed forms $D_\infty(\tau_b; b) = Y_b$, $D_\infty(Y_b; b)$ across all $b \ge 2$, $D_\infty(\rho_2; 2) = (797 + \rho_2)/8192$, $D_\infty(P_2; 2) = 15/16 + P_2 - P_2^{(-1/3)}$, $D_\infty(\Phi_b; b) = 1 - 1/b$, and the Fermat-order commutator/cancellation dichotomy for $Y_b / d$ appear to be new (provisional pending human literature verification).
5. **What is the strongest plausible new theorem?**
   The unified five-theorem package proved below: Theorem 1 (general finite-depth reduction), Theorem 2 (universal $(b, \Delta)$ Thue–Morse law and three-regime $Y_b$ law), Theorem 3 (complete Fermat-order rational-scaling dichotomy + full-span $[0, 1]$ zero-dimension spectrum), Theorem 4 (exact orders and exact discrepancies for Rudin–Shapiro $\rho_b$ and Paperfolding $P_b$ in all bases $b \ge 2$), and Theorem 5 (exact rational discrepancy $1 - 1/b$ for Fibonacci $\Phi_b$ in all bases $b \ge 2$).
6. **What is the weakest useful intermediate result?**
   Proving Theorem 1 and applying it to base-$2$ Thue–Morse to establish $D_\infty(\tau_2; 2) = D_\infty(Y_2; 2) = Y_2 \approx 0.350183865439\dots$, sharpening `GF-32`'s $[1/4, 14/15]$ to an exact identity.
7. **What mathematical obstacle remains?**
   Three natural frontiers remain open after this note: (i) exact characterization of which irrational slopes $\alpha \in (0, 1)$ lie on the Sturmian discrepancy plateau $D_\infty(x_{\alpha, 2}; 2) = 1/2$ versus spiking above $1/2$ near rationals; (ii) extending Theorem 3's commutator equidistribution from Thue–Morse to arbitrary $k$-automatic sequences (such as $\rho_b / d$ and $P_b / d$, where §6.2 already resolves $P_2 / 3$ via an algebraic transfer matrix in $\mathbb{Z}[\omega]$); and (iii) mixed denominators $d = d_{\mathrm{F}} d_{\mathrm{nf}}$ combining Fermat-order and non-Fermat-order prime factors.
8. **Can the proposed route be tested or falsified quickly?**
   Yes — and it **was** immediately stress-tested and three tempting sub-hypotheses were swiftly falsified (§6): (1) a conjectured interval plateau $D_\infty(x_{\alpha, 2}; 2) = 1/2$ for Sturmian numbers was falsified by Christoffel rational-limit spikes ($2/3, 4/7, 16/31 > 1/2$); (2) an apparent empirical non-convergence of $f_1(P_2/3; N)$ was falsified and completely explained by the exact $\mathbb{Z}[\omega]$ eigenvalue $\lambda_1 = 1 - \omega$ of modulus $\sqrt{3} < 2$; (3) a 40-bit coincidence $n_+ = -10/3 \in \mathbb{Z}_2$ for the Rudin–Shapiro maximizer was falsified at 100 bits, leading directly to the exact symbolic extremizer $\mathtt{ACABDBDCDBABDB} \cdot M_D$.

---

## 1. The Finite-Depth Extremal-Endpoint Principle

For $x \in \mathbb{R}$ and an integer radix $b \ge 2$, the base-$b$ extreme (unanchored) interval discrepancy of the first $N$ shifts $\{b^n x\} \in [0, 1)$ ($0 \le n < N$) is
$$
D_N(x; b) := \sup_{0 \le u < v \le 1} \left| \frac{1}{N} \#\bigl\{0 \le n < N : \{b^n x\} \in [u, v)\bigr\} - (v - u) \right|,
$$
with $D^+(x; b) := \limsup_{N \to \infty} D_N(x; b)$, $D^-(x; b) := \liminf_{N \to \infty} D_N(x; b)$, and $D_\infty(x; b) := \lim_{N \to \infty} D_N(x; b)$ whenever the limit exists.

### Lemma 1.1 (Limit discrepancy of atomless orbit measures — `Paper proof`)

Suppose the empirical orbit measures $\mu_N := \frac{1}{N} \sum_{n=0}^{N-1} \delta_{\{b^n x\}}$ converge weakly on $[0, 1]$ to a Borel probability measure $\nu$ on $[0, 1)$ with **no atoms** (i.e. $\nu(\{t\}) = 0$ for every $t \in [0, 1)$). Define the continuous cumulative distribution function $F(t) := \nu([0, t))$ and the signed excess function $g(t) := F(t) - t$ on $[0, 1]$ (with $F(0) = 0$, $F(1) = 1$). Then:

1. $D_\infty(x; b)$ exists and equals
   $$
   D_\infty(x; b) = D(\nu) := \sup_{0 \le u < v \le 1} \bigl|\nu([u, v)) - (v - u)\bigr| = \max_{t \in [0, 1]} g(t) - \min_{t \in [0, 1]} g(t).
   $$
2. $D(\nu)$ equals the circle-arc discrepancy $\sup_{I \subset \mathbb{T}} |\nu(I) - |I||$ over all arcs $I$ of $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, and is therefore identically invariant under circle rotations $t \mapsto \{t + c\}$ ($c \in \mathbb{R}$) and reflection $t \mapsto \{1 - t\}$.

**Proof.** Let $F_N(t) := \mu_N([0, t))$. Because $\nu$ has no atoms, every $t \in [0, 1]$ is a continuity point of $F$, so $F_N(t) \to F(t)$ pointwise on $[0, 1]$. Since $F_N$ and $F$ are nondecreasing on the compact interval $[0, 1]$ and $F$ is continuous, Pólya's theorem gives uniform convergence $\varepsilon_N := \sup_{t \in [0, 1]} |F_N(t) - F(t)| \to 0$. For all $0 \le u < v \le 1$,
$$
\bigl|(\mu_N([u, v)) - (v - u)) - (g(v) - g(u))\bigr| = \bigl|(F_N(v) - F(v)) - (F_N(u) - F(u))\bigr| \le 2 \varepsilon_N,
$$
so $|D_N(x; b) - \sup_{0 \le u < v \le 1} |g(v) - g(u)|| \le 2\varepsilon_N \to 0$. Since $g$ is continuous on $[0, 1]$, $\sup_{0 \le u < v \le 1} |g(v) - g(u)| = \max_{t \in [0, 1]} g(t) - \min_{t \in [0, 1]} g(t)$, proving (1).

For (2), if $I \subset \mathbb{T}$ is a wrap-around arc $[v, 1) \cup [0, u)$ with $0 < u \le v < 1$, its complement in $[0, 1)$ is the ordinary interval $J = [u, v)$, and $|\nu(I) - |I|| = |(1 - \nu(J)) - (1 - |J|)| = |\nu(J) - |J||$. Thus the supremum over all circle arcs coincides with the supremum over all subintervals of $[0, 1)$, making $D(\nu)$ invariant under every isometry of $\mathbb{T}$. $\square$

### Theorem 1.2 (Finite-Depth Extremal-Endpoint Principle — `Paper proof`)

Let $b \ge 2$ be an integer, and let $(X, S, \mu)$ be a uniquely ergodic subshift over $\mathcal{A} = \{0, 1, \dots, b - 1\}$ with language $\mathcal{L}_L(X)$ of legal words of length $L$. Assume that the radix map $\pi(\omega) := \sum_{n=1}^\infty \omega_n b^{-n}$ is injective on $X$ (in particular $X$ contains no eventually constant sequences $0^\infty$ or $(b-1)^\infty$) and that the pushforward probability measure $\nu := \pi_* \mu$ has no atoms.

Suppose there exists an integer $L_0 \ge 1$ such that for every integer $L > L_0$ and every legal word $u \in \mathcal{L}_L(X)$,
$$
\mu([u]) \ge b^{-(L - 1)}. \tag{$\star$}
$$
For each $w \in \mathcal{L}_{L_0}(X)$, define the exact closed cylinder endpoints
$$
a_w := \min \pi([w]), \qquad b_w := \max \pi([w]).
$$
Then for every $w \in \mathcal{L}_{L_0}(X)$ and every $t \in [a_w, b_w]$,
$$
g(a_w) \le g(t) \le g(b_w).
$$
Consequently, for **every** point $x \in \pi(X)$,
$$
D_\infty(x; b) = \max_{w \in \mathcal{L}_{L_0}(X)} g(b_w) - \min_{w \in \mathcal{L}_{L_0}(X)} g(a_w),
$$
where $F(a_w) = \sum_{v \in \mathcal{L}_{L_0}(X),\, v <_{\mathrm{lex}} w} \mu([v])$ and $F(b_w) = \sum_{v \in \mathcal{L}_{L_0}(X),\, v \le_{\mathrm{lex}} w} \mu([v])$.

**Proof.** Because $\pi$ is injective on the compact set $X$ and preserves lexicographic order ($\omega <_{\mathrm{lex}} \omega' \implies \pi(\omega) < \pi(\omega')$, since no sequence ends in $(b-1)^\infty$), each cylinder image $\pi([w])$ is compact and pairwise disjoint for distinct $w \in \mathcal{L}_{L_0}(X)$, ordered identically to the lexicographic order on $\mathcal{L}_{L_0}(X)$. Hence the formulas for $F(a_w)$ and $F(b_w)$ hold immediately (using $\nu(\{b_w\}) = 0$).

Fix $w \in \mathcal{L}_{L_0}(X)$ and $t \in (a_w, b_w]$. Choose $\alpha \in [w] \subset X$ with $\pi(\alpha) = a_w$. For every $k \ge L_0$, let $M_k := \max \pi([\alpha_1 \cdots \alpha_k])$. Then $M_{L_0} = b_w \ge t$, $M_k \ge M_{k+1} \ge a_w$, and
$$
0 \le M_k - a_w \le \mathrm{diam}\bigl(\pi([\alpha_1 \cdots \alpha_k])\bigr) \le b^{-k} \xrightarrow{k \to \infty} 0.
$$
Since $t > a_w$, there exists a largest integer $m \ge L_0$ such that $t \le M_m$. By maximality of $m$, we have $t > M_{m+1} = \max \pi([\alpha_1 \cdots \alpha_{m+1}])$, so the entire cylinder image $\pi([\alpha_1 \cdots \alpha_{m+1}])$ lies inside $[a_w, t)$. Therefore,
$$
F(t) - F(a_w) = \nu([a_w, t)) \ge \mu([\alpha_1 \cdots \alpha_{m+1}]).
$$
On the other hand, since $t \le M_m$,
$$
t - a_w \le M_m - a_w \le b^{-m}.
$$
Because $L := m + 1 > L_0$, hypothesis $(\star)$ gives $\mu([\alpha_1 \cdots \alpha_{m+1}]) \ge b^{-m} \ge t - a_w$, hence
$$
g(t) - g(a_w) = \bigl(F(t) - F(a_w)\bigr) - (t - a_w) \ge 0.
$$

Symmetrically, fix $t \in [a_w, b_w)$ and choose $\beta \in [w] \subset X$ with $\pi(\beta) = b_w$. Set $m_k := \min \pi([\beta_1 \cdots \beta_k]) \uparrow b_w$ as $k \to \infty$, and let $m \ge L_0$ be maximal with $t \ge m_m$. Then $t < m_{m+1}$, so $\pi([\beta_1 \cdots \beta_{m+1}]) \subset (t, b_w]$. Since $\nu(\{b_w\}) = 0$,
$$
F(b_w) - F(t) = \nu([t, b_w)) \ge \mu([\beta_1 \cdots \beta_{m+1}]) \ge b^{-m} \ge b_w - m_m \ge b_w - t,
$$
so $g(b_w) - g(t) \ge 0$.

Finally, on every open gap $(b_w, a_{w'})$ between consecutive cylinders of $\mathcal{L}_{L_0}(X)$, as well as on $[0, a_{\min})$ and $(b_{\max}, 1]$, the CDF $F$ is constant and $g(t) = F(t) - t$ is strictly decreasing. Thus $g$ achieves no new interior extrema on gaps; at the endpoints $0$ and $1$, $g(0) = 0 \ge -a_{\min} = g(a_{\min})$ and $g(1) = 0 \le 1 - b_{\max} = g(b_{\max})$, so $0$ and $1$ cannot improve the global extrema either. Because $(X, S, \mu)$ is uniquely ergodic and $\pi$ is continuous with $\pi \circ S = T_b \circ \pi$ (where $T_b(y) = \{b y\}$), the orbit measures of every $x \in \pi(X)$ converge weakly to $\nu = \pi_* \mu$. Applying Lemma 1.1 completes the proof. $\square$

### Corollary 1.3 (Universality for linearly recurrent and primitive-substitution subshifts — `Paper proof`)

Every aperiodic linearly recurrent subshift (in particular every aperiodic primitive substitution subshift and every Sturmian subshift with bounded partial quotients, or indeed any subshift with $\mu([u]) \ge c_1 |u|^{-c_2}$ for constants $c_1, c_2 > 0$) satisfies $(\star)$ for some explicit finite $L_0 = L_0(X, b)$, because $c_1 L^{-c_2} \ge b^{-(L - 1)}$ for all sufficiently large $L$. Moreover, if $L_0(X, b_0)$ works at base $b_0$, the same depth $L_0$ works for all $b \ge b_0$, and typically drops rapidly as $b$ grows. $\square$

---

## 2. Exact Self-Discrepancy and Three-Regime Phase Transition of Thue–Morse $\tau_b$ and Mahler's Reciprocal $Y_b = 1/X_b$

Let $t_n := s_2(n) \bmod 2 \in \{0, 1\}$ ($n \ge 0$) be the Thue–Morse sequence generated by the primitive substitution $\sigma(0) = 01$, $\sigma(1) = 10$ with fixed point $\mathbf{t} = \sigma^\infty(0) = \mathtt{0110100110010110\dots}$ and complement $\overline{\mathbf{t}} = \sigma^\infty(1)$. For every integer $b \ge 2$, define the Prouhet–Thue–Morse constant and Mahler's signed Thue–Morse product (`EA-25` / `GF-32`):
$$
\tau_b := \sum_{n=0}^\infty t_n b^{-(n+1)}, \qquad Y_b := \prod_{j=0}^\infty \bigl(1 - b^{-2^j}\bigr) = \sum_{n=0}^\infty (-1)^{t_n} b^{-n} = \frac{1}{X_b}.
$$
Since $(-1)^{t_n} = 1 - 2 t_n$, they satisfy the exact affine identity
$$
Y_b = \frac{b}{b - 1} - 2 b \tau_b, \qquad \tau_b = \frac{1}{2(b - 1)} - \frac{Y_b}{2 b}. \tag{2.1}
$$

### Lemma 2.1 (Exact Thue–Morse cylinder frequency floor — `Paper proof` + `Finite certificate`)

Let $(X_{\mathrm{TM}}, S, \mu_{\mathrm{TM}})$ be the uniquely ergodic Thue–Morse subshift. For every integer $k \ge 1$ and every $L$ in the dyadic band $2^{k-1} + 1 < L \le 2^k + 1$,
$$
\min_{u \in \mathcal{L}_L(\mathrm{TM})} \mu_{\mathrm{TM}}([u]) = \frac{1}{3 \cdot 2^k}.
$$
Consequently, hypothesis $(\star)$ holds with **$L_0 = 5$ at $b = 2$** and **$L_0 = 2$ for every $b \ge 3$**.

**Proof.** Base case $L = 2$: $\mathcal{L}_2(\mathrm{TM}) = \{\mathtt{00}, \mathtt{01}, \mathtt{10}, \mathtt{11}\}$ has exact frequencies $(\frac{1}{6}, \frac{1}{3}, \frac{1}{3}, \frac{1}{6})$, so the minimum is $\frac{1}{6} = \frac{1}{3 \cdot 2^1}$. Base case $L = 3$: each of $\mathtt{001}, \mathtt{100}, \mathtt{011}, \mathtt{110}, \mathtt{010}, \mathtt{101}$ has exact frequency $\frac{1}{6} = \frac{1}{3 \cdot 2^1}$ (indeed $\mathtt{000}$ and $\mathtt{111}$ are forbidden, so $\mu([\mathtt{001}]) = \mu([\mathtt{00}]) = \frac{1}{6}$, and $\mu([\mathtt{010}]) = \frac{1}{2}\mu([\mathtt{01}]) = \frac{1}{6}$ by unique desubstitution).

Inductive step ($L \ge 4$): because $\mathrm{TM}$ is overlap-free, every word $u \in \mathcal{L}_L(\mathrm{TM})$ of length $L \ge 4$ has a **unique** parity of alignment under $\sigma$ (since `00` and `11` occur only across $\sigma$-block boundaries, and every word of length $4$ contains `00`, `11`, or determines parity uniquely via `0101` being forbidden inside a single parity!). Thus $u$ is a factor of $\sigma(v)$ for a unique preimage word $v \in \mathcal{L}_m(\mathrm{TM})$ of length $m = \lceil (L + \delta)/2 \rceil \le \lfloor L/2 \rfloor + 1$, with $\mu_{\mathrm{TM}}([u]) = \frac{1}{2} \mu_{\mathrm{TM}}([v])$. Note that $2^{k-1} + 1 < L \le 2^k + 1$ implies $m \le 2^{k-1} + 1$, so by induction $\mu_{\mathrm{TM}}([u]) = \frac{1}{2} \mu_{\mathrm{TM}}([v]) \ge \frac{1}{2} \cdot \frac{1}{3 \cdot 2^{k-1}} = \frac{1}{3 \cdot 2^k}$. Equality is attained by the unique preimage chain starting from $\mathtt{00}$ of length $2^{k-1} + 2$ ($\sigma^{k-1}(\mathtt{00})$ extended by $2$ border letters).

Checking $(\star)$:
- At $b = 2$: for $L = 6$ ($k = 3$), $\frac{1}{3 \cdot 2^3} = \frac{1}{24} > \frac{1}{32} = 2^{-5}$; for $L = 7, 8, 9$ ($k = 3$), $\frac{1}{24} > 2^{-6} \ge 2^{-(L-1)}$; for every $k \ge 4$ and $L \ge 2^{k-1} + 2$, we have $L - 1 \ge 2^{k-1} + 1 \ge k + 2$ (since $2^{k-1} \ge k + 1$ for $k \ge 4$), so $2^{L-1} \ge 4 \cdot 2^k > 3 \cdot 2^k$. Thus $L_0 = 5$ works at $b = 2$.
- At $b \ge 3$: for $L = 3$ ($k = 1$), $\frac{1}{6} > \frac{1}{9} = 3^{-2} \ge b^{-2}$; for $L = 4, 5$ ($k = 2$), $\frac{1}{12} > \frac{1}{27} = 3^{-3} \ge b^{-(L-1)}$; for every $k \ge 3$ and $L \ge 2^{k-1} + 2$, $3^{L-1} \ge 3^{k+1} > 3 \cdot 2^k$. Thus $L_0 = 2$ works for ALL $b \ge 3$. (Also directly verified for $2 \le L \le 15$ in `scripts/phase42_wildcard_gemini.py`.) $\square$

### Lemma 2.2 (Exact lexicographic extrema of $X_{\mathrm{TM}}$ — `Paper proof`)

In the lexicographic order on $\{0, 1\}^{\mathbb{Z}_{\ge 0}}$:
1. $\max X_{\mathrm{TM}} = S(\mathbf{t}) = \mathtt{110100110010110\dots}$ and $\min X_{\mathrm{TM}} = S(\overline{\mathbf{t}}) = \mathtt{001011001101001\dots}$;
2. $\max(X_{\mathrm{TM}} \cap [\mathtt{0}]) = \mathbf{t} = \mathtt{01101001\dots}$ and $\min(X_{\mathrm{TM}} \cap [\mathtt{1}]) = \overline{\mathbf{t}} = \mathtt{10010110\dots}$;
3. $\max(X_{\mathrm{TM}} \cap [\mathtt{00}]) = 0 \cdot \mathbf{t}$ and $\min(X_{\mathrm{TM}} \cap [\mathtt{11}]) = 1 \cdot \overline{\mathbf{t}}$.

**Proof.** Note first that $\sigma$ is strictly order-preserving on $\{0, 1\}^{\mathbb{Z}_{\ge 0}}$ ($\sigma(0) = \mathtt{01} <_{\mathrm{lex}} \mathtt{10} = \sigma(1)$). Let $M := \max X_{\mathrm{TM}}$ and $M_0 := \max(X_{\mathrm{TM}} \cap [\mathtt{0}])$.
- Since $\mathtt{11}$ is legal and $\mathtt{111}$ is forbidden, $M$ starts with $\mathtt{110}$, and the boundary between the two leading $\mathtt{1}$'s must be a $\sigma$-block boundary (as $\sigma(0), \sigma(1) \in \{\mathtt{01}, \mathtt{10}\}$ never equal $\mathtt{11}$). Hence $M = 1 \cdot \sigma(\omega)$ for some $\omega \in X_{\mathrm{TM}}$ with $\omega_0 = 1$ (since $\sigma(\omega)$ starts $\mathtt{10}$). Because the only $\sigma$-block ending in $1$ is $\sigma(0) = \mathtt{01}$, we have $1 \cdot \sigma(\omega) \in X_{\mathrm{TM}}$ if and only if $0\omega \in X_{\mathrm{TM}} \cap [\mathtt{0}]$. By strict order-preservation of $1 \cdot \sigma(\cdot)$, maximizing $M$ is equivalent to maximizing $0\omega \in X_{\mathrm{TM}} \cap [\mathtt{0}]$, so $0\omega = M_0$ and therefore $M = S(\sigma(M_0))$.
- Conversely, $M_0$ starts with $\mathtt{011}$ (as $\mathtt{011}$ is legal and $\mathtt{0111}$ is forbidden), so the boundary between the two $\mathtt{1}$'s is again a $\sigma$-block boundary, forcing $M_0 = \sigma(\eta)$ for some $\eta \in X_{\mathrm{TM}} \cap [\mathtt{0}]$. By strict order-preservation of $\sigma$, maximizing $M_0 = \sigma(\eta)$ over $\eta \in X_{\mathrm{TM}} \cap [\mathtt{0}]$ forces $\eta = M_0$, so $\sigma(M_0) = M_0$. The unique fixed point of $\sigma$ starting with $0$ is $\mathbf{t}$, hence $M_0 = \mathbf{t}$ and $M = S(\sigma(\mathbf{t})) = S(\mathbf{t})$.
- By bit-complement symmetry $\omega \mapsto \overline{\omega}$ of $X_{\mathrm{TM}}$, $\min X_{\mathrm{TM}} = S(\overline{\mathbf{t}})$ and $\min(X_{\mathrm{TM}} \cap [\mathtt{1}]) = \overline{\mathbf{t}}$.
- Finally, any $\omega \in X_{\mathrm{TM}} \cap [\mathtt{00}]$ satisfies $S(\omega) \in X_{\mathrm{TM}} \cap [\mathtt{0}]$, hence $S(\omega) \le_{\mathrm{lex}} M_0 = \mathbf{t}$. Moreover, $0 \cdot \mathbf{t} \in X_{\mathrm{TM}}$ because $\mathtt{10}$ is a legal factor of $\mathbf{t}$ and for every $k \ge 0$ the word $\sigma^{2k+1}(1)$ ends in $0$ (by induction: $\sigma(1) = \mathtt{10}$ ends in $0$, and $\sigma^2(0) = \mathtt{0110}$ also ends in $0$), so $0 \cdot \sigma^{2k+1}(0)$ is a legal factor of $\mathbf{t}$; letting $k \to \infty$ gives $0 \cdot \mathbf{t} \in X_{\mathrm{TM}}$. Thus $\max(X_{\mathrm{TM}} \cap [\mathtt{00}]) = 0 \cdot \mathbf{t}$, and symmetrically $\min(X_{\mathrm{TM}} \cap [\mathtt{11}]) = 1 \cdot \overline{\mathbf{t}}$. $\square$

### Theorem 2.3 (Universal two-digit Thue–Morse discrepancy law — `Paper proof` + `Finite certificate`)

For every integer base $b \ge 2$ and every pair of digits $0 \le c_0 < c_1 \le b - 1$ with gap $\Delta := c_1 - c_0 \in \{1, \dots, b - 1\}$, put $x_{b, c_0, c_1} := \sum_{n=0}^\infty c_{t_n} b^{-(n+1)}$. Then its exact limiting base-$b$ extreme discrepancy is
$$
D_\infty\bigl(x_{b, c_0, c_1};\; b\bigr) = \max\!\left(1 - \Delta(1 - Y_b),\;\; \frac{\Delta}{b} Y_b\right). \tag{2.2}
$$

**Proof.** Adding the constant $\frac{c_0}{b-1} = \sum_{n=1}^\infty c_0 b^{-n}$ rotates the orbit $\{b^n x_{b, c_0, c_1}\}$ by a fixed circle translation. By Lemma 1.1(2), $D_\infty(x_{b, c_0, c_1}; b) = D_\infty(\Delta \tau_b; b)$, where $\Delta \tau_b = \sum_{n=0}^\infty (\Delta t_n) b^{-(n+1)}$ lies in the image $\pi_\Delta(X_{\mathrm{TM}})$ under the scaled radix map $\pi_\Delta(\omega) := \Delta \sum_{n=1}^\infty \omega_n b^{-n}$.

By Lemma 2.2 and (2.1), the four primary extremal values of $\pi_\Delta(X_{\mathrm{TM}})$ are:
- $x_{\min} := \pi_\Delta(S(\overline{\mathbf{t}})) = \Delta b\left(\frac{1}{b-1} - \tau_b - \frac{1}{b}\right) = \frac{\Delta}{2(b-1)} - \frac{\Delta}{2}(1 - Y_b)$,
- $x_{\max} := \pi_\Delta(S(\mathbf{t})) = \Delta b \tau_b = \frac{\Delta}{2(b-1)} + \frac{\Delta}{2}(1 - Y_b)$,
- $x_{0, \max} := \pi_\Delta(\mathbf{t}) = \Delta \tau_b = \frac{\Delta}{2(b-1)} - \frac{\Delta}{2 b} Y_b$,
- $x_{1, \min} := \pi_\Delta(\overline{\mathbf{t}}) = \Delta\left(\frac{1}{b-1} - \tau_b\right) = \frac{\Delta}{2(b-1)} + \frac{\Delta}{2 b} Y_b$.

Here $x_{\max} = \Delta b \tau_b$ follows directly from $t_0 = 0$, since $\pi_\Delta(S(\mathbf{t})) = \Delta \sum_{n=1}^\infty t_n b^{-n} = \Delta b \tau_b = \frac{\Delta b}{2(b-1)} - \frac{\Delta}{2} Y_b = \frac{\Delta}{2(b-1)} + \frac{\Delta}{2}(1 - Y_b)$.

Notice the exact symmetry center $c := \frac{\Delta}{2(b-1)}$. Because $\mu_{\mathrm{TM}}$ is invariant under bit complement $\omega \mapsto \overline{\omega}$, the pushforward $\nu_\Delta$ is symmetric under $t \mapsto 2c - t$, so $F(2c - t) = 1 - F(t)$. Hence the shifted excess function
$$
h(t) := g(t) - \left(\frac{1}{2} - c\right) = F(t) - t - \frac{1}{2} + c
$$
is **strictly odd** around $c$: $h(2c - t) = -h(t)$! Therefore $\max g - \min g = \max h - \min h = 2 \max_{t \in [x_{\min}, x_{0, \max}]} |h(t)|$ (since the middle open gap $(x_{0, \max}, x_{1, \min})$ contains $c$ and has $F \equiv \frac{1}{2}$, on which $h$ is strictly decreasing from $h(x_{0, \max})$ to $h(x_{1, \min}) = -h(x_{0, \max})$!).

Evaluating $h$ at the two natural boundary candidates on $[x_{\min}, x_{0, \max}]$:
- At $x_{\min}$ ($F(x_{\min}) = 0$):
  $$
  h(x_{\min}) = -x_{\min} - \frac{1}{2} + c = -\frac{1}{2}\bigl(1 - \Delta(1 - Y_b)\bigr) < 0.
  $$
- At $x_{0, \max}$ ($F(x_{0, \max}) = \frac{1}{2}$):
  $$
  h(x_{0, \max}) = \frac{1}{2} - x_{0, \max} - \frac{1}{2} + c = +\frac{\Delta}{2 b} Y_b > 0.
  $$
Notice that $2 \max(-h(x_{\min}),\, h(x_{0, \max})) = \max(1 - \Delta(1 - Y_b),\, \frac{\Delta}{b} Y_b)$, which is the exact right-hand side of (2.2)! It remains only to check by Theorem 1.2 that no other cylinder endpoint in $\mathcal{L}_{L_0}(\mathrm{TM})$ beats $h(x_{\min})$ below or $h(x_{0, \max})$ above.

**Case 1: $b \ge 3$ (purely analytic `Paper proof` at $L_0 = 2$).**
By Lemma 2.1, $L_0 = 2$ suffices for every $b \ge 3$. By antisymmetry of $h$, it suffices to check the two cylinders in $[x_{\min}, x_{0, \max}]$, namely $\mathtt{00}$ ($\mu = \frac{1}{6}$, endpoints $a_{\mathtt{00}} = x_{\min}$ and $b_{\mathtt{00}} = \frac{\Delta}{b}\tau_b$ by Lemma 2.2(3)) and $\mathtt{01}$ ($\mu = \frac{1}{3}$, endpoints $a_{\mathtt{01}}$ and $b_{\mathtt{01}} = x_{0, \max}$). There are only **two** interior endpoints to test:
1. *Comparing $g(b_{\mathtt{00}})$ to $g(x_{0, \max})$:* We have $F(x_{0, \max}) - F(b_{\mathtt{00}}) = \mu([\mathtt{01}]) = \frac{1}{3}$. Since $\mathbf{t}$ begins with $\mathtt{0110\dots}$,
   $$
   \tau_b < \frac{1}{b^2} + \frac{1}{b^3} + \frac{1}{b^4(b - 1)} = \frac{b^3 - b + 1}{b^4(b - 1)} < \frac{1}{b(b - 1)}.
   $$
   Therefore, for every $b \ge 3$ and every $1 \le \Delta \le b - 1$,
   $$
   x_{0, \max} - b_{\mathtt{00}} = \Delta \tau_b \frac{b - 1}{b} < \frac{b - 1}{b^2} \le \frac{2}{9} < \frac{1}{3},
   $$
   so $g(x_{0, \max}) - g(b_{\mathtt{00}}) = \frac{1}{3} - (x_{0, \max} - b_{\mathtt{00}}) > \frac{1}{9} > 0$, proving $g(b_{\mathtt{00}}) < g(x_{0, \max})$.
2. *Comparing $g(a_{\mathtt{01}})$ to $g(x_{\min})$:* We have $F(a_{\mathtt{01}}) - F(x_{\min}) = \mu([\mathtt{00}]) = \frac{1}{6}$. Every word in $[\mathtt{01}]$ has third digit $0$ or $1$; the minimal word $a_{\mathtt{01}}$ starts with $\mathtt{01001}$ (since $\mathtt{01001}$ is legal, occurring in $\sigma^2(01) = \mathtt{01101001}$, while $\mathtt{01000}$ is forbidden). Thus $a_{\mathtt{01}} < \Delta \bigl(\frac{1}{b^2} + \frac{1}{b^4(b-1)}\bigr)$, whereas $x_{\min} = \pi_\Delta(S(\overline{\mathbf{t}}))$ starts $\mathtt{001011\dots}$, so $x_{\min} > \Delta \bigl(\frac{1}{b^3} + \frac{1}{b^5}\bigr)$. Hence for ALL $b \ge 3$ and ALL $1 \le \Delta \le b - 1$:
   $$
   a_{\mathtt{01}} - x_{\min} < \Delta \left(\frac{1}{b^2} - \frac{1}{b^3} + \frac{1}{b^4(b-1)} - \frac{1}{b^5}\right) < \frac{b - 1}{b^2}\left(1 - \frac{1}{b} + \frac{1}{b^2(b-1)}\right) = \frac{(b-1)^2}{b^3} + \frac{1}{b^4}.
   $$
   For $b = 3$: $\frac{4}{27} + \frac{1}{81} = \frac{13}{81} < \frac{1}{6} = \frac{13.5}{81}$! For $b \ge 4$: $\frac{(b-1)^2}{b^3} + \frac{1}{b^4} < \frac{1}{b}\left(1 - \frac{2}{b} + \frac{1}{b^2} + \frac{1}{b^3}\right) \le \frac{9}{64} + \frac{1}{256} = \frac{37}{256} < \frac{1}{6}$ (and for $b \ge 6$, trivially $< \frac{1}{b} \le \frac{1}{6}$; at $b = 5$, $\frac{16}{125} + \frac{1}{625} = \frac{81}{625} < \frac{1}{6}$). Thus $g(a_{\mathtt{01}}) - g(x_{\min}) = \frac{1}{6} - (a_{\mathtt{01}} - x_{\min}) > 0$ for EVERY $b \ge 3$ and EVERY $1 \le \Delta \le b - 1$!

**Case 2: $b = 2$ (`Paper proof` + `Finite certificate` at $L_0 = 5$).**
Here $\Delta = 1$ is the only choice, $1 - (1 - Y_2) = Y_2 > \frac{1}{2} Y_2$, and $L_0 = 5$ by Lemma 2.1. The 12 legal words of $\mathcal{L}_5(\mathrm{TM})$ are audited in [`scripts/phase42_wildcard_gemini.py`](../../scripts/phase42_wildcard_gemini.py) (`verify_theorem_2`, part 2b) using exact depth-$20$ outward-rounded `Fraction` enclosures: every cylinder $w \in \mathcal{L}_5(\mathrm{TM}) \setminus \{\mathtt{00101}\}$ satisfies $g(a_w) > -\frac{1}{2} Y_2 = g(x_{\min})$ strictly, and every $w \in \mathcal{L}_5(\mathrm{TM}) \setminus \{\mathtt{11010}\}$ satisfies $g(b_w) < +\frac{1}{2} Y_2 = g(x_{\max})$ strictly. Hence $D_\infty(\tau_2; 2) = Y_2$. $\square$

### Corollary 2.4 (Exact self-discrepancy of $\tau_b$ and three-regime phase transition of Mahler's reciprocal $Y_b = 1/X_b$ — `Paper proof` + `Finite certificate` + `External input`)

1. **Prouhet–Thue–Morse constant $\tau_b$:** Taking $(c_0, c_1) = (0, 1)$ ($\Delta = 1$) in Theorem 2.3 gives, for **every** integer $b \ge 2$,
   $$
   D_\infty(\tau_b;\; b) = Y_b = \prod_{j=0}^\infty \bigl(1 - b^{-2^j}\bigr).
   $$
   (Indeed $1 - (1 - Y_b) = Y_b > \frac{1}{b} Y_b$.) By Mahler (1929) / Dekking (1977) (`External input`), $D_\infty(\tau_b; b) = Y_b$ is **transcendental** for every $b \ge 2$.
2. **Mahler's signed Thue–Morse reciprocal $Y_b = 1/X_b$ (`EA-25`, `GF-32`):**
   - At $b = 2$: by (2.1), $Y_2 = 2 - 4 \tau_2$, so shifting by $2$ bits and reflecting $t \mapsto 1 - t$ preserves $D_\infty$ by Lemma 1.1(2) (removing finitely many initial shifts preserves weak limits), giving the **exact transcendental fixed point**
     $$
     D_\infty(Y_2;\; 2) = Y_2 \in [0.350183865439,\; 0.350183865440].
     $$
   - At $b \ge 3$: by (2.1), $Y_b + \frac{b}{b - 1} = 2 + \sum_{n=1}^\infty 2(1 - t_n) b^{-n}$, which is a circle translation and reflection of $2 \tau_b$ ($\Delta = 2$ in Theorem 2.3). Comparing $2 Y_b - 1$ against $\frac{2}{b} Y_b$:
     - At $b = 3$: $\frac{2}{3} Y_3 > 2 Y_3 - 1$ (equivalently $Y_3 < \frac{3}{4}$, certified since $Y_3 < (1 - \frac{1}{3})(1 - \frac{1}{9}) = \frac{16}{27} < \frac{3}{4}$), so the **middle Cantor gap wins** (matching the fact proved in `GF-32` that $Y_3$ is base-$3$ simply normal, hence $D_\infty(Y_3; 3) \le 2/3$!):
       $$
       D_\infty(Y_3;\; 3) = \frac{2}{3} Y_3 \in [0.390124943776,\; 0.390124943777].
       $$
     - At $b \ge 4$: $2 Y_b - 1 > \frac{2}{b} Y_b$ (equivalently $Y_b > \frac{b}{2(b-1)}$; at $b = 4$, $Y_4 > 0.70036 > \frac{2}{3}$, and for $b \ge 4$, $Y_b > 1 - \frac{1}{b} - \frac{1}{b^2} \ge \frac{11}{16} > \frac{2}{3} \ge \frac{b}{2(b-1)}$), so the **outer gap wins** (matching simple nonnormality of $Y_b$ for $b \ge 4$):
       $$
       D_\infty(Y_b;\; b) = 2 Y_b - 1 \qquad (b \ge 4), \qquad D_\infty(Y_4;\; 4) \in [0.400735461758,\; 0.400735461759].
       $$

> **Comparison with `GF-32` / `EA-25` and minor documentation observation.** Corollary 2.4 collapses `GF-32`'s brackets $[1/4, 14/15]$ ($b = 2$), $[2/9, 23/27]$ ($b = 3$, via Theorem A5.7), and $[2/b^2, 1 - 4/(15b^2)]$ ($b \ge 4$) to exact transcendental closed forms across every radix $b \ge 2$. Note also a minor documentation omission spotted during verification: in [`docs/atlas/expansions.toml`](../../docs/atlas/expansions.toml) (`EA-25`), the summary line writes `2/b² ≤ D⁻` without reproducing `GF-32`'s explicit $b = 2$ exception (`D⁻(Y_2; 2) ≥ 1/4`); at $b = 2$, $2/b^2 = 1/2 > Y_2 \approx 0.35018 = D_\infty(Y_2; 2)$. (We report this here for Stage 2 cleanup without modifying `docs/atlas/expansions.toml`.)

---

## 3. The Fermat-Order Rational-Scaling Dichotomy and Full-Span Zero-Dimension Spectrum

What happens when we divide the single fixed Mahler–Thue–Morse constant $Y_b = 1/X_b$ (or $\tau_b$) by an integer $d \ge 1$ with $\gcd(b, d) = 1$? Unlike lacunary theta series (where rational scaling always produces a finite atomic measure on $\frac{1}{d}\mathbb{Z}/\mathbb{Z}$), dividing the dense automatic constant $Y_b$ by $d$ undergoes a razor-sharp **arithmetic phase transition** controlled by the multiplicative orders $\mathrm{ord}_p(b)$ of prime factors $p \mid d$.

Define for $n \ge 0$ and $k \ge 0$ the signed Thue–Morse polynomials and Fermat-type products:
$$
T_n(x) := \sum_{j=0}^{n-1} (-1)^{t_j} x^{n - 1 - j}, \qquad D_k(x) := \prod_{j=0}^{k-1} \bigl(x^{2^j} - 1\bigr) \quad (D_0(x) = 1).
$$
From $t_{2m} = t_m$, $t_{2m+1} = 1 - t_m$, and $t_{2^K q + j} = t_q \oplus t_j$ ($0 \le j < 2^K$), we immediately have the exact polynomial identities (verified in `scripts/phase42_wildcard_gemini.py`, part 3a):
$$
T_{2n}(x) = (x - 1) T_n(x^2), \qquad T_{2n+1}(x) = x(x - 1) T_n(x^2) + (-1)^{t_n}, \qquad T_{2^k}(x) = D_k(x), \tag{3.1}
$$
and for every $K \ge 0$, $q \ge 0$, and $0 \le j < 2^K$:
$$
T_{2^K q + j}(x) = x^j D_K(x) T_q(x^{2^K}) + (-1)^{t_q} T_j(x). \tag{3.2}
$$
Furthermore, for every $n \ge 1$, writing $b^{n-1} Y_b = T_n(b) + Z_n(b)$ with $Z_n(b) = \sum_{k=0}^\infty (-1)^{t_{n+k}} b^{-(k+1)} \in (-1, 1)$ whose sign equals $(-1)^{t_n}$, we have $\lfloor b^{n-1} Y_b \rfloor = T_n(b) - t_n$, and hence the **exact zero-error decomposition**:
$$
\left\{b^{n-1} \frac{Y_b}{d}\right\} = \frac{r_n + \{b^{n-1} Y_b\}}{d}, \qquad r_n := \bigl(T_n(b) - t_n\bigr) \bmod d \in \{0, 1, \dots, d - 1\}. \tag{3.3}
$$
Similarly, setting $S_n(b) := \sum_{i=0}^{n-1} t_i b^{n-1-i} = \lfloor b^n \tau_b \rfloor$, we have
$$
\left\{b^n \frac{\tau_b}{d}\right\} = \frac{\bigl(S_n(b) \bmod d\bigr) + \{b^n \tau_b\}}{d}, \qquad 2(b - 1) S_n(b) = (b^n - 1) - (b - 1) T_n(b). \tag{3.4}
$$

**Definition (Dyadic-order primes).** Fix an integer radix $b \ge 2$. A prime $p \nmid b$ is called a **dyadic-order prime for $b$** if $\mathrm{ord}_p(b)$ is a power of $2$ (equivalently, $p \mid b^{2^r} - 1$ for some $r \ge 0$). For $b = 2$, the dyadic-order primes are precisely the odd prime factors of the Fermat numbers $F_r = 2^{2^r} + 1$ ($r \ge 0$): $3, 5, 17, 257, 641, 65537, \dots$. Note that whenever $p \mid 2(b - 1)$ with $p \nmid b$, $p$ is automatically a dyadic-order prime for $b$ (since $b \equiv 1 \pmod p$ has order $1 = 2^0$).

### Theorem 3.1 (Part A: Non-dyadic-order Universal Commutator Equidistribution — `Paper proof` + `Finite certificate`)

Let $b \ge 2$ and $d \ge 1$ satisfy $\gcd(b, d) = 1$, and assume **no** prime factor $p \mid d$ is a dyadic-order prime for $b$. (In particular, $d$ is odd and $\gcd(b^{2^j} - 1, d) = 1$ for every $j \ge 0$.) Then:

1. The empirical orbit measures of $\{b^n (Y_b / d)\}$ and $\{b^n (\tau_b / d)\}$ converge weakly to the **exact $d$-fold uniform tilings**
   $$
   \nu_{Y_b}^{(d)} := \frac{1}{d} \sum_{u=0}^{d-1} (T_{u, d})_* \nu_{Y_b}, \qquad \nu_{\tau_b}^{(d)} := \frac{1}{d} \sum_{u=0}^{d-1} (T_{u, d})_* \nu_{\tau_b}, \qquad T_{u, d}(z) := \frac{u + z}{d}.
   $$
2. Their exact limiting base-$b$ extreme discrepancies are
   $$
   D_\infty\!\left(\frac{Y_b}{d};\; b\right) = \frac{D_\infty(Y_b; b)}{d}, \qquad D_\infty\!\left(\frac{\tau_b}{d};\; b\right) = \frac{Y_b}{d},
   $$
   and more generally, for every $1 \le a \le b - 1$ with $\gcd(a, d) = 1$,
   $$
   D_\infty\!\left(\frac{a}{d}\tau_b;\; b\right) = \frac{1}{d} \max\!\left(1 - a(1 - Y_b),\;\; \frac{a}{b} Y_b\right).
   $$
3. At $b = 2$, BOTH $Y_2 / d$ and $\tau_2 / d$ are **unconditionally binary simply normal** ($f_0 = f_1 = \frac{1}{2}$) for every odd $d$ divisible by no Fermat-number prime (e.g., $d = 7, 11, 13, 19, 23, 29, 31, 49, 77, \dots$).

**Proof.** Consider the squaring orbit $b, b^2, b^4, \dots \pmod d$ in the finite group $(\mathbb{Z}/d\mathbb{Z})^\times$. It is eventually periodic: there exist a minimal preperiod $r \ge 0$ and a pure cycle $c_0, c_1, \dots, c_{m-1} \in (\mathbb{Z}/d\mathbb{Z})^\times$ ($m \ge 1$) with $c_0 \equiv b^{2^r} \pmod d$ and $c_{j+1} \equiv c_j^2 \pmod d$ (indices modulo $m$). Let $s := \mathrm{ord}_d(c_0)$. Because $c_0$ lies on a pure squaring cycle, $s$ is **odd** (any factor of $2$ in $\mathrm{ord}_d(b)$ is cleared during the preperiod), and since no prime $p \mid d$ has dyadic order, $s \ge 3$ and $\gcd(c_j - 1, d) = 1$ for every $0 \le j < m$.

Define the finite state space $V := (\mathbb{Z}/d\mathbb{Z})^m \times \{0, 1\} \times (\mathbb{Z}/s\mathbb{Z})$, and for $n \ge 0$ put
$$
v(n) := \bigl(\vec{y}(n),\; t_n,\; n \bmod s\bigr) \in V, \qquad \vec{y}(n) := \bigl(T_n(c_0), \dots, T_n(c_{m-1})\bigr) \bmod d.
$$
By (3.1), $v(2n) = F_0(v(n))$ and $v(2n + 1) = F_1(v(n))$, where $F_0, F_1 : V \to V$ are given by
$$
F_0(\vec{y}, t, \kappa) = \bigl(A_0 \vec{y},\; t,\; 2\kappa \bmod s\bigr), \qquad F_1(\vec{y}, t, \kappa) = \bigl(D_c A_0 \vec{y} + (-1)^t \mathbf{1},\; 1 - t,\; 2\kappa + 1 \bmod s\bigr),
$$
with $(A_0 \vec{y})_j := (c_j - 1) y_{j+1 \bmod m}$, $D_c := \mathrm{diag}(c_0, \dots, c_{m-1})$, and $\mathbf{1} := (1, \dots, 1)^\top$.

**Step 1 (Bijectivity, irreducibility, aperiodicity, and power-saving convergence).** Because each $c_j$ and $c_j - 1$ is a unit modulo $d$ and $2$ is a unit modulo odd $s$, both $F_0$ and $F_1$ are **bijections** on the finite set $V$. Let $G := \langle F_0, F_1 \rangle \le \mathrm{Sym}(V)$ and let $O := G \cdot v_0$ be the reachable orbit of $v_0 := v(0) = (\mathbf{0}, 0, 0)$. Since $G$ is a finite group of bijections, $O$ is closed under $F_0^{\pm 1}$ and $F_1^{\pm 1}$, so the directed Schreier graph of $(F_0, F_1)$ on $O$ is strongly connected and $2$-regular (in-degree and out-degree $2$ at every vertex). Hence the Markov operator $P := \frac{1}{2}(M_{F_0} + M_{F_1})$ on $\mathbb{C}^O$ is irreducible and doubly stochastic (unique stationary measure $\mathrm{Unif}(O)$). Moreover, $F_0(v_0) = v_0$ is a **self-loop**, so $P$ is aperiodic!

By Perron–Frobenius, there exist $C > 0$ and $\rho \in (0, 1)$ such that $\|(P^k f)\|_\infty \le C \|f\|_\infty \rho^k$ for every $k \ge 0$ and every $f : O \to \mathbb{R}$ with $\sum_{v \in O} f(v) = 0$. Because $F_0(v_0) = v_0$, any $n \ge 0$ with binary expansion $\sum_{i=0}^\ell b_i 2^i$ satisfies $v(n) = F_{b_0} \cdots F_{b_\ell}(v_0)$, so on any dyadic interval $I = [m_0 2^k, (m_0 + 1) 2^k)$, $\sum_{q \in I} f(v(q)) = 2^k (P^k f)(v(m_0))$. Writing any $Q \ge 1$ as a sum of distinct powers of $2$ partitions $[0, Q)$ into at most $\lfloor \log_2 Q \rfloor + 1$ dyadic intervals of distinct lengths $2^{k_j}$, giving
$$
\left|\frac{1}{Q} \sum_{q=0}^{Q-1} f(v(q))\right| \le \frac{C \|f\|_\infty}{Q} \sum_{k=0}^{\lfloor \log_2 Q \rfloor} (2\rho)^k = O_{b, d}\!\left(Q^{-\eta} \|f\|_\infty\right) \qquad (\eta = \min(1, -\log_2 \rho) > 0).
$$
Thus the empirical measure of $v(q)$ ($0 \le q < Q$) converges to $\mathrm{Unif}(O)$ at power-saving rate $O(Q^{-\eta})$ along all $Q \to \infty$.

**Step 2 (The Universal Commutator Identity).** Define $H := F_1 F_0^{-1} \in G$ and $H_1 := F_0 H F_0^{-1} \in G$. Directly:
- $H(\vec{y}, t, \kappa) = \bigl(D_c \vec{y} + (-1)^t \mathbf{1},\; 1 - t,\; \kappa + 1\bigr)$ and $H^{-1}(\vec{y}, t, \kappa) = \bigl(D_c^{-1}(\vec{y} + (-1)^t \mathbf{1}),\; 1 - t,\; \kappa - 1\bigr)$.
- Since $(A_0 D_c A_0^{-1} \vec{y})_j = c_{j+1} y_j = c_j^2 y_j$ and $(A_0 \mathbf{1})_j = c_j - 1$, we have $A_0 D_c A_0^{-1} = D_c^2$ and $A_0 \mathbf{1} = (D_c - I)\mathbf{1}$. Hence
  $$
  H_1(\vec{y}, t, \kappa) = \bigl(D_c^2 \vec{y} + (-1)^t (D_c - I)\mathbf{1},\; 1 - t,\; \kappa + 2\bigr),
  $$
  $$
  H_1^{-1}(\vec{y}, t, \kappa) = \bigl(D_c^{-2}(\vec{y} + (-1)^t (D_c - I)\mathbf{1}),\; 1 - t,\; \kappa - 2\bigr).
  $$
Now evaluate the group commutator $C := H H_1 H^{-1} H_1^{-1} \in G$ on $(\vec{y}, t, \kappa)$, writing $\varepsilon := (-1)^t$:
1. $H_1^{-1}(\vec{y}, t, \kappa) = \bigl(D_c^{-2}\vec{y} + \varepsilon(D_c^{-1} - D_c^{-2})\mathbf{1},\; 1 - t,\; \kappa - 2\bigr)$;
2. $H^{-1} H_1^{-1}(\vec{y}, t, \kappa) = \bigl(D_c^{-3}\vec{y} + \varepsilon(-D_c^{-1} + D_c^{-2} - D_c^{-3})\mathbf{1},\; t,\; \kappa - 3\bigr)$;
3. $H_1 H^{-1} H_1^{-1}(\vec{y}, t, \kappa) = \bigl(D_c^{-1}\vec{y} + \varepsilon(-D_c + I - D_c^{-1} + D_c - I)\mathbf{1},\; 1 - t,\; \kappa - 1\bigr) = \bigl(D_c^{-1}\vec{y} - \varepsilon D_c^{-1}\mathbf{1},\; 1 - t,\; \kappa - 1\bigr)$;
4. $C(\vec{y}, t, \kappa) = H H_1 H^{-1} H_1^{-1}(\vec{y}, t, \kappa) = \bigl(\vec{y} - 2\varepsilon \mathbf{1},\; t,\; \kappa\bigr)$.

Because $C \in G$ preserves $O$ and fixes $(t, \kappa)$, and because $d$ is **odd** ($\gcd(2, d) = 1$), the cyclic subgroup $\langle C \rangle$ partitions every fiber of $O$ over fixed $(t, \kappa)$ into orbits of size $d$ on which every coordinate $y_j$ ($0 \le j < m$) takes each value in $\mathbb{Z}/d\mathbb{Z}$ **equally often**! Moreover, $F_1$ is a bijection on $O$ exchanging $\{t = 0\} \cap O$ and $\{t = 1\} \cap O$, so $\mathbb{P}_{\mathrm{Unif}(O)}(t = 0) = \mathbb{P}_{\mathrm{Unif}(O)}(t = 1) = \frac{1}{2}$. Therefore, under $\mathrm{Unif}(O)$, the conditional distribution of $y_0 = T_q(c_0) \bmod d$ given $(t_q, \kappa(q))$ is **identically $\mathrm{Unif}(\mathbb{Z}/d\mathbb{Z})$**.

**Step 3 ($2^K$-block isolation and exact $d$-fold uniform tiling).** Fix any word length $L \ge 1$, any legal word $w \in \mathcal{L}_L(\mathrm{TM})$, and any residue $u \in \mathbb{Z}/d\mathbb{Z}$. Choose any integer $K \ge r$ with $K \equiv r \pmod m$ and $2^K > L$, so $b^{2^K} \equiv c_0 \pmod d$. Write $n = 2^K q + j$ ($0 \le j < 2^K$). By (3.2),
$$
T_{2^K q + j}(b) \equiv b^j D_K(b)\, T_q(c_0) + (-1)^{t_q} T_j(b) \pmod d,
$$
and by (3.4) (using $\gcd(2(b-1), d) = 1$ since no prime $p \mid d$ has dyadic order),
$$
S_{2^K q + j}(b) \equiv \bigl(2(b - 1)\bigr)^{-1}\Bigl(b^j c_0^{\kappa(q)} - 1 - (b - 1)\bigl(b^j D_K(b)\, T_q(c_0) + (-1)^{t_q} T_j(b)\bigr)\Bigr) \pmod d.
$$
For every fixed $j \in \{0, \dots, 2^K - L\}$, $t_q \in \{0, 1\}$, and $\kappa(q) \in \mathbb{Z}/s\mathbb{Z}$:
- both $r_{2^K q + j} = (T_{2^K q + j}(b) - t_{2^K q + j}) \bmod d$ and $S_{2^K q + j}(b) \bmod d$ are **invertible affine functions** of $T_q(c_0) \bmod d$ (their leading coefficients $b^j D_K(b)$ and $-2^{-1} b^j D_K(b)$ are units modulo $d$);
- the $L$-word $(t_{2^K q + j + i})_{0 \le i < L} = (t_q \oplus t_{j+i})_{0 \le i < L}$ depends **only** on $j$ and $t_q$ (no block boundary is crossed since $j + L - 1 < 2^K$).

By Steps 1 and 2, for every $0 \le j \le 2^K - L$,
$$
\lim_{Q \to \infty} \frac{1}{Q} \sum_{q=0}^{Q-1} \mathbf{1}\bigl\{r_{2^K q + j} = u,\; t_{2^K q + j .. 2^K q + j + L - 1} = w\bigr\} = \frac{1}{d} \cdot \frac{1}{2}\Bigl(\mathbf{1}\{t_{j..j+L-1} = w\} + \mathbf{1}\{\overline{t}_{j..j+L-1} = w\}\Bigr).
$$
Averaging over $0 \le j < 2^K$, the $L - 1$ boundary indices $j > 2^K - L$ contribute error at most $\frac{L - 1}{2^K}$. Letting $K \to \infty$ along $K \equiv r \pmod m$ and invoking unique ergodicity of $(X_{\mathrm{TM}}, S, \mu_{\mathrm{TM}})$ proves
$$
\lim_{N \to \infty} \frac{1}{N} \sum_{n=0}^{N-1} \mathbf{1}\bigl\{r_n = u,\; t_{n..n+L-1} = w\bigr\} = \frac{1}{d} \mu_{\mathrm{TM}}([w]),
$$
and the identical limit holds with $S_n(b) \bmod d$ (and with $a S_n(b) \bmod d$ for any $1 \le a \le b - 1$ with $\gcd(a, d) = 1$). Because $\{b^{n-1} Y_b\}$ and $\{b^n \tau_b\}$ are continuous functions of the shifted Thue–Morse tail with atomless laws $\nu_{Y_b}, \nu_{\tau_b}$, equations (3.3)–(3.4) prove claim (1).

**Step 4 (Exact tiled discrepancy and binary simple normality).** For any atomless probability measure $\nu$ on $[0, 1)$ with CDF $F$ and excess $g(z) = F(z) - z$, the $d$-fold uniform tiling $\nu^{(d)}$ has CDF $F^{(d)}((u + z)/d) = (u + F(z))/d$ for $u \in \{0, \dots, d-1\}$, $z \in [0, 1)$, so
$$
g^{(d)}\!\left(\frac{u + z}{d}\right) = \frac{F(z) - z}{d} = \frac{g(z)}{d}.
$$
Hence $D(\nu^{(d)}) = \frac{1}{d} D(\nu)$, proving (2) by Theorem 2.3 and Corollary 2.4! Finally, at $b = 2$, $d = 2k + 1$ is odd, so $\frac{1}{2} = \frac{k + 1/2}{d}$. Both $\nu_{Y_2}$ and $\nu_{\tau_2}$ are invariant under $z \mapsto 1 - z$ and atomless, so $F(1/2) = \frac{1}{2}$, giving
$$
f_0\!\left(\frac{Y_2}{d};\; 2\right) = F_{Y_2}^{(d)}\!\left(\frac{1}{2}\right) = \frac{k + 1/2}{2k + 1} = \frac{1}{2},
$$
and identically for $\tau_2 / d$, proving (3). $\square$

### Theorem 3.2 (Part B: Dyadic-Order Exact Product Cancellation — `Paper proof` + `Finite certificate`)

Let $b \ge 2$ and $d \ge 1$ with $\gcd(b, d) = 1$. Then $d \mid D_k(b) = \prod_{j=0}^{k-1} (b^{2^j} - 1)$ for some $k \ge 1$ **if and only if** every prime factor $p \mid d$ is a dyadic-order prime for $b$. Whenever $d \mid D_k(b)$, write $m := D_k(b) / d \in \mathbb{Z}_{\ge 1}$ (note $m < b^{2^k - 1}$); then:

1. **Exact zero-carry $2^k$-block cancellation:**
   $$
   b^{2^k - 1} \frac{Y_b}{d} = m \cdot Y_{b^{2^k}} = \sum_{n=0}^\infty (-1)^{t_n} m \cdot b^{-2^k n}. \tag{3.5}
   $$
   Hence the base-$b$ digits of $Y_b / d$ (after $2^k - 1$ shifts) form a $2^k$-block coding of $(t_n, t_{n+1})$!
2. **Convergence of discrepancy to $1$ along $d = D_k(b)$:** Setting $d = D_k(b)$ ($m = 1$) yields $D_\infty(Y_b / D_k(b); b) = D_\infty(Y_{b^{2^k}}; b)$, and for every $1 \le s < 2^k$,
   $$
   D_\infty\!\left(\frac{Y_b}{D_k(b)};\; b\right) \ge 1 - \frac{s}{2^k} - \frac{2 b^{-(s+1)}}{1 - b^{-2^k}}.
   $$
   In particular, taking $s = k$ at $b = 2$ gives $D_\infty(Y_2 / D_k(2); 2) > 1 - \frac{k + 2}{2^k} \to 1$ as $k \to \infty$ (and similarly $D_\infty(Y_b / D_k(b); b) \to 1$ for every $b \ge 2$).
3. **Exact half-discrepancy limit along $d = 2^{2^k} - 1$ at $b = 2$:**
   $$
   \lim_{k \to \infty} D_\infty\!\left(\frac{Y_2}{2^{2^k} - 1};\; 2\right) = \frac{1}{2}.
   $$
4. **Binary simple nonnormality at Fermat-order denominators (`Finite certificate`):** For $\tau_2 / d$, the finite-period carry-automaton over period $P = 2^{k+1}$ certifies exact non-uniform binary $1$-frequencies:
   | $d$ | $3$ | $5$ | $15$ | $17$ | $51$ | $85$ | $255$ | $257$ |
   |---|---|---|---|---|---|---|---|---|
   | $f_1(\tau_2 / d;\; 2)$ | $3/8$ | $7/16$ | $5/16$ | $3/8$ | $5/16$ | $11/32$ | $9/32$ | $25/64$ |

   In particular, $\tau_2 / d$ fails binary simple normality at every listed Fermat-order denominator, in stark contrast to Theorem 3.1(3).

**Proof.** *Equivalence:* If $p \mid d$ is a dyadic-order prime, then $p \mid b^{2^{r_p}} - 1$; by lifting the exponent, $p^{v_p(d)} \mid b^{2^{r_p + v_p(d)}} - 1$, and taking $k$ large enough gives $d \mid D_k(b)$ (since each factor $b^{2^j} - 1$ divides $b^{2^{j+1}} - 1$). Conversely, if $p \mid D_k(b)$, then $p \mid b^{2^j} - 1$ for some $j < k$, so $\mathrm{ord}_p(b) \mid 2^j$.

*(1)* Factoring out the first $k$ terms of $Y_b = \prod_{j=0}^\infty (1 - b^{-2^j})$:
$$
Y_b = \left(\prod_{j=0}^{k-1} \frac{b^{2^j} - 1}{b^{2^j}}\right) \prod_{j=k}^\infty \bigl(1 - b^{-2^j}\bigr) = \frac{D_k(b)}{b^{2^k - 1}} \, Y_{b^{2^k}}.
$$
Multiplying by $b^{2^k - 1} / d$ gives (3.5).

*(2)* At $d = D_k(b)$, $b^{2^k - 1} Y_b / D_k(b) = Y_{b^{2^k}} = \sum_{n=0}^\infty (-1)^{t_n} b^{-2^k n}$. Put $M := 2^k$. Within each $M$-digit block $n$, for shifts $r = 0, 1, \dots, M - 1 - s$ ($M - s$ shifts out of $M$), the fractional part $\{b^{Mn + r} Y_{b^M}\}$ satisfies
$$
\left\|\{b^{Mn + r} Y_{b^M}\}\right\|_{\mathbb{R}/\mathbb{Z}} \le \sum_{i=1}^\infty b^{-(iM - r)} = \frac{b^{-(M - r)}}{1 - b^{-M}} \le \frac{b^{-(s+1)}}{1 - b^{-M}} =: \varepsilon.
$$
Thus the open circle arc $(-\varepsilon, \varepsilon) \subset \mathbb{T}$ of length $2\varepsilon$ receives limiting mass at least $\frac{M - s}{M} = 1 - \frac{s}{2^k}$, proving $D_\infty(Y_b / D_k(b); b) \ge 1 - \frac{s}{2^k} - 2\varepsilon$. Taking $s = k$ at $b = 2$ gives $1 - \frac{k}{2^k} - \frac{2^{-k}}{1 - 2^{-2^k}} > 1 - \frac{k + 2}{2^k}$ (checked explicitly for $2 \le k \le 8$, and trivial for $k \ge 3$ since $1 - 2^{-2^k} > \frac{1}{2}$).

*(3)* Put $M := 2^k$ and $d := 2^M - 1$. Since $D_{k+1}(2) = D_k(2)(2^M - 1)$, equation (3.5) at level $k + 1$ gives
$$
2^{2M - 1} \frac{Y_2}{2^M - 1} = D_k(2)\, Y_{2^{2M}} = \sum_{n=0}^\infty (-1)^{t_n} D_k(2)\, 2^{-2Mn}.
$$
Let $\nu_k$ be the limiting orbit measure of $\{2^r (D_k(2) Y_{2^{2M}})\}$ on $[0, 1)$, with CDF $F_k(t) := \nu_k([0, t))$ and $g_k(t) := F_k(t) - t$. Within each $2M$-bit block $n$, write $j := 2M - r \in \{1, 2, \dots, 2M\}$; then the fractional part at shift $2Mn + r$ is
$$
x_{n, j} := \Bigl\{(-1)^{t_{n+1}} D_k(2) 2^{-j} + (-1)^{t_{n+2}} D_k(2) 2^{-(2M + j)} + \cdots\Bigr\}.
$$
Split the $2M$ phases into two halves (each of total mass $\frac{1}{2}$):
- *Zero/one boundary half ($j \in \{M + 1, \dots, 2M\}$):* Since $D_k(2) = 2^{M-1} \prod_{i=0}^{k-1}(1 - 2^{-2^i}) < 2^{M-1} \cdot \frac{1}{2} = 2^{M-2}$ (for $k \ge 1$), every $j \ge M + 1$ satisfies $D_k(2) 2^{-j} \in (0, 2^{-(j - M + 1)} Y_2 \cdot (1 + O(2^{-M})))$. When $t_{n+1} = 0$ (frequency $\frac{1}{2}$), $x_{n, j}$ lies in $(0, \frac{1}{4} Y_2 + 2^{-M}) \subset (0, \frac{1}{2} x_{\min})$; when $t_{n+1} = 1$ (frequency $\frac{1}{2}$), $x_{n, j}$ lies in $(1 - \frac{1}{2} x_{\min}, 1)$. In particular, for $t_+ := 2^{-(k+1)} Y_2$, all $M - k$ phases $j \ge M + k + 1$ with $t_{n+1} = 0$ fall in $[0, t_+)$, giving
  $$
  g_k(t_+) \ge \frac{M - k}{4 M} - t_+ = \frac{1}{4} - O\!\left(\frac{k}{2^k}\right),
  $$
  and symmetrically at $t_- := 1 - 2^{-(k+1)} Y_2$, $g_k(t_-) \le -\frac{1}{4} + O\!\left(\frac{k}{2^k}\right)$, so $\liminf_{k \to \infty} D(\nu_k) \ge \frac{1}{4} - (-\frac{1}{4}) = \frac{1}{2}$.
- *Thue–Morse half ($j \in \{1, \dots, M\}$):* Put $u := M - 1 - j \in \{-1, 0, \dots, M - 2\}$. For the $M - k$ phases $j \in \{k + 1, \dots, M\}$ (all but mass $\frac{k}{2M} \to 0$), we have $0 \le D_k(2) 2^{-j} - 2^u Y_2 \le 2^{u + 1 - M} \le 2^{1 - k}$, and the subsequent tail is $\le 2^{-M} \le 2^{-k}$, so $x_{n, j}$ lies within $\delta_k := 3 \cdot 2^{-k}$ of $\{(-1)^{t_{n+1}} 2^u Y_2\}$. By unique ergodicity and $t \mapsto 1 - t$ symmetry of $\nu_{\mathrm{TM}}$ (whose CDF $F_{\mathrm{TM}}$ is uniformly continuous on $[0, 1]$), the contribution of the Thue–Morse half to $F_k(t)$ converges **uniformly over $t \in [0, 1]$** to $\frac{1}{2} F_{\mathrm{TM}}(t)$!

Now bound $g_k(t)$ uniformly across ALL $t \in [0, 1]$:
- On $[x_{\min}, x_{\max}]$: uniformly in $t$, $F_k(t) = \frac{1}{4} + \frac{1}{2} F_{\mathrm{TM}}(t) + o_k(1)$, hence
  $$
  g_k(t) = \frac{1}{4} + \frac{1}{2} F_{\mathrm{TM}}(t) - t + o_k(1).
  $$
  By Theorem 2.3 and Corollary 2.4, $F_{\mathrm{TM}}(t) - t \in [-\frac{1}{2} Y_2,\, +\frac{1}{2} Y_2] = [-x_{\min},\, +x_{\min}]$ for every $t \in [0, 1]$! Therefore, for EVERY $t \in [x_{\min}, x_{\max}]$:
  1. $F_{\mathrm{TM}}(t) - 2t = (F_{\mathrm{TM}}(t) - t) - t \le x_{\min} - x_{\min} = 0 \implies \frac{1}{4} + \frac{1}{2} F_{\mathrm{TM}}(t) - t \le +\frac{1}{4}$;
  2. $(1 - t) + (F_{\mathrm{TM}}(t) - t) \ge (1 - x_{\max}) - x_{\min} = x_{\min} - x_{\min} = 0 \implies \frac{1}{4} + \frac{1}{2} F_{\mathrm{TM}}(t) - t \ge -\frac{1}{4}$!
- On $[0, x_{\min})$: $F_k(t) \le \frac{1}{4} + o_k(1)$ (only the $0^+$ mass of $\frac{1}{4}$ plus $o_k(1)$ leaks below $x_{\min}$), so $g_k(t) \le \frac{1}{4} + o_k(1)$; meanwhile, since $x_{\min} = \frac{1}{2} Y_2 < \frac{1}{4}$ (certified in `scripts/phase42_wildcard_gemini.py`, part 3e: $Y_2 < \frac{1}{2}$), $g_k(t) \ge -t \ge -x_{\min} > -\frac{1}{4}$!
- On $(x_{\max}, 1]$: symmetrically $F_k(t) \ge \frac{3}{4} - o_k(1)$ gives $g_k(t) \ge -\frac{1}{4} - o_k(1)$, and $g_k(t) \le 1 - t \le 1 - x_{\max} = x_{\min} < +\frac{1}{4}$!

Hence $\limsup_{k \to \infty} \sup_t g_k(t) \le +\frac{1}{4}$ and $\liminf_{k \to \infty} \inf_t g_k(t) \ge -\frac{1}{4}$, so $\limsup_{k \to \infty} D(\nu_k) \le \frac{1}{2}$, proving $\lim_{k \to \infty} D_\infty(Y_2 / (2^{2^k} - 1); 2) = \frac{1}{2}$!

*(4)* For each listed squarefree Fermat-product divisor $d \mid D_k(2)$ (with $k = 2$ for $d = 3$; $k = 3$ for $d \in \{5, 15\}$; $k = 4$ for $d \in \{17, 51, 85, 255\}$; $k = 5$ for $d = 257$), we have both $2^{2^k} \equiv 1 \pmod d$ and $D_k(2) \equiv 0 \pmod d$. Writing $n = 2^k q + j$ ($0 \le j < 2^k$) in (3.2) and (3.4) yields
$$
2 S_{2^k q + j}(2) = \bigl(2^{2^k q + j} - 1\bigr) - T_{2^k q + j}(2) \equiv (2^j - 1) - (-1)^{t_q} T_j(2) \pmod d.
$$
Because $d$ is odd, the carry remainder $r_n := S_n(2) \bmod d$ depends solely on $j \in \{0, \dots, 2^k - 1\}$ and the single bit $t_q \in \{0, 1\}$, and in particular returns to $r_{2^{k+1}} = 0$. Since $t_q$ takes the values $0$ and $1$ with exact limiting frequency $\frac{1}{2}$ each, the limiting frequency of every binary digit of $\tau_2 / d$ equals the exact average over the two blocks $t_q = 0$ ($0 \le n < 2^k$) and $t_q = 1$ ($2^k \le n < 2^{k+1}$), i.e., over the first $P = 2^{k+1}$ shifts. By (3.4), the $n$-th binary digit $\lfloor 2 \cdot \frac{r_n + \{2^n \tau_2\}}{d} \rfloor$ equals $1$ if and only if $2 r_n \ge d$, or $2 r_n = d - 1$ and $t_n = 1$ (since $\{2^n \tau_2\} \in (0, \frac{1}{2})$ when $t_n = 0$ and $\{2^n \tau_2\} \in (\frac{1}{2}, 1)$ when $t_n = 1$). Evaluating this exact finite sum over $0 \le n < 2^{k+1}$ in [`scripts/phase42_wildcard_gemini.py`](../../scripts/phase42_wildcard_gemini.py) (`verify_theorem_3`, part 3c) certifies every entry in the table with zero error. $\square$

### Corollary 3.3 (Full-span zero-dimension rational-scaling spectrum & structural limitation — `Paper proof` + `External input`)

Fix any integer radix $b \ge 2$. Then:
1. For every $x \in \{Y_b, \tau_b\}$ and every integer $d \ge 1$ with $\gcd(b, d) = 1$, we have $x / d \notin K_b$ and zero base-$b$ finite-state strong dimension: $\operatorname{Dim}_{FS}(x / d;\; b) = 0$.
2. As $d$ ranges over integers coprime to $b$, the exact limiting discrepancies of $Y_b / d$ span the **full interval from $0$ to $1$**:
   $$
   \inf_{\gcd(d, b) = 1} D_\infty\!\left(\frac{Y_b}{d};\; b\right) = 0, \qquad \sup_{\gcd(d, b) = 1} D_\infty\!\left(\frac{Y_b}{d};\; b\right) = 1,
   $$
   while for $\tau_b$ we have $\inf_{\gcd(d, b) = 1} D_\infty(\tau_b / d; b) = 0$ (and $\sup_{\gcd(d, b) = 1} D_\infty(\tau_b / d; b) \ge Y_b$; whether this supremum equals $1$ remains `Open`).
3. **Structural limitation (new methodological insight complementing `BA-01`–`BA-125`):** Neither vanishing finite-state dimension ($\operatorname{Dim}_{FS} = 0$, zero topological entropy) nor exclusion from $K_b$ provides any nontrivial uniform lower or upper bound on $D_\infty(x/d; b)$ across rational multiples of a single automatic constant, and simple normality in base $2$ is **not** preserved under division by odd integers $d$ (holding at every non-Fermat-order $d$, yet failing at Fermat-order $d$ for $\tau_2 / d$).

**Proof.** For (1): dividing by $d$ acts as a finite-state transducer of $d$ carry states on the base-$b$ digit stream of $x$, so the base-$b$ digit sequence of $x / d$ remains $2$-automatic of linear subword complexity $p(L) \le C_{b,d} L$. Hence its aligned block entropy satisfies $H_L \le \log(C_{b,d} L) = o(L)$, giving $\operatorname{Dim}_{FS}(x/d; b) = 0$ by Bourke–Hitchcock–Vinodchandran (2005) (`External input`). Moreover, $x/d \notin K_b$ because $x \notin K_b$ (`GF-32`) and $K_b$ is closed under integer multiplication ($x = d \cdot (x/d)$).

For (2): there are infinitely many non-dyadic-order primes $p \nmid b$ (for every odd prime $q$, every prime divisor $p$ of $(b^q - 1)/(b - 1)$ with $p \nmid q$ has odd multiplicative order $\mathrm{ord}_p(b) = q$, hence is non-dyadic-order). Along such denominators, Theorem 3.1 gives $D_\infty(x/d; b) = D_\infty(x; b)/d \to 0$ for both $x = Y_b$ and $x = \tau_b$. Along $d = D_k(b)$, Theorem 3.2(2) gives $D_\infty(Y_b / D_k(b); b) \to 1$. $\square$

> **Remark (Bridge between $\tau_2 / D_k(2)$ and Mahler's open binary partition constant $X_2 = 1/Y_2$, `EA-26`).** For $\tau_2$, equation (3.4) and Theorem 3.2(1) yield $2^{2^k} \frac{\tau_2}{D_k(2)} = \frac{2^{2^k - 1}}{D_k(2)} - \frac{1}{2} Y_{2^{2^k}}$. Because $D_k(2) = 2^{2^k - 1} Y_2 \cdot (1 + O(2^{-2^k}))$, the rational term $2^{2^k - 1} / D_k(2)$ equals $X_2 + O(2^{-2^k})$: its repeating $2^k$-bit binary block tracks Mahler's binary partition constant $X_2 = 1/Y_2$ (`EA-26`) for its first $2^k$ bits. Thus determining $\sup_d D_\infty(\tau_2 / d; 2)$ directly entangles with the open digit distribution of $X_2$, whereas $Y_2 / D_k(2)$ cancels the rational offset cleanly and escapes to $D_\infty \to 1$.

---

## 4. Exact Discrepancies and Finite Normality Orders of Rudin–Shapiro $\rho_b$ and Regular Paperfolding $P_b$

Theorem 1.2 is not specific to Thue–Morse. We apply it to the two other iconic automatic sequences of combinatorics on words — Rudin–Shapiro and regular paperfolding — revealing a striking hierarchy of **exact finite binary normality orders** ($1$ for Thue–Morse, $2$ for Paperfolding, $3$ for Rudin–Shapiro, all at $\operatorname{Dim}_{FS} = 0$) and **exact closed-form transcendental discrepancies** in every radix $b \ge 2$.

### Theorem 4.1 (Rudin–Shapiro constant $\rho_b$: exact order $3$ and two-regime discrepancy — `Paper proof` + `Finite certificate`)

Let $a_n := e_{11}(n) \bmod 2 \in \{0, 1\}$ ($n \ge 0$) be the Rudin–Shapiro sequence (counting overlapping occurrences of `11` in the binary expansion of $n$), and put $\rho_b := \sum_{n=0}^\infty a_n b^{-(n+1)}$ for integer $b \ge 2$. Then:

1. In base $2$, $\rho_2$ has **exact normality order $3$** (every binary word of length $1, 2, 3$ occurs with exact frequency $2^{-1}, 2^{-2}, 2^{-3}$, while length-$4$ binary words take frequencies in $\{\frac{1}{32}, \frac{3}{32}\}$), with $\operatorname{Dim}_{FS}(\rho_2; 2) = 0$ (`External input` for $\operatorname{Dim}_{FS}$).
2. Its exact limiting base-$b$ extreme discrepancy obeys the two-regime closed form:
   $$
   D_\infty(\rho_b;\; b) = \begin{cases} \dfrac{797 + \rho_2}{8192} \in [0.097298676285,\; 0.097298676286] & (b = 2), \\[8pt] \dfrac{b - 2}{b - 1} + \dfrac{2}{b}\rho_b & (b \ge 3). \end{cases} \tag{4.1}
   $$

**Proof.** The Rudin–Shapiro sequence is the letter-to-letter coding $\phi(A) = \phi(B) = 0$, $\phi(C) = \phi(D) = 1$ of the fixed point $\mathbf{u} = \sigma_{\mathrm{RS}}^\infty(A)$ of the primitive $2$-uniform morphism
$$
\sigma_{\mathrm{RS}} : \quad A \mapsto AB, \quad B \mapsto AC, \quad C \mapsto DB, \quad D \mapsto DC.
$$
By unique ergodicity of $(X_{\mathrm{RS}}^{\mathrm{sym}}, S, \mu)$, the four letters have frequency $\frac{1}{4}$ each, and the $8$ legal symbolic pairs $\{AB, AC, BA, BD, CA, CD, DB, DC\}$ have frequency $\frac{1}{8}$ each.

**Step 1 (Order-3 normality and frequency floor).** Direct exact desubstitution in `scripts/phase42_wildcard_gemini.py` (`verify_theorem_4`, part 4a) verifies that all $2, 4, 8$ binary words of lengths $1, 2, 3$ have uniform frequencies $\frac{1}{2}, \frac{1}{4}, \frac{1}{8}$, while the $16$ binary words of length $4$ take frequencies in $\{\frac{1}{32}, \frac{3}{32}\}$, proving (1). Note also that $\sigma_{\mathrm{RS}}$ is **recognizable** with synchronization radius $2$: every symbolic word $w$ of length $L \ge 3$ has unique alignment parity (since $A, D$ occur only at even positions of $\sigma_{\mathrm{RS}}$-blocks and $B, C$ occur only at odd positions!). Hence for every $L \ge 3$, every legal symbolic word $w \in \mathcal{L}_L(X_{\mathrm{RS}}^{\mathrm{sym}})$ satisfies $\mu([w]) = \frac{1}{2}\mu([v])$ for a preimage $v$ of length $m \le \lfloor L/2 \rfloor + 1$ (summing over at most $2$ border letters if $L$ is odd or even-shifted; in particular $\mu([w]) \ge \frac{1}{2}\min_{v \in \mathcal{L}_m} \mu([v])$). By induction on $k \ge 1$ starting from $\min_{L=2} = \frac{1}{8}$, every legal symbolic (and hence every legal binary) word $u$ of length $2^{k-1} + 1 < L \le 2^k + 1$ satisfies
$$
\mu_{\mathrm{RS}}([u]) \ge \frac{1}{8 \cdot 2^k}.
$$
Checking $(\star)$:
- At $b = 2$: for $L = 7, 8, 9$ ($k = 3$), $\frac{1}{64} = 2^{-6} \ge 2^{-(L-1)}$; for every $k \ge 4$ and $L \ge 2^{k-1} + 2$, we have $L - 1 \ge 2^{k-1} + 1 \ge k + 3$ (since $2^{k-1} \ge k + 2$ for $k \ge 4$), so $2^{L-1} \ge 8 \cdot 2^k$. Thus **$L_0 = 6$** satisfies $(\star)$ at $b = 2$.
- At $b \ge 3$: for $L = 5$ ($k = 2$), $\frac{1}{32} > \frac{1}{81} = 3^{-4} \ge b^{-4}$; for $k \ge 3$ and $L \ge 2^{k-1} + 2$, $3^{L-1} \ge 3^{k+2} > 8 \cdot 2^k$. Thus **$L_0 = 4$** satisfies $(\star)$ for all $b \ge 3$.

**Step 2 (Exact extremal words via strict order-preservation).** Under the order $A < B < C < D$, the composite map $\phi \circ \sigma_{\mathrm{RS}}$ maps $\{A, B, C, D\}$ bijectively and strictly order-preservingly onto $\{00, 01, 10, 11\}$:
$$
\phi(\sigma_{\mathrm{RS}}(A)) = \mathtt{00} < \phi(\sigma_{\mathrm{RS}}(B)) = \mathtt{01} < \phi(\sigma_{\mathrm{RS}}(C)) = \mathtt{10} < \phi(\sigma_{\mathrm{RS}}(D)) = \mathtt{11}.
$$
Therefore, for any two symbolic sequences $\omega, \eta \in X_{\mathrm{RS}}^{\mathrm{sym}}$ starting at an even $\sigma_{\mathrm{RS}}$-boundary,
$$
\phi(\sigma_{\mathrm{RS}}(\omega)) <_{\mathrm{lex}} \phi(\sigma_{\mathrm{RS}}(\eta)) \iff \omega <_{\mathrm{lex}} \eta \quad \text{in } \{A < B < C < D\}^{\mathbb{Z}_{\ge 0}}. \tag{4.2}
$$
This determines all three required extremizers explicitly:
1. *Global maximum $x_{\max} = \max \pi(X_{\mathrm{RS}})$ and minimum $x_{\min} = \min \pi(X_{\mathrm{RS}})$:*
   Let $M_D := \sigma_{\mathrm{RS}}^\infty(D)$, whose coding is $\phi(M_D) = \overline{\mathbf{a}} = (1 - a_n)_{n \ge 0}$ (as the involution $A \leftrightarrow D, B \leftrightarrow C$ commutes with $\sigma_{\mathrm{RS}}$ and flips $\phi$). By (4.2), $M_D$ maximizes all even-boundary sequences in $X_{\mathrm{RS}}^{\mathrm{sym}}$ and starts with $\phi(M_D) = \mathtt{1110\dots}$. At an odd boundary (which must begin with $B$ or $C$), the unique odd-position letter coding to $1$ is $C$, followed by an even-boundary sequence bounded above by $M_D$. Moreover, $C \cdot M_D \in X_{\mathrm{RS}}^{\mathrm{sym}}$ because $CD$ is a legal pair and $\sigma_{\mathrm{RS}}^{2r}(C)$ ends in $C$ for every $r \ge 1$ (since $\sigma_{\mathrm{RS}}(C) = DB$ ends in $B$ and $\sigma_{\mathrm{RS}}(B) = AC$ ends in $C$), so $C \cdot \sigma_{\mathrm{RS}}^{2r}(D)$ is legal for all $r \ge 1$. Since $\phi(C \cdot M_D) = 1 \cdot \overline{\mathbf{a}} = \mathtt{11110110\dots}$ beats $\mathtt{1110\dots}$, we obtain $\max \pi(X_{\mathrm{RS}}) = \pi(1 \cdot \overline{\mathbf{a}}) = \frac{1}{b-1} - \frac{\rho_b}{b}$, and by complement symmetry $\min \pi(X_{\mathrm{RS}}) = \pi(0 \cdot \mathbf{a}) = \frac{\rho_b}{b}$.
2. *Binary extremizer $b_{\mathtt{010010}} = \max \pi(X_{\mathrm{RS}} \cap [\mathtt{010010}])$:*
   Let $\omega \in X_{\mathrm{RS}}^{\mathrm{sym}}$ satisfy $\phi(\omega) \in [\mathtt{010010}]$. Because $A, D$ sit only at even $\sigma_{\mathrm{RS}}$-positions and $B, C$ only at odd positions, an odd-aligned preimage would be forced to start $\mathtt{BDBACA} = B \cdot DB \cdot AC \cdot A$, whose desubstitution begins with $\{A, C\} \cdot C \cdot B \cdot \{A, B\}$; this is impossible because both $CC$ and $CB$ are forbidden pairs (the only legal pairs starting with $C$ are $CA$ and $CD$). Hence $\omega$ must be **even-aligned**: the blocks $(\mathtt{01})(\mathtt{00})(\mathtt{10})$ uniquely force $\omega = \sigma_{\mathrm{RS}}(\eta)$ with $\eta \in X_{\mathrm{RS}}^{\mathrm{sym}} \cap [\mathtt{BAC}]$.
   By (4.2), maximizing $\phi(\omega)$ maximizes $\eta \in X_{\mathrm{RS}}^{\mathrm{sym}} \cap [\mathtt{BAC}]$. Since $B$ is odd and $AC = \sigma_{\mathrm{RS}}(B)$, we have $\eta = B \cdot \sigma_{\mathrm{RS}}(\zeta)$ where $\zeta$ starts with $B$ and is preceded by $A$ or $C$ (the two letters whose $\sigma_{\mathrm{RS}}$-image ends in $B$). Because $CB$ is forbidden and $AB$ is legal, the preceding letter must be $A$, so $\eta = S(\sigma_{\mathrm{RS}}(A \cdot \zeta))$. Writing $\zeta = B \cdot \sigma_{\mathrm{RS}}(\xi)$ (as $B$ is odd) gives $A \cdot \zeta = AB \cdot \sigma_{\mathrm{RS}}(\xi) = \sigma_{\mathrm{RS}}(A \cdot \xi)$, where $A \cdot \xi \in X_{\mathrm{RS}}^{\mathrm{sym}}$. To maximize $\xi$ subject to $A \cdot \xi$ being legal (so $\xi$ starts with $B$ or $C$), the optimal start is $C$ followed by the maximal even-boundary tail $M_D$, namely $\xi = C \cdot M_D$: indeed $A \cdot C \cdot M_D = \sigma_{\mathrm{RS}}(B \cdot M_D)$, and $B \cdot M_D \in X_{\mathrm{RS}}^{\mathrm{sym}}$ because $BD$ is legal and $\sigma_{\mathrm{RS}}^{2r}(B)$ ends in $B$ for all $r \ge 1$. Tracing back the chain gives
   $$
   \eta = S\bigl(\sigma_{\mathrm{RS}}(A \cdot \zeta)\bigr) = S\bigl(\sigma_{\mathrm{RS}}^2(A \cdot \xi)\bigr) = S\bigl(\sigma_{\mathrm{RS}}^3(B \cdot M_D)\bigr),
   $$
   and hence
   $$
   \max\bigl(X_{\mathrm{RS}}^{\mathrm{sym}} \cap \phi^{-1}[\mathtt{010010}]\bigr) = \sigma_{\mathrm{RS}}(\eta) = S^2\bigl(\sigma_{\mathrm{RS}}^4(B \cdot M_D)\bigr).
   $$
   Expanding $\sigma_{\mathrm{RS}}^4(B) = \mathtt{AB\,ACABDBDCDBABDB}$ explicitly and applying $S^2$ yields $\mathtt{ACABDBDCDBABDB} \cdot M_D$, whose binary coding is $\mathtt{01001011100010} \cdot \overline{\mathbf{a}}$. Since $(\mathtt{01001011100010})_2 = 4834$ and $\pi(\overline{\mathbf{a}}) = 1 - \rho_2$, its exact binary value is
   $$
   b_{\mathtt{010010}} = \frac{4834 + (1 - \rho_2)}{2^{14}} = \frac{4835 - \rho_2}{16384}.
   $$

**Step 3 (Exact finite-depth audits).**
- *At $b = 2$ ($L_0 = 6$, 36 cylinders):* Since $F(b_{\mathtt{010010}}) = \frac{11}{32}$, we get $g(b_{\mathtt{010010}}) = \frac{11}{32} - \frac{4835 - \rho_2}{16384} = \frac{797 + \rho_2}{16384}$, and by bit-complement symmetry $g(a_{\mathtt{101101}}) = -\frac{797 + \rho_2}{16384}$. In [`scripts/phase42_wildcard_gemini.py`](../../scripts/phase42_wildcard_gemini.py) (`verify_theorem_4`, part 4c), all 36 cylinders of $\mathcal{L}_6(\mathrm{RS})$ are audited with exact depth-$16$ enclosures, certifying that every other endpoint is strictly separated from $\pm \frac{797 + \rho_2}{16384}$. Hence $D_\infty(\rho_2; 2) = 2 \cdot \frac{797 + \rho_2}{16384} = \frac{797 + \rho_2}{8192}$!
- *At $b \ge 3$ ($L_0 = 4$, 16 cylinders):* Here the global extrema are $a_{\mathtt{0000}} = x_{\min} = \frac{\rho_b}{b}$ ($g = -\frac{\rho_b}{b}$) and $b_{\mathtt{1111}} = x_{\max} = \frac{1}{b-1} - \frac{\rho_b}{b}$ ($g = 1 - \frac{1}{b-1} + \frac{\rho_b}{b} = \frac{b-2}{b-1} + \frac{\rho_b}{b}$), whose difference is $\frac{b-2}{b-1} + \frac{2}{b}\rho_b$. Every non-extremal cylinder $w \in \mathcal{L}_4(\mathrm{RS}) \setminus \{\mathtt{0000}\}$ satisfies $a_w < F(a_w) \implies g(a_w) > 0 > g(x_{\min})$, and every $w \ne \mathtt{1111}$ satisfies $x_{\max} - b_w < 1 - F(b_w) \implies g(b_w) < g(x_{\max})$: because both $a_w$ and $x_{\max} - b_w$ are **strictly decreasing** functions of $b \ge 3$ (for every non-minimal $w \in \{0, 1\}^4$, the base-$b$ expansion shrinks strictly as $b$ grows, and $x_{\max} - b_w = \sum_{n \ge 1} ((x_{\max})_n - (b_w)_n) b^{-n}$ starts with a positive leading digit $(x_{\max})_k - (b_w)_k = 1$ and is bounded above by its value at $b = 3$!), verifying these 30 strict inequalities at $b = 3$ (`verify_theorem_4`, part 4d) certifies them simultaneously for **every** $b \ge 3$! $\square$

### Theorem 4.2 (Regular Paperfolding constant $P_b$: exact order $2$, $2$-adic maximizer $P_b^{(-1/3)}$, and two-regime discrepancy — `Paper proof` + `Finite certificate`)

Let $\mathbf{p} = (p_n)_{n \ge 1} = \mathtt{0010011000110110\dots}$ be the regular paperfolding sequence defined by $p_{2n} = p_n$, $p_{4m+1} = 0$, $p_{4m+3} = 1$, and put $P_b := \sum_{n=1}^\infty p_n b^{-n}$ for integer $b \ge 2$. Define the $2$-adic shift constant
$$
P_b^{(-1/3)} := \sum_{n=1}^\infty \bigl(1 - p_{3n - 1}\bigr) b^{-n} = \sum_{j=0}^\infty b^{(4^j - 1)/3} \left(\frac{b^{-2 \cdot 4^j}}{1 - b^{-4^{j+1}}} + \frac{b^{-4^j}}{1 - b^{-2 \cdot 4^{j+1}}}\right). \tag{4.3}
$$
Then:
1. In base $2$, $P_2$ has **exact normality order $2$** (all $2, 4$ words of lengths $1, 2$ occur uniformly with frequencies $\frac{1}{2}, \frac{1}{4}$, while length-$3$ words take frequencies in $\{\frac{1}{16}, \frac{3}{16}\}$), with $\operatorname{Dim}_{FS}(P_2; 2) = 0$ (`External input` for $\operatorname{Dim}_{FS}$).
2. Its exact limiting base-$b$ extreme discrepancy obeys the two-regime closed form:
   $$
   D_\infty(P_b;\; b) = \begin{cases} \dfrac{15}{16} + P_2 - P_2^{(-1/3)} \in [0.184835452876,\; 0.184835452877] & (b = 2), \\[8pt] 1 + \dfrac{1}{b} P_b - P_b^{(-1/3)} & (b \ge 3). \end{cases} \tag{4.4}
   $$

**Proof.** Grouping $\mathbf{p}$ into $2$-blocks $A = \mathtt{00}$, $B = \mathtt{10}$, $C = \mathtt{01}$, $D = \mathtt{11}$ realizes $\mathbf{p}$ via the primitive $2$-uniform morphism $\sigma_{\mathrm{PF}}(A) = AB$, $\sigma_{\mathrm{PF}}(B) = CB$, $\sigma_{\mathrm{PF}}(C) = AD$, $\sigma_{\mathrm{PF}}(D) = CD$ (fixed point $\sigma_{\mathrm{PF}}^\infty(A)$), whose legal symbolic pairs $\{AB, AD, BA, BC, CB, CD, DA, DC\}$ each have frequency $\frac{1}{8}$.

**Step 1 (Order-2 normality and exact frequency floor).** Direct desubstitution (`verify_theorem_4`, part 4e) proves exact frequencies $\frac{1}{2}$ (length $1$), $\frac{1}{4}$ (length $2$), and $\{\frac{1}{16}, \frac{3}{16}\}$ (length $3$), establishing (1). Because the odd positions of $\mathbf{p}$ strictly alternate $0, 1, 0, 1, \dots$, every word of length $L \ge 4$ has unique parity alignment; passing to the $2$-block morphism (where $A, C$ sit at even indices and $B, D$ at odd indices) gives the exact cylinder floor
$$
\min_{u \in \mathcal{L}_L(\mathrm{PF})} \mu_{\mathrm{PF}}([u]) = \frac{1}{2^{k + 2}} \qquad \text{for } 2^{k-1} < L \le 2^k \quad (k \ge 3),
$$
with $\min_{L=3} = \frac{1}{16}$ and $\min_{L=4} = \frac{1}{16}$ (verified for $3 \le L \le 12$ in `verify_theorem_4`, part 4e). Checking $(\star)$:
- At $b = 2$: for $L = 6, 7, 8$ ($k = 3$), $\frac{1}{32} = 2^{-5} \ge 2^{-(L-1)}$; for every $k \ge 4$ and $L \ge 2^{k-1} + 1$, $L - 1 \ge 2^{k-1} \ge k + 2$ (by induction from $2^3 = 8 > 6$ at $k = 4$). Thus **$L_0 = 5$** satisfies $(\star)$ at $b = 2$.
- At $b \ge 3$: for $L = 4$ ($k = 2$), $\frac{1}{16} > \frac{1}{27} = 3^{-3} \ge b^{-3}$; for $k \ge 3$ and $L \ge 2^{k-1} + 1$, $3^{L-1} \ge 3^{2^{k-1}} \ge 2^{k+2}$. Thus **$L_0 = 3$** satisfies $(\star)$ for all $b \ge 3$.

**Step 2 (Exact $2$-adic parameterization and greedy proofs of the three extremizers).** Extend $p$ continuously to $\mathbb{Z}_2 \setminus \{0\}$ by setting $p(2^v u) := \frac{(u \bmod 4) - 1}{2}$ for $u \in \mathbb{Z}_2^\times$. Because $p(n + k)$ depends only on $k \bmod 2^{v_2(n + k) + 2}$, the paperfolding subshift $X_{\mathrm{PF}} = \overline{\{S^k(\mathbf{p}) : k \ge 0\}}$ consists precisely of all sequences $\omega_n = p(n + \alpha)$ ($\alpha \in \mathbb{Z}_2$), with a single free bit $\omega_m \in \{0, 1\}$ whenever $-\alpha = m \in \mathbb{Z}_{\ge 1}$ (realized by $k_r = -m + 2^r \to \alpha$ giving $0$ and $k_r' = -m + 3 \cdot 2^r \to \alpha$ giving $1$).

1. **Global minimum $\min X_{\mathrm{PF}} = 0 \cdot \mathbf{p}$ ($\alpha = -1$, free bit $\omega_1 = 0$, value $P_b / b$):**
   Let $\omega \in X_{\mathrm{PF}}$ satisfy $\omega \le_{\mathrm{lex}} 0 \cdot \mathbf{p} = \mathtt{0001\dots}$. Since $\omega_1 = \omega_3 = 0$, $\alpha$ must be odd (otherwise $1 + \alpha$ and $3 + \alpha$ are consecutive odd numbers, forcing $\{\omega_1, \omega_3\} = \{0, 1\}$). Then $2 + \alpha$ is odd and $\omega_2 = 0$ forces $2 + \alpha \equiv 1 \pmod 4$, i.e. $\alpha \equiv -1 \pmod 4$. Inductively suppose $\alpha \equiv -1 \pmod{2^k}$ ($k \ge 2$) and write $\alpha = -1 + c \cdot 2^k$ ($c \in \mathbb{Z}_2$). For every $2 \le n \le 2^{k-1}$, $v_2(n - 1) \le k - 2$, so $n + \alpha \equiv n - 1 \pmod{4 \cdot 2^{v_2(n-1)}}$, forcing $\omega_n = p_{n-1} = (0 \cdot \mathbf{p})_n$. At $n = 2^{k-1} + 1$, $n + \alpha = 2^{k-1}(1 + 2c) \ne 0$: if $c$ is odd, then $1 + 2c \equiv 3 \pmod 4$, giving $\omega_{2^{k-1}+1} = 1 > 0 = p_{2^{k-1}}$, contradiction! Thus $c$ is even, so $\alpha \equiv -1 \pmod{2^{k+1}}$. By induction, $\alpha = -1$ and $\omega = 0 \cdot \mathbf{p}$.
2. **Minimum of $X_{\mathrm{PF}} \cap [\mathtt{001}]$ is $\mathbf{p}$ ($\alpha = 0$, value $P_b$):**
   Let $\omega \in X_{\mathrm{PF}} \cap [\mathtt{001}]$ satisfy $\omega \le_{\mathrm{lex}} \mathbf{p} = \mathtt{0010\dots}$. If $\alpha$ were odd, $\omega_2 = 0$ would force $2 + \alpha \equiv 1 \pmod 4$, hence $4 + \alpha \equiv 3 \pmod 4$ (odd, nonzero), giving $\omega_4 = 1 > 0 = p_4$, contradiction! Thus $\alpha$ is even, and $\omega_1 = 0$ forces $1 + \alpha \equiv 1 \pmod 4$, i.e. $\alpha \equiv 0 \pmod 4$. Inductively assume $\alpha = c \cdot 2^k$ ($k \ge 2$): for $1 \le n < 2^{k-1}$, $v_2(n) \le k - 2$ forces $\omega_n = p_n$; at $n = 2^{k-1}$, $n + \alpha = 2^{k-1}(1 + 2c) \ne 0$ gives $\omega_{2^{k-1}} = 1 > 0 = p_{2^{k-1}}$ whenever $c$ is odd. Thus $c$ is even, $\alpha \equiv 0 \pmod{2^{k+1}}$, so $\alpha = 0$ and $\omega = \mathbf{p}$.
3. **Global maximum $\max X_{\mathrm{PF}} = (p(n - \frac{1}{3}))_{n \ge 1} = (1 - p_{3n - 1})_{n \ge 1}$ ($\alpha = -\frac{1}{3}$, value $P_b^{(-1/3)}$):**
   First note that $3(n - \frac{1}{3}) = 3n - 1$ has the same $2$-adic valuation as $n - \frac{1}{3}$, and multiplying the odd part by $3 \equiv -1 \pmod 4$ exchanges residue classes $1 \leftrightarrow 3 \pmod 4$, so $b_n := p(n - \frac{1}{3}) = 1 - p_{3n - 1}$ for every $n \ge 1$! Write $s_k := \frac{4^k - 1}{3}$ ($s_1 = 1, s_2 = 5, \dots$, so $s_k \to -\frac{1}{3}$ in $\mathbb{Z}_2$). Let $\omega \in X_{\mathrm{PF}}$ satisfy $\omega \ge_{\mathrm{lex}} \mathbf{b}$. Since $\mathbf{b}$ starts `111...`, $\omega_1 = \omega_3 = 1$ forces $\alpha$ odd, and $\omega_2 = 1$ forces $2 + \alpha \equiv 3 \pmod 4$, i.e. $\alpha \equiv 1 = s_1 \pmod 4$.

   Inductively assume $\alpha \equiv s_k \pmod{4^k}$ ($k \ge 1$) and write $\alpha \equiv s_k + c_0 4^k + c_1 2 \cdot 4^k \pmod{4^{k+1}}$ with $c_0, c_1 \in \{0, 1\}$.
   - Set $n_1 := 2^{2k-1} - s_k = \frac{2^{2k-1} + 1}{3}$. For every $1 \le n < n_1$, we have $s_k < n + s_k < 2^{2k-1}$, so $v_2(n + s_k) \le 2k - 2$, forcing $\omega_n = b_n$. At $n = n_1$, $n_1 + \alpha \equiv 2^{2k-1}(1 + 2 c_0) \pmod{2^{2k+1}}$ gives $\omega_{n_1} = c_0$, whereas $b_{n_1} = p(\frac{2^{2k-1}}{3}) = 1$ (since $3^{-1} \equiv 3 \pmod 4$). Thus $\omega \ge_{\mathrm{lex}} \mathbf{b}$ forces **$c_0 = 1$**, i.e. $\alpha \equiv s_{k+1} + c_1 2^{2k+1} \pmod{4^{k+1}}$.
   - Set $n_2' := 3 \cdot 4^k - s_{k+1} = \frac{5 \cdot 4^k + 1}{3}$. For every $1 \le n < n_2'$ with $v_2(n + s_{k+1}) \le 2k - 1$, $4 \cdot 2^{v_2(n+s_{k+1})} \le 2^{2k+1}$, forcing $\omega_n = b_n$. Since $4^k < s_{k+1} < 2 \cdot 4^k$, the ONLY $n \in [1, n_2')$ with $v_2(n + s_{k+1}) \ge 2k$ is $n_2 := 2 \cdot 4^k - s_{k+1}$, where $b_{n_2} = p(\frac{2 \cdot 4^k}{3}) = 1$ (so $\omega_{n_2}$ cannot strictly exceed $b_{n_2}$). At $n = n_2'$, $n_2' + \alpha \equiv 4^k(3 + 2 c_1) \pmod{4^{k+1}}$ gives $\omega_{n_2'} = 1 - c_1$, whereas $b_{n_2'} = p(\frac{5 \cdot 4^k}{3}) = 1$ (since $5 \cdot 3^{-1} \equiv 3 \pmod 4$). Thus $\omega \ge_{\mathrm{lex}} \mathbf{b}$ forces **$c_1 = 0$**, i.e. $\alpha \equiv s_{k+1} \pmod{4^{k+1}}$.

   By induction, $\alpha = -\frac{1}{3}$ uniquely, proving $\max X_{\mathrm{PF}} = \mathbf{b}$!

**Step 3 (Quartic Mahler functional equation for $P_b^{(-1/3)}$).** Splitting $b_n = 1 - p_{3n - 1}$ modulo $4$ and $8$:
- $n = 4m + 2$: $3n - 1 = 12m + 5 \equiv 1 \pmod 4 \implies b_{4m+2} = 1$;
- $n = 4m + 4$: $3n - 1 = 12m + 11 \equiv 3 \pmod 4 \implies b_{4m+4} = 0$;
- $n = 8r + 1$: $3n - 1 = 2(12r + 1) \implies b_{8r+1} = 1$; $n = 8r + 5$: $3n - 1 = 2(12r + 7) \implies b_{8r+5} = 0$;
- $n = 4m + 3$: $3n - 1 = 4(3(m + 1) - 1) \implies b_{4m+3} = b_{m+1}$.

Hence $f(q) := \sum_{n=1}^\infty b_n q^n$ obeys the exact quartic Mahler functional equation
$$
f(q) = \frac{q^2}{1 - q^4} + \frac{q}{1 - q^8} + q^{-1} f(q^4),
$$
and iterating yields (4.3) (certified to $2^{-160}$ at $b = 2$ in `verify_theorem_4`, part 4f).

**Step 4 (Exact finite-depth audits).**
- *At $b = 2$ ($L_0 = 5$, 18 cylinders):* Here $b_{\mathtt{11100}} = P_2^{(-1/3)}$ ($F = 1$, $g = 1 - P_2^{(-1/3)}$) and $a_{\mathtt{00100}} = P_2$ ($F = \mu_{\mathrm{PF}}([\mathtt{000}]) = \frac{1}{16}$, $g = \frac{1}{16} - P_2$ — note that $a_{\mathtt{00100}}$ beats $x_{\min} = P_2 / 2$ because $\frac{1}{16} - P_2 \approx -0.09568 < -0.07909 \approx -P_2 / 2$!). Auditing all 18 cylinders of $\mathcal{L}_5(\mathrm{PF})$ at depth $16$ (`verify_theorem_4`, part 4g) certifies strict separation for all other endpoints, yielding $D_\infty(P_2; 2) = (1 - P_2^{(-1/3)}) - (\frac{1}{16} - P_2) = \frac{15}{16} + P_2 - P_2^{(-1/3)}$!
- *At $b \ge 3$ ($L_0 = 3$, 8 cylinders):* Here the global extrema revert to $a_{\mathtt{000}} = x_{\min} = P_b / b$ ($g = -P_b / b$) and $b_{\mathtt{111}} = x_{\max} = P_b^{(-1/3)}$ ($g = 1 - P_b^{(-1/3)}$). Checking $a_w < F(a_w)$ ($w \ne \mathtt{000}$) and $x_{\max} - b_w < 1 - F(b_w)$ ($w \ne \mathtt{111}$) at $b = 3$ (`verify_theorem_4`, part 4h) certifies them for all $b \ge 3$ by monotonicity in $b$, proving $D_\infty(P_b; b) = 1 + \frac{1}{b} P_b - P_b^{(-1/3)}$! $\square$

---

## 5. Exact Rational Discrepancy of the Fibonacci Word Constant $\Phi_b$

In sharp contrast to the transcendental discrepancies of the automatic constants $\tau_b, Y_b, \rho_b, P_b$, Theorem 1.2 reveals that the Fibonacci Sturmian constant has an **exact rational** discrepancy across every radix $b \ge 2$.

### Theorem 5.1 (Universal Sturmian lower bound and exact Fibonacci rational discrepancy — `Paper proof` + `Finite certificate`)

For any irrational $\alpha \in (0, 1)$ and integer $b \ge 2$, let $x_{\alpha, b} := \sum_{n=1}^\infty s_n(\alpha) b^{-n}$ be the Sturmian constant with characteristic word $s_n(\alpha) := \lfloor (n+1)\alpha \rfloor - \lfloor n\alpha \rfloor \in \{0, 1\}$.

1. **Universal Sturmian lower bound:** For every irrational $\alpha \in (0, 1)$ and every integer $b \ge 2$,
   $$
   D_\infty(x_{\alpha, b};\; b) \ge 1 - \frac{1}{b}. \tag{5.1}
   $$
2. **Exact Fibonacci word discrepancy:** For $\alpha = \phi^{-1} = \frac{\sqrt{5} - 1}{2}$, letting $\Phi_b := x_{\phi^{-1}, b}$ be the Fibonacci word constant (fixed point of $1 \mapsto 10, 0 \mapsto 1$), we have the **exact rational identity** for **every** integer $b \ge 2$:
   $$
   D_\infty(\Phi_b;\; b) = 1 - \frac{1}{b}. \tag{5.2}
   $$

**Proof.** *(1)* Every Sturmian subshift $X_\alpha$ is uniquely ergodic with atomless pushforward $\nu_{\alpha, b}$. By the classical characterization of extremal Sturmian words (Lothaire, *Algebraic Combinatorics on Words*, Ch. 2), the lexicographically smallest and largest elements of $X_\alpha$ are precisely $0 \cdot \mathbf{c}_\alpha$ and $1 \cdot \mathbf{c}_\alpha$, where $\mathbf{c}_\alpha = (s_n(\alpha))_{n \ge 1}$ is the characteristic Sturmian word itself! (Indeed $0\mathbf{c}_\alpha$ and $1\mathbf{c}_\alpha$ correspond to the two limits $\rho \downarrow 0$ and $\rho \uparrow 1$ of the rotation coding $\lfloor (n+1)\alpha + \rho \rfloor - \lfloor n\alpha + \rho \rfloor$, which are monotone in $\rho$!) Therefore $x_{\max} - x_{\min} = \pi(1\mathbf{c}_\alpha) - \pi(0\mathbf{c}_\alpha) = \frac{1}{b}$, so the outer open gap $(x_{\max}, 1) \cup [0, x_{\min})$ of total length $1 - \frac{1}{b}$ has $\nu_{\alpha, b}$-measure $0$, immediately giving $D_\infty(x_{\alpha, b}; b) \ge g(x_{\max}) - g(x_{\min}) = (1 - x_{\max}) - (-x_{\min}) = 1 - \frac{1}{b}$.

*(2)* Let $F_1 = 1, F_2 = 1, F_3 = 2, F_4 = 3, F_5 = 5, \dots$ be the Fibonacci numbers. In the Fibonacci Sturmian subshift $X_{\phi^{-1}}$ (where `00` is forbidden), the three-distance theorem (equivalently the inflation $1 \mapsto 10, 0 \mapsto 1$) gives exact minimal cylinder measure
$$
\min_{u \in \mathcal{L}_L(\mathrm{Fib})} \mu([u]) = \phi^{-k} \qquad \text{for } F_k \le L < F_{k+1}.
$$
Verify $(\star)$ with **$L_0 = 3$ for all $b \ge 2$**:
- $L = 4$ ($F_4 = 3 \le 4 < 5 = F_5$, $k = 4$): $\phi^{-4} = \frac{7 - 3\sqrt{5}}{2} > \frac{1}{8} = 2^{-3} \ge b^{-3}$ (equivalently $27 > 12\sqrt{5} \iff 729 > 720$).
- $L = 5, 6, 7$ ($k = 5$): $\phi^{-5} = \frac{-11 + 5\sqrt{5}}{2} > \frac{1}{16} = 2^{-4} \ge b^{-(L-1)}$ (equivalently $40\sqrt{5} > 89 \iff 8000 > 7921$).
- For every $k \ge 6$ and $L \ge F_k$: by induction $F_k - 1 \ge k$ (base $k = 6$: $F_6 - 1 = 7 > 6$), and $\phi < 2 \le b$, so $b^{L-1} \ge 2^{F_k - 1} \ge 2^k > \phi^k$. Thus $L_0 = 3$ satisfies $(\star)$ for every $b \ge 2$.

Now apply Theorem 1.2 at $L_0 = 3$. The $4$ legal words of $\mathcal{L}_3(\mathrm{Fib})$ in lexicographic order with their exact frequencies in $\mathbb{Q}(\sqrt{5})$ are:
$$
\mathtt{010}\;(\phi^{-4}), \qquad \mathtt{011}\;(\phi^{-3}), \qquad \mathtt{101}\;(\phi^{-2}), \qquad \mathtt{110}\;(\phi^{-3}),
$$
summing to $\phi^{-4} + 2\phi^{-3} + \phi^{-2} = (\phi^{-4} + \phi^{-3}) + (\phi^{-3} + \phi^{-2}) = \phi^{-2} + \phi^{-1} = 1$. To prove $g(a_w) \ge g(x_{\min})$ and $g(b_w) \le g(x_{\max})$ for all $4$ words (where $x_{\min} = a_{\mathtt{010}}$ and $x_{\max} = b_{\mathtt{110}}$), six inequalities suffice:
1. $a_{\mathtt{011}} - x_{\min} < \frac{1}{b^3} \le \frac{1}{8} < \phi^{-4} = F(a_{\mathtt{011}})$: since $\mathtt{0111}$ is forbidden, $a_{\mathtt{011}}$ begins $\mathtt{011010\dots} < \frac{1}{b^2} + \frac{1}{b^3} + \frac{1}{b^5} + \frac{1}{b^6(b-1)}$ while $x_{\min} = 0\mathbf{c}_{\phi^{-1}}$ begins $\mathtt{010110\dots} > \frac{1}{b^2} + \frac{1}{b^4} + \frac{1}{b^5}$, so $a_{\mathtt{011}} - x_{\min} < \frac{1}{b^3} - \frac{1}{b^4} + \frac{1}{b^6(b-1)} < \frac{1}{b^3} \le \frac{1}{8} < \phi^{-4}$ for all $b \ge 2$.
2. $a_{\mathtt{101}} - x_{\min} < \phi^{-2} = F(a_{\mathtt{101}})$: since $1 \cdot x_{\min} = \mathtt{1010110\dots}$ is minimal in $[\mathtt{101}]$, $a_{\mathtt{101}} = \frac{1}{b} + \frac{1}{b} x_{\min}$ and $a_{\mathtt{101}} - x_{\min} = \frac{1}{b} - \frac{b-1}{b} x_{\min}$, which is $< \frac{1}{2}(1 - \frac{1}{4} - \frac{1}{16}) = \frac{11}{32} < \phi^{-2}$ at $b = 2$ and $< \frac{1}{3} < \phi^{-2}$ for all $b \ge 3$.
3. $a_{\mathtt{110}} - x_{\min} < x_{\max} - x_{\min} = \frac{1}{b} \le \frac{1}{2} < 1 - \phi^{-3} = F(a_{\mathtt{110}})$.
4. $x_{\max} - b_{\mathtt{010}} < x_{\max} - x_{\min} = \frac{1}{b} \le \frac{1}{2} < 1 - \phi^{-4} = 1 - F(b_{\mathtt{010}})$.
5. $x_{\max} - b_{\mathtt{011}} < x_{\max} - x_{\min} = \frac{1}{b} \le \frac{1}{2} < \phi^{-1} = 1 - F(b_{\mathtt{011}})$.
6. $x_{\max} - b_{\mathtt{101}} < \phi^{-3} = 1 - F(b_{\mathtt{101}})$: since $x_{\max} = \mathtt{11011010\dots}$ and $b_{\mathtt{101}}$ begins $\mathtt{101101\dots}$, we have $x_{\max} - b_{\mathtt{101}} < \frac{1}{b^2} - \frac{1}{b^3} + \frac{1}{b^4} + \frac{1}{b^5(b-1)}$, which is $< \frac{3}{16} < \phi^{-3}$ at $b = 2$ and $< \frac{1}{9} < \phi^{-3}$ for all $b \ge 3$.

All 6 strict inequalities are certified in exact $\mathbb{Q}(\sqrt{5})$ arithmetic in [`scripts/phase42_wildcard_gemini.py`](../../scripts/phase42_wildcard_gemini.py) (`verify_theorem_5_and_falsifications`, part 5a). Therefore $D_\infty(\Phi_b; b) = g(x_{\max}) - g(x_{\min}) = 1 - \frac{1}{b}$ for every $b \ge 2$. $\square$

---

## 6. Honest Reporting of Three Falsified Hypotheses (§W6)

Wildcard exploration succeeds only when tempting generalizations are subjected to immediate exact refutation tests. Three natural hypotheses arose during this investigation and were rigorously **falsified** (each falsification producing a sharper exact theorem):

### 6.1 Falsified Hypothesis 1: Sturmian Discrepancy Plateau Conjecture

- **Initial hypothesis:** Preliminary computations showed $D_\infty(x_{\alpha, 2}; 2) = \frac{1}{2}$ not only for $\alpha = \phi^{-1}$ (Theorem 5.1), but also for $\phi^{-2}$, $\sqrt{2} - 1$, $2 - \sqrt{2}$, and $\frac{\sqrt{5}-1}{4}$, suggesting that $D_\infty(x_{\alpha, 2}; 2) = \frac{1}{2}$ might hold across an entire interval of irrational slopes $\alpha \in (0, 1)$.
- **Refutation (`Paper proof` + `Finite certificate`):** **FALSE.** As an irrational slope $\alpha \to p/q$ (reduced fraction with $q \ge 2$), the Sturmian subshift measure $\nu_{\alpha, 2}$ converges weakly to the uniform atomic measure supported on the periodic $q$-cycle of the base-$2$ Christoffel word of slope $p/q$. Computing the exact discrepancy of these periodic cycles in `scripts/phase42_wildcard_gemini.py` (part 5b) gives strict spikes above $\frac{1}{2}$:
  - $\alpha \to \frac{1}{2}$: periodic word $(\mathtt{01})^\infty$, orbit $\{\frac{1}{3}, \frac{2}{3}\}$, exact discrepancy $D = \mathbf{\frac{2}{3}} > \frac{1}{2}$;
  - $\alpha \to \frac{1}{3}$: periodic word $(\mathtt{001})^\infty$, orbit $\{\frac{1}{7}, \frac{2}{7}, \frac{4}{7}\}$, exact discrepancy $D = \mathbf{\frac{4}{7}} > \frac{1}{2}$;
  - $\alpha \to \frac{2}{5}$: periodic word $(\mathtt{00101})^\infty$, orbit $\{\frac{5}{31}, \frac{9}{31}, \frac{10}{31}, \frac{18}{31}, \frac{20}{31}\}$, exact discrepancy $D = \mathbf{\frac{16}{31}} > \frac{1}{2}$.
  Because the limiting discrepancy is lower-semicontinuous under weak convergence (and in fact continuous along irrational limits approaching a purely periodic orbit at every non-atomic point), every rational $p/q$ with Christoffel discrepancy $> \frac{1}{2}$ has an open neighborhood of irrational slopes $\alpha$ with $D_\infty(x_{\alpha, 2}; 2) > \frac{1}{2}$! Thus the plateau set $\{\alpha \in (0, 1) \setminus \mathbb{Q} : D_\infty(x_{\alpha, 2}; 2) = \frac{1}{2}\}$ contains **no** interval around any of these dense rationals; characterizing its exact topology (likely a fat Cantor set controlled by continued-fraction partial quotients) is an attractive open problem.

### 6.2 Falsified Hypothesis 2: Non-Convergence of Regular Paperfolding $P_2 / 3$

- **Initial hypothesis:** Empirical binary digit frequencies of $P_2 / 3$ across prefixes $N = 2^{12}, \dots, 2^{18}$ oscillated visibly ($0.440, 0.455, 0.500, 0.525$), suggesting that the Fermat-order denominator $d = 3$ might destroy simple normality or even cause non-convergent frequencies for $P_2 / 3$ just as it did for $\tau_2 / 3$ ($f_1 = \frac{3}{8}$).
- **Refutation & Exact Resolution (`Paper proof` + `Finite certificate`):** **FALSE — $P_2 / 3$ IS binary simply normal with exact discrepancy $D_\infty(P_2 / 3; 2) = \frac{1}{3} D_\infty(P_2; 2)$, and the observed oscillation is a damped log-periodic wave of exact decay exponent $\log_2(\sqrt{3}) - 1 \approx -0.2075$!**
  *Complete proof:* Let $R_n := \sum_{j=1}^n p_j 2^{n-j} \bmod 3$ be the mod-$3$ carry remainder of $P_2 / 3$, and let $S_m := \sum_{j=1}^m p_j$ be the prefix sum of $\mathbf{p}$. Since $2^{2m - j} \equiv (-1)^j \pmod 3$, grouping even and odd indices in $R_{2m}$ gives
  $$
  R_{2m} \equiv \sum_{k=1}^m p_{2k} \cdot 1 - \sum_{k=1}^m p_{2k - 1} \pmod 3.
  $$
  Using $p_{2k} = p_k$ and the alternating odd-position law $p_{4r+1} = 0, p_{4r+3} = 1$ (so $\sum_{k=1}^m p_{2k-1} = \lfloor m / 2 \rfloor$), we obtain the exact identity (certified for $1 \le m \le 500$ in `verify_theorem_5_and_falsifications`, part 5c):
  $$
  R_{2m} \equiv S_m + 2\lfloor m/2 \rfloor \pmod 3. \tag{6.1}
  $$
  Crucially, $S_{2m} = S_m + \lfloor m/2 \rfloor$ and $S_{2m+1} = S_m + \lfloor (m+1)/2 \rfloor$! Letting $\omega := e^{2\pi i / 3}$ and $v_k(r) := \sum_{m < 2^k,\; m \equiv r \pmod 6} \omega^{S_m}$ ($r \in \mathbb{Z}/6\mathbb{Z}$), the binary splitting $m \mapsto 2m, 2m+1$ yields the exact linear recursion $\vec{v}_{k+1} = M \vec{v}_k$, where $M \in M_6(\mathbb{Z}[\omega])$ has entries $M_{2r \bmod 6,\, r} += \omega^{\lfloor r/2 \rfloor}$ and $M_{(2r+1) \bmod 6,\, r} += \omega^{\lfloor (r+1)/2 \rfloor}$.
  Computing the exact characteristic polynomial of $M$ over $\mathbb{Z}[\omega]$ via Faddeev–LeVerrier in `scripts/phase42_wildcard_gemini.py` (part 5c) yields the exact factorization:
  $$
  \det(x I - M) = \bigl(x - (1 - \omega)\bigr)\bigl(x - (1 + \omega)\bigr)\bigl(x^4 - (3 + \omega) x^2 + 3(1 + \omega)\bigr). \tag{6.2}
  $$
  The first two roots are $\lambda_1 = 1 - \omega = \sqrt{3}\, e^{-i\pi/6}$ ($|\lambda_1| = \sqrt{3}$) and $\lambda_2 = 1 + \omega = e^{i\pi/3}$ ($|\lambda_2| = 1$). For the quartic factor $y^2 - (3 + \omega) y + 3(1 + \omega) = 0$ ($y = x^2$), we have $|3 + \omega|^2 = 9 - 3 + 1 = 7$ and discriminant $\Delta = (3 + \omega)^2 - 12(1 + \omega) = -4 - 7\omega$ with $|\Delta|^2 = 16 - 28 + 49 = 37$. By two exact integer inequalities certified in part 5c:
  $$
  144 \cdot 7 = 1008 < 1024 = 32^2 \implies 12\sqrt{7} < 32 \implies (6 - \sqrt{7})^2 = 43 - 12\sqrt{7} > 11,
  $$
  and $11^2 = 121 > 37 > \sqrt{37} = |\Delta|$, hence $\sqrt{|\Delta|} < 6 - \sqrt{7}$, so every root $y$ satisfies $|y| \le \frac{|3+\omega| + \sqrt{|\Delta|}}{2} < 3$, i.e. $|x| < \sqrt{3} < 2$!
  Therefore the spectral radius of $M$ is strictly $\rho(M) = \sqrt{3} < 2$, with unique dominant eigenvalue $\lambda_1 = \sqrt{3}\, e^{-i\pi/6}$. By the same dyadic decomposition as in Theorem 3.1, $\sum_{m < Q,\, m \equiv r \pmod 6} \omega^{S_m} = O(Q^{\log_2 \sqrt{3}})$ for every residue class $r \in \mathbb{Z}/6\mathbb{Z}$, explaining the damped log-periodic oscillation $O(N^{\frac{1}{2}\log_2 3 - 1}) \approx O(N^{-0.2075})$ of period $12$ in $\log_2 N$. To pass to the full limit measure of $\{2^n (P_2 / 3)\}$, iterate $S_{2m} = S_m + \lfloor m/2 \rfloor$ in (6.1) to obtain $R_{2^K q} \equiv S_q + \lfloor q/2 \rfloor - q \pmod 3$ for every $K \ge 2$ and $q \ge 1$. For any fixed word length $L \ge 1$, any $K \ge 2$ with $2^K > L$, and any $1 \le j \le 2^K - L$, every index $j + i \in \{1, \dots, 2^K - 1\}$ has $v_2(j + i) \le K - 2$ except possibly $j + i = 2^{K-1}$ (where $p_{2^K q + 2^{K-1}} = q \bmod 2$), so the $L$-word $(p_{2^K q + j + i})_{0 \le i < L}$ depends solely on $j$ and $q \bmod 6$, while the carry remainder satisfies $R_{2^K q + j} \equiv 2^j S_q + C_{K, j}(q \bmod 6) \pmod 3$. Since $2^j \equiv \pm 1 \pmod 3$, the exponential sum $\sum_{q < Q,\, q \equiv r \pmod 6} \omega^{R_{2^K q + j}} = O(Q^{\log_2 \sqrt{3}})$ vanishes relative to $Q$, so $R_{2^K q + j} \bmod 3$ equidistributes uniformly on $\mathbb{Z}/3\mathbb{Z}$ independently of the $L$-word. Averaging over $1 \le j \le 2^K - L$ and letting $K \to \infty$ proves that $\{2^n (P_2 / 3)\}$ converges weakly to the $3$-fold uniform tiling $\nu_{\mathrm{PF}}^{(3)}$, yielding $D_\infty(P_2 / 3; 2) = \frac{1}{3} D_\infty(P_2; 2)$ and binary simple normality $f_0(P_2 / 3; 2) = F_{\mathrm{PF}}^{(3)}(1/2) = \frac{1 + F_{\mathrm{PF}}(1/2)}{3} = \frac{1 + 1/2}{3} = \frac{1}{2}$. $\square$

### 6.3 Falsified Hypothesis 3: Putative $2$-adic Index $-10/3$ for Rudin–Shapiro $x_+^{\mathrm{RS}}$

- **Initial hypothesis:** Matching the first $40$ binary digits of the Rudin–Shapiro maximizer $b_{\mathtt{010010}}$ against $2$-adic shifts of $\mathbf{a}$ suggested a putative $2$-adic index $n_+ = -10/3 \in \mathbb{Z}_2$ (analogous to Paperfolding's exact $\alpha = -1/3$).
- **Refutation:** Extending the exact binary expansion to $100$ bits immediately refuted $n_+ = -10/3$. Inspecting the symbolic preimages under $\sigma_{\mathrm{RS}}$ instead uncovered the exact finite-depth symbolic identity $\max(X_{\mathrm{RS}}^{\mathrm{sym}} \cap \phi^{-1}[\mathtt{010010}]) = S^2(\sigma_{\mathrm{RS}}^4(B \cdot M_D)) = \mathtt{ACABDBDCDBABDB} \cdot M_D$, yielding the exact closed form $D_\infty(\rho_2; 2) = (797 + \rho_2)/8192$ in Theorem 4.1.

---

## 7. Evidence Ledger, Provisional Literature Positioning, and Follow-Up Recommendations (§W5)

### 7.1 Complete Evidence & Verification Ledger

All finite certificates are verified by running `python -B scripts/phase42_wildcard_gemini.py` (0 float/complex literals, 0 `/` true division, 0 `**` power operator, 0 `math`/`float` imports or calls, 1,817 total exact assertions).

| Result | Main Statement | Evidence Label | Verifier Section & Checks |
|---|---|---|---|
| Theorem 1 (Lemma 1.1, Thm 1.2, Cor 1.3) | Finite-Depth Extremal-Endpoint Principle under $\mu([u]) \ge b^{-(L-1)}$ ($L > L_0$) | `Paper proof` | General analytic theorem |
| Theorem 2.3 & Cor 2.4 | Exact $D_\infty(x_{b,c_0,c_1}; b) = \max(1 - \Delta(1 - Y_b), \frac{\Delta}{b} Y_b)$, $D_\infty(\tau_b; b) = Y_b$, three-regime $D_\infty(Y_b; b) \in \{Y_2, \frac{2}{3}Y_3, 2Y_b - 1\}$ | `Paper proof` + `Finite certificate` (`External input` for transcendence) | `verify_theorem_2` (176 checks) |
| Theorem 3.1 (Part A) | Non-dyadic-order commutator $C = -2(-1)^t\mathbf{1}$, exact $d$-fold tiling, $D_\infty(Y_b/d; b) = D_\infty(Y_b; b)/d$, binary simple normality of $Y_2/d, \tau_2/d$ | `Paper proof` + `Finite certificate` | `verify_theorem_3` parts 3a–3b (904 checks) |
| Theorem 3.2 (Part B) & Cor 3.3 | Dyadic-order cancellation $b^{2^k-1} Y_b/d = m Y_{b^{2^k}}$, $D_\infty(Y_2/D_k(2); 2) \to 1$, $\lim D_\infty(Y_2/(2^{2^k}-1); 2) = \frac{1}{2}$, Fermat-order $f_1(\tau_2/d) \ne \frac{1}{2}$, full-span $[0, 1]$ spectrum at $\operatorname{Dim}_{FS} = 0$ | `Paper proof` + `Finite certificate` (`External input` for $\operatorname{Dim}_{FS}$) | `verify_theorem_3` parts 3c–3e (24 checks) |
| Theorem 4.1 | Rudin–Shapiro $\rho_b$: exact binary order $3$, $D_\infty(\rho_2; 2) = (797 + \rho_2)/8192$, $D_\infty(\rho_b; b) = \frac{b-2}{b-1} + \frac{2}{b}\rho_b$ ($b \ge 3$) | `Paper proof` + `Finite certificate` (`External input` for $\operatorname{Dim}_{FS}$) | `verify_theorem_4` parts 4a–4d (121 checks) |
| Theorem 4.2 | Regular paperfolding $P_b$: exact binary order $2$, $D_\infty(P_2; 2) = \frac{15}{16} + P_2 - P_2^{(-1/3)}$, $D_\infty(P_b; b) = 1 + \frac{1}{b}P_b - P_b^{(-1/3)}$ ($b \ge 3$), quartic Mahler equation | `Paper proof` + `Finite certificate` (`External input` for $\operatorname{Dim}_{FS}$) | `verify_theorem_4` parts 4e–4h (66 checks) |
| Theorem 5.1 | Universal Sturmian lower bound $1 - 1/b$; exact Fibonacci rational discrepancy $D_\infty(\Phi_b; b) = 1 - 1/b$ for all $b \ge 2$ | `Paper proof` + `Finite certificate` | `verify_theorem_5_and_falsifications` part 5a (18 checks) |
| §6.1–§6.2 Falsifications | Christoffel rational-limit spikes $\{\frac{2}{3}, \frac{4}{7}, \frac{16}{31}\}$; exact $P_2/3$ $\mathbb{Z}[\omega]$ characteristic polynomial and $\rho(M) = \sqrt{3} < 2$ | `Paper proof` + `Finite certificate` | `verify_theorem_5_and_falsifications` parts 5b–5c (508 checks) |

### 7.2 Provisional Literature Context

- Extremal words in the Thue–Morse shift ($S(\mathbf{t})$ and $\tau_2$) appear in Allouche–Cosnard (1983) in connection with kneading sequences of unimodal maps.
- Transcendence of $\tau_b$ and $Y_b$ is due to Mahler (1929) and Dekking (1977); transcendence of general aperiodic automatic and Sturmian real numbers is due to Adamczewski–Bugeaud (2007).
- Word-frequency theory for primitive substitutions and Sturmian words is classical (Queffélec 2010; Allouche–Shallit 2003; Lothaire 2002); finite-state dimension via aligned block entropy is Bourke–Hitchcock–Vinodchandran (2005).
- Within this repository, `GF-32` / `EA-25` established the Mahler reciprocal identity $Y_b = 1/X_b$, simple normality of $Y_2, Y_3$, and discrepancy brackets for $Y_b$; `GF-29` established the $2/b^L$ ceiling for $L$-normal numbers; and `GF-30` / Phase 41 Track Q developed rational-scaling digit laws on lacunary theta series.
- **Provisional novelty:** Subject to independent human peer review and comprehensive bibliographic verification, Theorems 1–5 (the general Finite-Depth Extremal-Endpoint Principle, the exact transcendental discrepancies of $\tau_b, Y_b, \rho_b, P_b$, the exact rational discrepancy $1 - 1/b$ of $\Phi_b$, the Fermat-order universal-commutator vs. product-cancellation dichotomy for $Y_b / d$, and the $\mathbb{Z}[\omega]$ spectral resolution of $P_2 / 3$) appear to be genuinely new contributions suitable for a standalone manuscript.

### 7.3 Recommended Wave II–III Follow-Up & Formalization Targets (§W5)

1. **Lean 4 formalization candidates (high yield, compact proofs):**
   - *Theorem 1.2 (Finite-Depth Extremal-Endpoint Principle):* the core 10-line monotonicity lemma $g(a_w) \le g(t) \le g(b_w)$ under $\mu([u]) \ge b^{-(L-1)}$ is completely elementary and ideal for Lean 4 / Mathlib.
   - *Theorem 3.1 Universal Commutator Identity:* the exact finite-ring identity $H H_1 H^{-1} H_1^{-1}(\vec{y}, t, \kappa) = (\vec{y} - 2(-1)^t \mathbf{1}, t, \kappa)$ and the polynomial recurrences (3.1)–(3.2) are pure finite algebra over `ZMod d`.
   - *Theorem 3.2 Exact Product Cancellation:* $b^{2^k-1} Y_b / d = m Y_{b^{2^k}}$ directly extends `Phase23Cores.prod_one_sub_pow_two_pow` (`GF-32`).
2. **Atlas cleanup flag (for Stage 2):** Clarify the omitted $b \ge 3$ qualifier on `2/b² ≤ D⁻` in `EA-25` ([`docs/atlas/expansions.toml`](../../docs/atlas/expansions.toml)) and optionally update `EA-25` / register the new `GF` result once cross-provider review completes.
3. **Open mathematical problems spawned by Track W:**
   - *Problem W1:* Characterize the exact Sturmian binary plateau set $\mathcal{P}_2 := \{\alpha \in (0, 1) \setminus \mathbb{Q} : D_\infty(x_{\alpha, 2}; 2) = \frac{1}{2}\}$. Does $\mathcal{P}_2$ have positive Lebesgue measure, or Hausdorff dimension $1$?
   - *Problem W2:* Determine the exact discrepancy $D_\infty(Y_b / d; b)$ for mixed denominators $d = d_{\mathrm{F}} d_{\mathrm{nf}}$ combining dyadic-order and non-dyadic-order primes (conjecture: $D_\infty(Y_b / (d_{\mathrm{F}} d_{\mathrm{nf}}); b) = D_\infty(Y_b / d_{\mathrm{F}}; b) / d_{\mathrm{nf}}$ by combining Theorem 3.1 on $Y_{b^{2^k}}$ with Theorem 3.2!).
   - *Problem W3:* Determine whether $\sup_{\gcd(d, 2) = 1} D_\infty(\tau_2 / d; 2) = 1$, and analyze the exact connection between $\tau_2 / D_k(2)$ and the finite prefixes of Mahler's binary partition constant $X_2 = 1 / Y_2$ (`EA-26`).
   - *Problem W4:* Classify the rational-scaling discrepancy dichotomy for $\rho_b / d$ and $P_b / d$ across all coprime denominators $d$ (generalizing the $\mathbb{Z}[\omega]$ transfer-matrix spectral method of §6.2).
