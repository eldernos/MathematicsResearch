# Phase 29 Track A: Distributional Constraint Synthesis & Systematic Barrier Atlas

**Scope, evidence labels, and benchmark status.** This note develops the symbolic common-model framework for combining heterogeneous arithmetic distributional constraints (Sections A1, A3–A6), establishes the machine-validated 49-record Systematic Barrier Atlas ([`docs/atlas/BARRIERS_SCHEMA.md`](../../docs/atlas/BARRIERS_SCHEMA.md), [`docs/atlas/barriers.toml`](../../docs/atlas/barriers.toml); Section A2), certifies three genuinely synergistic combined-constraint theorems together with exact rational Farkas dual certificates and explicit countermodels proving separate insufficiency (Section A5), provides a concrete Lean 4 kernel-verification blueprint for Track D (`NormalityChecker/ConstraintSynthesis.lean`), and proves sharp mathematical limits on what weak-limit constraint synthesis can and cannot establish (Section A6).

- **Verification script:** [`scripts/phase29_constraint_synthesis.py`](../../scripts/phase29_constraint_synthesis.py) (standard library only; AST-audited across 14,307 AST nodes with **zero** floating-point literals, calls, or stray `/` operators; passes 7,992 `[exact]` integer/`Fraction` assertions on Windows).
- **Evidence labels:** All theorems proved in this note carry the label **Paper proof** (with finite exact `Fraction` Farkas duals and schema checks labeled **Finite certificate**; cited repository kernel theorems carry **Kernel-verified** / **Lean-supported paper proof**; external literature results including Ralf Stephan's unrefereed preprint `arXiv:2610.21899` carry **External input**).
- **Benchmark discipline:** **No benchmark status in `BC-01`–`BC-50` or `BF-01`–`BF-27` changes here.** Finite digit counts are never used as evidence for asymptotic properties. **Cross-model review is not independent human peer review.**

---

## Summary of Main Results

| Section | Principal Deliverable | Key Mathematical Statement | Exact Verification (`phase29_constraint_synthesis.py`) |
| --- | --- | --- | --- |
| **A1** | Symbolic Common-Model Framework (Thms A1.1–A1.5) | Compact connected $C_b(x) \subseteq \mathcal{M}_\sigma(\Sigma_b)$; compactness/finite-intersection principle; exact symbolic-to-circle bridge $B_{D^+=1}^{(b)} = \operatorname{conv}\{\delta_{0^\infty}, \delta_{(b-1)^\infty}\} \cup \{\delta_{a^\infty}\}_{1 \le a \le b-2}$ (strictly smaller than $B_{\mathrm{trans}}^{(b)}$ for $b \ge 3$); explicit adjacent-pair bound $D_N(x; b) \le \max(1 - b^{-L}, \max_{w \sim w'}(f_w + f_{w'}))$. | §2 (342 `[exact]` checks; base-3 separation $\tau = 0, D = 1/2$; $L=3$ bounds on $1/3, 1/5, 1/7$). |
| **A2** | Systematic Barrier Atlas (`BA-01`–`BA-49`) | 49 permanent barrier records across 5 categories (`proof_mechanism_limitation` = 19, `information_limitation` = 10, `transfer_counterexample` = 6, `actual_restriction` = 9, `equivalence_reformulation` = 5), cross-linked to 49 registry IDs, 37 `EA-*` records, and Ralf Stephan `arXiv:2610.21899` (exact external Lean 4 scope). | §1 (2,199 `[exact]` schema, registry, `EA-*`, benchmark, and disk-path checks). |
| **A3** | Exact Rational LP/Farkas Engine & Markov Extension (Thms A3.1–A3.3) | Every shift-consistent $p \in \mathcal{P}_b(L)$ extends to a genuine order-$(L-1)$ stationary Markov measure $\mu_p \in \mathcal{M}_\sigma(\Sigma_b)$; every rational $p$ is realized by an irrational real via Hierholzer cycle decomposition; zero-trust `Fraction` Farkas dual & LDLᵀ SOS verifiers. | §2 (exact two-phase simplex, independent dual verifier, $L \to L+1 \to L+2$ Markov extension, single/multi-component Hierholzer, exact LDLᵀ Schur PSD). |
| **A4** | Common-Orbit & Coupled Rational-Scaling Model (Thms A4.1–A4.2) | Exact $q$-state carry transducer $b c_n + d_{n+1}(x) = q d_{n+1}(y) + c_{n+1}$ for $q\{b^n y\} \equiv \{b^n x\} \pmod 1$; on $G_{2,3}$, every occurrence of `001` or `110` in $y = x/3$ forces a same-index binary transition in $x$; exact separation of $\Delta_{\Gamma_3}$ rational-grid switching. | §3 (196 `[exact]` checks across $G_{2,3}, G_{2,5}, G_{2,7}, G_{3,2}$ and the 24-path $G_{2,3}$ polytope). |
| **A5** | Solved Controls, Three Combined-Constraint Theorems & Lean 4 Blueprint (Thms A5.1–A5.4) | (A5.1) $f_1 \le \alpha$ + $f_{0^L} \le 1 - \beta$ ($\alpha < \beta$) $\implies \liminf \tau_N \ge \frac{2(\beta - \alpha)}{L-1} > 0$, $D^+ < 1$. (A5.2) On $3y \equiv x \pmod 1$, $\tau(y) \ge \tau_0$ + $f_{010}(y) + f_{101}(y) \le \gamma$ ($\gamma < \tau_0$) $\implies \liminf \tau_N(x) \ge \tau_0 - \gamma > 0$, $D^+(x; 2) < 1$. (A5.3) NAF $\mu([3/16, 13/16)) \le 2\rho$ + $f_1 \ge \alpha$ ($\alpha > 3\rho$) $\implies \liminf f_{1111} \ge \alpha - 3\rho > 0$ (16-case integer potential for Lean 4). (A5.4) Zero-gain redundant-constraint control. | §§4–5 (5,228 `[exact]` checks across 7 control families, separate countermodels, sharp minimizers, exact Farkas duals, and finite-sample trajectories). |
| **A6** | Honest Limits of Constraint Synthesis (Thms A6.1–A6.5) | Rigorous proofs of sublinear complexity vanishing ($o(N) \to 0$), non-closedness of disjunctivity & $D^- = 0 < D^+$, non-uniformly-integrable mark escape, and incompleteness of every r.e. certificate schema (`AC-11`, `GF-49`). | §6 (17 `[exact]` quantitative checks + 12-row certifiability taxonomy). |

---

## 1. A1: Symbolic Common-Model Framework

### 1.1 Shift space, canonical encoding, and endpoint hygiene

Fix an integer radix $b \ge 2$ and let $\Sigma_b = \{0, 1, \ldots, b - 1\}^{\mathbb{N}_0}$ carry the product topology of the discrete alphabet $\{0, 1, \ldots, b - 1\}$, with the continuous left shift $\sigma : \Sigma_b \to \Sigma_b$, $(\sigma\omega)_n = \omega_{n+1}$. Then $\Sigma_b$ is a compact, metrizable, totally disconnected Cantor space. For each finite word $w = w_0 \cdots w_{L-1} \in \Sigma_b^L$, the **cylinder set**
$$[w] := \{\omega \in \Sigma_b : \omega_0 = w_0, \ldots, \omega_{L-1} = w_{L-1}\}$$
is **clopen** (both closed and open), so its indicator function $\mathbf{1}_{[w]}$ lies in $C(\Sigma_b)$, the Banach space of real-valued continuous functions on $\Sigma_b$. Moreover, the finite linear span of $\{\mathbf{1}_{[w]} : L \ge 1,\ w \in \Sigma_b^L\}$ is dense in $C(\Sigma_b)$ by Stone–Weierstrass.

For any real number $x \in \mathbb{R}$, let $\omega(x) = (d_1, d_2, \ldots) \in \Sigma_b$ be its canonical base-$b$ expansion defined by $d_{n+1} := \lfloor b \{b^n x\} \rfloor \in \{0, \ldots, b - 1\}$ for $n \ge 0$ (so $\omega(x)$ never ends in $(b - 1)^\infty$). Define the evaluation map $\pi_b : \Sigma_b \to \mathbb{T} := \mathbb{R}/\mathbb{Z}$ by
$$\pi_b(\omega) := \sum_{j=0}^{\infty} \omega_j b^{-(j+1)} \pmod 1.$$
Let $T_b : \mathbb{T} \to \mathbb{T}$ be $T_b(t) = b t \bmod 1$.

**Lemma A1.0 (Exact semiconjugacy and why $\Sigma_b$ eliminates endpoint ambiguities).**
1. $\pi_b : \Sigma_b \to \mathbb{T}$ is continuous, surjective, and satisfies the exact semiconjugacy $\pi_b \circ \sigma = T_b \circ \pi_b$ **everywhere** on $\Sigma_b$ (including at $(b - 1)^\infty$ and all pre-images of $b$-adic rationals, because $b \cdot 0 \equiv b \cdot 1 \equiv 0 \pmod 1$ on $\mathbb{T}$).
2. $\pi_b$ is 1-to-1 off the countable set of $b$-adic rationals, where it is 2-to-1: $\pi_b(0^\infty) = \pi_b((b - 1)^\infty) = 0 \in \mathbb{T}$, and for $a < b - 1$, $\pi_b(w \, a \, (b - 1)^\infty) = \pi_b(w \, (a + 1) \, 0^\infty)$.
3. For every $x \in \mathbb{R}$ and $n \ge 0$, $\pi_b(\sigma^n \omega(x)) = \{b^n x\} \bmod 1$, and $d_{n+1} \cdots d_{n+L} = w \iff \sigma^n \omega(x) \in [w] \iff \{b^n x\} \in I_w := [m(w) b^{-L}, (m(w) + 1) b^{-L})$.

*Why $(\Sigma_b, \sigma)$ is essential.* On $\mathbb{T}$, the $b$-adic interval $I_w$ is not clopen, so weak-* convergence $\nu_{N_k} \xrightarrow{w^*} \nu$ on $\mathbb{T}$ does **not** guarantee $\nu_{N_k}(I_w) \to \nu(I_w)$ whenever $\nu$ puts positive mass on a $b$-adic rational endpoint. For Euler's product $E_2 = \prod_{k \ge 1}(1 - 2^{-k})$ (`EA-18`, `GF-03`), the empirical measures on $\Sigma_2$ converge to $\mu = \frac{1}{2}\delta_{0^\infty} + \frac{1}{2}\delta_{1^\infty}$ — accurately recording $\mu([0]) = \mu([1]) = \frac{1}{2}$ — whereas the circle pushforward $(\pi_2)_* \mu = \delta_0$ collapses both $0^\infty$ and $1^\infty$ onto $0 \in [0, 1/2)$, assigning mass $1$ to $[0, 1/2)$ and $0$ to $[1/2, 1)$. Working in $\mathcal{M}(\Sigma_b)$ makes every word-frequency functional $\mu \mapsto \mu([w])$ weak-*-continuous with zero endpoint pathology, while $(\pi_b)_* : \mathcal{M}(\Sigma_b) \to \mathcal{M}(\mathbb{T})$ remains continuous and recovers circle discrepancy exactly.

### 1.2 Empirical measures, limit sets, and the compactness / finite-intersection principle

Let $\mathcal{M}(\Sigma_b)$ denote the space of Borel probability measures on $\Sigma_b$ with the weak-* topology, and let $\mathcal{M}_\sigma(\Sigma_b) := \{\mu \in \mathcal{M}(\Sigma_b) : \sigma_* \mu = \mu\}$ be the closed convex subset of shift-invariant probability measures. For $x \in \mathbb{R}$ and $N \ge 1$, define the $N$-th empirical measure
$$\mu_N(x) := \frac{1}{N} \sum_{n=0}^{N-1} \delta_{\sigma^n \omega(x)} \in \mathcal{M}(\Sigma_b),$$
so that $\mu_N(x)([w]) = f_w(N; x) := \frac{1}{N}\#\{0 \le n < N : d_{n+1} \cdots d_{n+L} = w\}$. Let $C_b(x) \subseteq \mathcal{M}(\Sigma_b)$ be the set of all weak-* subsequential limits of $(\mu_N(x))_{N \ge 1}$.

**Theorem A1.1 (Compactness, shift-invariance, and connectedness of $C_b(x)$).**
1. $\mathcal{M}(\Sigma_b)$ and $\mathcal{M}_\sigma(\Sigma_b)$ are compact metrizable spaces (for example under the cylinder metric $d_{\mathrm{cyl}}(\mu, \mu') := \sum_{L \ge 1} 2^{-L} \max_{w \in \Sigma_b^L} |\mu([w]) - \mu'([w])|$).
2. For every $x \in \mathbb{R}$, $C_b(x)$ is a nonempty, compact, **connected** subset of $\mathcal{M}_\sigma(\Sigma_b)$.
3. For every $f \in C(\Sigma_b)$,
   $$\liminf_{N \to \infty} \int f \, d\mu_N(x) = \min_{\mu \in C_b(x)} \int f \, d\mu, \qquad \limsup_{N \to \infty} \int f \, d\mu_N(x) = \max_{\mu \in C_b(x)} \int f \, d\mu.$$

*Proof.* (1) Compactness and metrizability follow from Banach–Alaoglu and separability of $C(\Sigma_b)$; $\mathcal{M}_\sigma(\Sigma_b)$ is closed because $\sigma$ is continuous. (2) For any $f \in C(\Sigma_b)$,
$$\left|\int (f \circ \sigma - f)\, d\mu_N(x)\right| = \frac{|f(\sigma^N \omega(x)) - f(\omega(x))|}{N} \le \frac{2\|f\|_\infty}{N} \to 0,$$
so every cluster point $\mu \in C_b(x)$ satisfies $\int f \circ \sigma\, d\mu = \int f\, d\mu$, i.e. $\mu \in \mathcal{M}_\sigma(\Sigma_b)$. Moreover, for every $N \ge 1$ and every $L \ge 1$,
$$|\mu_{N+1}(x)([w]) - \mu_N(x)([w])| \le \frac{2}{N + 1} \implies d_{\mathrm{cyl}}(\mu_{N+1}(x), \mu_N(x)) \le \frac{2}{N + 1} \to 0.$$
A standard metric-space lemma shows that the cluster set of any sequence $(z_N)$ in a compact metric space with $d(z_{N+1}, z_N) \to 0$ is nonempty, compact, and connected (if $C_b(x) = U \sqcup V$ with $U, V$ disjoint nonempty compact sets at distance $\eta > 0$, then once $d(z_{N+1}, z_N) < \eta/3$ and $z_N$ stays within $\eta/3$ of $U \cup V$, the sequence can never cross between the $\eta/3$-neighborhoods of $U$ and $V$). (3) Immediate from compactness of $\mathcal{M}(\Sigma_b)$ and weak-* continuity of $\mu \mapsto \int f\, d\mu$. $\square$

**Theorem A1.2 (Compactness & Finite-Intersection Principle for Constraint Synthesis).**
Let $\{K_i\}_{i \in I}$ be a family of weak-*-closed subsets of $\mathcal{M}_\sigma(\Sigma_b)$ such that $C_b(x) \subseteq \bigcap_{i \in I} K_i$, and let $B \subseteq \mathcal{M}_\sigma(\Sigma_b)$ be a weak-*-closed bad set.
1. *(Finite reduction)* $B \cap \bigcap_{i \in I} K_i = \emptyset$ if and only if there exists a **finite** subcollection $F \subseteq I$ such that $B \cap \bigcap_{i \in F} K_i = \emptyset$.
2. *(Quantitative gap)* Let $g \in C(\Sigma_b)$ satisfy $g \ge 0$ and put $B_g := \{\mu \in \mathcal{M}_\sigma(\Sigma_b) : \int g\, d\mu = 0\}$. Then
   $$B_g \cap \bigcap_{i \in I} K_i = \emptyset \iff \exists \text{ finite } F \subseteq I,\ \exists \delta > 0 \text{ such that } \min_{\mu \in \bigcap_{i \in F} K_i} \int g\, d\mu \ge \delta > 0,$$
   and either condition implies $\liminf_{N \to \infty} \frac{1}{N} \sum_{n=0}^{N-1} g(\sigma^n \omega(x)) \ge \delta > 0$.
3. *(Word-frequency specialization)* Setting $g = \mathbf{1}_{[w]}$ and $B_w := \{\mu \in \mathcal{M}_\sigma(\Sigma_b) : \mu([w]) = 0\}$,
   $$B_w \cap \bigcap_{i \in I} K_i = \emptyset \implies \exists \text{ finite } F \subseteq I,\ \exists \delta > 0 \text{ such that } \liminf_{N \to \infty} f_w(N; x) \ge \delta > 0.$$

*Proof.* (1) Since $B$ and every $K_i$ are closed in the compact Hausdorff space $\mathcal{M}_\sigma(\Sigma_b)$, the finite-intersection property gives $B \cap \bigcap_{i \in I} K_i = \emptyset \iff \exists$ finite $F \subseteq I$ with $B \cap \bigcap_{i \in F} K_i = \emptyset$. (2) Given such a finite $F$, the compact set $K_F := \bigcap_{i \in F} K_i$ is disjoint from $B_g$ (and if $K_F = \emptyset$ the statement holds vacuously, contradicting $C_b(x) \neq \emptyset$). Hence the continuous nonnegative functional $\mu \mapsto \int g\, d\mu$ attains a strictly positive minimum $\delta := \min_{\mu \in K_F} \int g\, d\mu > 0$ on $K_F$. Since $C_b(x) \subseteq K_F$, Theorem A1.1(3) yields $\liminf_{N \to \infty} \int g\, d\mu_N(x) = \min_{\mu \in C_b(x)} \int g\, d\mu \ge \delta > 0$. The converse is immediate. (3) Immediate from (2). $\square$

### 1.3 Exact symbolic formulations of the seven core distributional properties

Let $\lambda_b \in \mathcal{M}_\sigma(\Sigma_b)$ denote the symmetric Bernoulli measure ($\lambda_b([w]) = b^{-|w|}$ for every finite word $w$), and let $\nu_N(x) := (\pi_b)_* \mu_N(x) = \frac{1}{N}\sum_{n=0}^{N-1} \delta_{\{b^n x\}} \in \mathcal{M}(\mathbb{T})$. Recall the extreme interval discrepancy $D_N(x; b) := \sup_{0 \le u < v \le 1} |\nu_N(x)([u, v)) - (v - u)|$, $D^+(x; b) = \limsup_N D_N(x; b)$, $D^-(x; b) = \liminf_N D_N(x; b)$, and $K_b = \{x : D_N(x; b) \to 1\}$.

**Theorem A1.3 (Exact symbolic-to-circle discrepancy bridge for every base $b \ge 2$).**
Let $\mathcal{F}_b := \{0, \frac{1}{b-1}, \frac{2}{b-1}, \ldots, \frac{b-2}{b-1}\} \subset \mathbb{T}$ be the set of $b - 1$ fixed points of $T_b$, and define the weak-*-compact bad set
$$B_{D^+=1}^{(b)} := \operatorname{conv}\{\delta_{0^\infty}, \delta_{(b-1)^\infty}\} \cup \{\delta_{1^\infty}, \delta_{2^\infty}, \ldots, \delta_{(b-2)^\infty}\} \subseteq \mathcal{M}_\sigma(\Sigma_b).$$
1. *(Exact equivalence)* For every $x \in \mathbb{R}$,
   $$D^+(x; b) < 1 \iff C_b(x) \cap B_{D^+=1}^{(b)} = \emptyset.$$
2. *(Base-2 vs. $b \ge 3$ separation)* For $b = 2$, $B_{D^+=1}^{(2)} = \operatorname{conv}\{\delta_{0^\infty}, \delta_{1^\infty}\} = B_{\mathrm{trans}}^{(2)}$, recovering the exact equivalence $D^+(x; 2) < 1 \iff \liminf \tau_N(x; 2) > 0$ (`CC-04` / `BinaryDiscrepancy.discrepancy_lt_one_iff_transitions`). For every $b \ge 3$, $B_{D^+=1}^{(b)} \subsetneq B_{\mathrm{trans}}^{(b)} = \operatorname{conv}\{\delta_{0^\infty}, \ldots, \delta_{(b-1)^\infty}\}$ strictly: the measure $\mu = \frac{1}{2}\delta_{0^\infty} + \frac{1}{2}\delta_{1^\infty} \in B_{\mathrm{trans}}^{(3)}$ has zero transitions ($\tau = 0$) yet circle pushforward $\frac{1}{2}\delta_0 + \frac{1}{2}\delta_{1/2}$ with exact discrepancy $D = 1/2 < 1$.
3. *(Explicit quantitative adjacent-pair cylinder bound)* For every $x \in \mathbb{R}$, every $L \ge 1$, and every $N \ge 1$, write $w_0, w_1, \ldots, w_{b^L - 1}$ for the words of $\Sigma_b^L$ in lexicographic order (identifying $w_{b^L} = w_0$ cyclically on $\mathbb{T}$). Then
   $$\max_{w \in \Sigma_b^L} |f_w(N; x) - b^{-L}| \le D_N(x; b) \le \min\!\left(\frac{2}{b^L} + \sum_{w \in \Sigma_b^L} |f_w(N; x) - b^{-L}|,\ \max\!\left(1 - b^{-L},\ \max_{0 \le k < b^L} \big(f_{w_k}(N; x) + f_{w_{k+1}}(N; x)\big)\right)\right).$$

*Proof.*
(1) ($\Leftarrow$) Suppose $D^+(x; b) = 1$. Pick $N_k \to \infty$ with $D_{N_k}(x; b) \to 1$ and $\mu_{N_k}(x) \xrightarrow{w^*} \mu \in C_b(x) \subseteq \mathcal{M}_\sigma(\Sigma_b)$. By Lemma A1.0(1), $\nu_{N_k}(x) \xrightarrow{w^*} \nu := (\pi_b)_* \mu \in \mathcal{M}_{T_b}(\mathbb{T})$. Choose $[u_k, v_k) \subseteq [0, 1)$ with $|\nu_{N_k}([u_k, v_k)) - (v_k - u_k)| \to 1$; passing to a subsequence with $u_k \to u, v_k \to v$:
- If $\nu_{N_k}([u_k, v_k)) \to 1$ and $v_k - u_k \to 0$, then $u = v$; for every $\varepsilon > 0$, eventually $[u_k, v_k) \subseteq \overline{B_{\mathbb{T}}(u \bmod 1, \varepsilon)}$, so by Portmanteau $\nu(\overline{B_{\mathbb{T}}(u \bmod 1, \varepsilon)}) \ge 1$, hence $\nu = \delta_{u \bmod 1}$.
- If $\nu_{N_k}([u_k, v_k)) \to 0$ and $v_k - u_k \to 1$, then $u = 0, v = 1$; for every $\varepsilon > 0$, eventually $[\varepsilon, 1 - \varepsilon] \subseteq [u_k, v_k)$, so $\nu((\varepsilon, 1 - \varepsilon)) = 0$, hence $\nu = \delta_0$ on $\mathbb{T}$.

In both cases $\nu = \delta_t$ for some $t \in \mathbb{T}$. Since $\nu$ is $T_b$-invariant, $T_b(t) = t$, so $t \in \mathcal{F}_b$. By Lemma A1.0(2), $\pi_b^{-1}(\{0\}) = \{0^\infty, (b - 1)^\infty\}$ and $\pi_b^{-1}(\{a/(b - 1)\}) = \{a^\infty\}$ for $1 \le a \le b - 2$. Thus $\mu \in B_{D^+=1}^{(b)}$.

($\Rightarrow$) Conversely, if $\mu \in C_b(x) \cap B_{D^+=1}^{(b)}$ with $\mu_{N_k}(x) \xrightarrow{w^*} \mu$, then $(\pi_b)_* \mu = \delta_t$ for some $t \in \mathcal{F}_b$. If $t = a/(b - 1) \in (0, 1)$, then for small $\varepsilon > 0$, Portmanteau on the open arc $(t - \varepsilon, t + \varepsilon)$ gives $\liminf \nu_{N_k}([t - \varepsilon, t + \varepsilon)) = 1$, hence $\liminf D_{N_k} \ge 1 - 2\varepsilon$. If $t = 0$, Portmanteau on the closed interval $[\varepsilon, 1 - \varepsilon]$ gives $\limsup \nu_{N_k}([\varepsilon, 1 - \varepsilon]) = 0$, hence $\limsup \nu_{N_k}([\varepsilon, 1 - \varepsilon)) = 0$ and $\liminf D_{N_k} \ge 1 - 2\varepsilon$. Letting $\varepsilon \to 0$ gives $D^+(x; b) = 1$.

(2) Immediate from $\mathcal{F}_2 = \{0\}$ and direct evaluation of $\frac{1}{2}\delta_0 + \frac{1}{2}\delta_{1/2}$ on $[0, 1)$ (certified in `scripts/phase29_constraint_synthesis.py` §2).

(3) The lower bound and the $2 b^{-L} + \sum_w |f_w - b^{-L}|$ upper bound are standard (and kernel-verified in `HigherOrderTower.radixDiscrepancy_le_grid_add`). For the adjacent-pair bound, fix any $0 \le u < v \le 1$, put $\ell = v - u$, $m = \nu_N([u, v))$, and $\varepsilon = b^{-L} \le 1/2$:
- If $\ell \le \varepsilon$, then $[u, v)$ is contained in a circle arc of length $\varepsilon$, which meets at most two cyclically adjacent $b$-adic intervals $I_{w_k} \cup I_{w_{k+1}}$, so $m - \ell \le m \le M_{\mathrm{adj}} := \max_k (f_{w_k} + f_{w_{k+1}})$, while $\ell - m \le \varepsilon \le 1 - \varepsilon$.
- If $\ell \ge 1 - \varepsilon$, then $[v, 1) \cup [0, u)$ is a circle arc of length $1 - \ell \le \varepsilon$, hence contained in some $I_{w_k} \cup I_{w_{k+1}}$, so $\ell - m \le 1 - m = \nu_N([0, u) \cup [v, 1)) \le M_{\mathrm{adj}}$, while $m - \ell \le \varepsilon \le 1 - \varepsilon$.
- If $\varepsilon < \ell < 1 - \varepsilon$, then both $m - \ell \le 1 - \ell < 1 - \varepsilon$ and $\ell - m \le \ell < 1 - \varepsilon$.

Taking the supremum over $0 \le u < v \le 1$ yields $D_N(x; b) \le \max(1 - b^{-L}, M_{\mathrm{adj}})$. $\square$

**Theorem A1.4 (Exact symbolic formulations of all seven distributional properties).**
Let $\tau(\mu) := \sum_{a \neq c} \mu([ac])$ be the transition functional on $\mathcal{M}_\sigma(\Sigma_b)$.
1. **Positive lower transition density ($\liminf_N \tau_N(x; b) > 0$):**
   $$B_{\mathrm{trans}}^{(b)} := \{\mu \in \mathcal{M}_\sigma(\Sigma_b) : \tau(\mu) = 0\} = \operatorname{conv}\{\delta_{0^\infty}, \delta_{1^\infty}, \ldots, \delta_{(b-1)^\infty}\}, \qquad \liminf_{N \to \infty} \tau_N(x; b) > 0 \iff C_b(x) \cap B_{\mathrm{trans}}^{(b)} = \emptyset.$$
   *(Proof of the equality: $\mu(\bigcup_{a \neq c}[ac]) = 0$ and $\sigma$-invariance imply $\mu(\bigcup_{n \ge 0}\sigma^{-n}(\bigcup_{a \neq c}[ac])) = 0$, so $\operatorname{supp}(\mu) \subseteq \{0^\infty, \ldots, (b-1)^\infty\}$.)*
2. **Strict upper discrepancy ($D^+(x; b) < 1$):** $D^+(x; b) < 1 \iff C_b(x) \cap B_{D^+=1}^{(b)} = \emptyset$ (Theorem A1.3(1)), which splits into $b - 1$ convex exclusions: $\operatorname{conv}\{\delta_{0^\infty}, \delta_{(b-1)^\infty}\} \cap C_b(x) = \emptyset$ and $\delta_{a^\infty} \notin C_b(x)$ for $1 \le a \le b - 2$. For $b = 2$, $D^+(x; 2) \le \max(7/8, 1 - \liminf \tau_N(x; 2))$ (`BinaryDiscrepancy.asymptoticDiscrepancy_le_transitions`).
3. **Positive lower individual digit frequencies:** For a single digit $d \in \Sigma_b$, $B_d := \{\mu \in \mathcal{M}_\sigma(\Sigma_b) : \mu([d]) = 0\}$ is compact convex, and $\liminf_N f_d(N; x) > 0 \iff C_b(x) \cap B_d = \emptyset$. For all digits simultaneously, $B_{\mathrm{miss}} := \bigcup_{d=0}^{b-1} B_d$ is weak-*-closed, and $(\forall d,\ \liminf_N f_d(N; x) > 0) \iff C_b(x) \cap B_{\mathrm{miss}} = \emptyset$.
4. **Finite-order normality ($L$-normality):** Put $G_L := \{\mu \in \mathcal{M}_\sigma(\Sigma_b) : \forall w \in \Sigma_b^L,\ \mu([w]) = b^{-L}\}$ (compact convex) and, for each $\varepsilon > 0$,
   $$B_{L,\varepsilon} := \left\{\mu \in \mathcal{M}_\sigma(\Sigma_b) : \max_{w \in \Sigma_b^L} |\mu([w]) - b^{-L}| \ge \varepsilon\right\} = \bigcup_{w \in \Sigma_b^L} \big(\{\mu : \mu([w]) \ge b^{-L} + \varepsilon\} \cup \{\mu : \mu([w]) \le b^{-L} - \varepsilon\}\big),$$
   which is weak-*-closed (a finite union of $2 b^L$ closed convex half-spaces). Then:
   - *(Positive $L$-normality)* $x$ is $L$-normal $\iff C_b(x) \subseteq G_L \iff \forall \varepsilon > 0,\ C_b(x) \cap B_{L,\varepsilon} = \emptyset$. (Because $\mathcal{M}_\sigma(\Sigma_b) \setminus G_L$ is open, $L$-normality is a countable intersection over $\varepsilon = 1/m$, not a single closed exclusion.)
   - *(Proving non-$L$-normality)* $G_L$ itself IS closed, so $G_L \cap \bigcap_{i \in F} K_i = \emptyset$ is a **single** finite closed-set exclusion and forces $D^-(x; b) \ge \min_{\mu \in K_F} \max_{w \in \Sigma_b^L} |\mu([w]) - b^{-L}| > 0$.
5. **Simple normality:** The $L = 1$ specialization of (4): $G_1 = \{\mu : \forall d,\ \mu([d]) = 1/b\}$, $B_{1,\varepsilon} = \{\mu : \max_d |\mu([d]) - 1/b| \ge \varepsilon\}$.
6. **Full normality (handling deviations of every $\varepsilon > 0$):** Since $\{\lambda_b\} = \bigcap_{L \ge 1} G_L$ and $\mathcal{M}_\sigma(\Sigma_b) \setminus \{\lambda_b\}$ is not closed,
   $$x \text{ is normal in base } b \iff C_b(x) = \{\lambda_b\} \iff \forall L \ge 1,\ \forall \varepsilon > 0,\ C_b(x) \cap B_{L,\varepsilon} = \emptyset \iff \forall \varepsilon > 0,\ C_b(x) \cap \{\mu : d_{\mathrm{cyl}}(\mu, \lambda_b) \ge \varepsilon\} = \emptyset.$$
   For each fixed $(L, \varepsilon)$ separately, compactness extracts a finite subcollection $F_{L,\varepsilon} \subseteq I$, while full normality requires $\bigcap_{i \in I} K_i = \{\lambda_b\}$ as $L \to \infty, \varepsilon \to 0$.
7. **Maximal concentration ($K_b$, i.e. $D_N(x; b) \to 1$):** $x \in K_b \iff D^-(x; b) = 1 \iff C_b(x) \subseteq B_{D^+=1}^{(b)}$. Because $C_b(x)$ is **connected** (Theorem A1.1(2)) and $B_{D^+=1}^{(b)}$ has $b - 1$ disjoint connected components,
   $$x \in K_b \iff C_b(x) \subseteq \operatorname{conv}\{\delta_{0^\infty}, \delta_{(b-1)^\infty}\} \quad \text{or} \quad \exists a \in \{1, \ldots, b - 2\},\ C_b(x) = \{\delta_{a^\infty}\},$$
   equivalently $(\pi_b)_* \mu_N(x) \xrightarrow{w^*} \delta_t$ for a single fixed point $t \in \mathcal{F}_b$ (matching the kernel decomposition $K_b = F_b + M_b$ of `GF-19` and `HigherOrderTower.lean`).

**Proposition A1.5 (Nonnormality vs. $D^- > 0$ collapse for closed constraints).**
If $K \subseteq \mathcal{M}_\sigma(\Sigma_b)$ is weak-*-closed, $C_b(x) \subseteq K$, and $\lambda_b \notin K$, then $D^-(x; b) > 0$.

*Proof.* If $D^-(x; b) = 0$, pick $N_k \to \infty$ with $D_{N_k}(x; b) \to 0$. By Theorem A1.3(3), $|f_w(N_k; x) - b^{-|w|}| \le D_{N_k}(x; b) \to 0$ for every finite word $w$, so $\mu_{N_k}(x) \xrightarrow{w^*} \lambda_b \in C_b(x) \subseteq K$, contradiction. $\square$

---

## 2. A2: Systematic Barrier Atlas

Every substantial limitation, obstruction, counterexample, sharp method ceiling, and algebraic collapse established across Phases 1–28 of the repository — together with Ralf Stephan's external unrefereed preprint `arXiv:2610.21899` refuting Richard Isaac's Condition (TU) — is catalogued in [`docs/atlas/barriers.toml`](../../docs/atlas/barriers.toml) under the machine-enforced specification [`docs/atlas/BARRIERS_SCHEMA.md`](../../docs/atlas/BARRIERS_SCHEMA.md).

### 2.1 Five-category taxonomy and distribution across `BA-01`–`BA-49`

| Category | Count | Meaning | Representative Records |
| --- | --- | --- | --- |
| `proof_mechanism_limitation` | 19 | A specific proof method, relaxation, sieve, determinant, transducer, or analytic mechanism provably stops short of the target property. | `BA-01` (`AC-10`), `BA-06` (`CC-49`), `BA-07` (`CC-50`), `BA-13` (`GF-17`), `BA-15` (`GF-24`/`GF-33`), `BA-16` (`GF-27`), `BA-18` (`GF-36` Senge–Straus), `BA-19` (`GF-38`), `BA-23` (`GF-42`), `BA-27` (`GF-49` separation cost), `BA-30` (`GF-51` odd $m \ge 5$), `BA-31` (`GF-53` modular positivity/SOS), `BA-32` (`GF-54`/`GF-63` rectangle & slanted caps), `BA-34` (`GF-55` run method), `BA-35` (`GF-55`/`GF-74` $C_1(3)^3$), `BA-40` (`GF-65` base-128), `BA-41` (`GF-71`/`ST-11`), `BA-46` (`GF-74` $T_b$ defect conservation), `BA-47` (`GF-74` 3-param $q$-Padé). |
| `information_limitation` | 10 | An entire class of arithmetic observables is provably compatible with opposite distributional outcomes ($D = 0$ vs. $D = 1$, or non-unique limits). | `BA-02` (`AC-11` undecidability), `BA-17` (`GF-28` badly approx $K_2$), `BA-20` (`GF-40` joint-BBP), `BA-21` (`GF-40` squaring carries), `BA-22` (`GF-41` locality), `BA-24` (`GF-44` order-3 NAF), `BA-25` (`GF-47` collisions/perturbations), `BA-26` (`GF-47`/`GF-55` $O(\log N)$ resets), `BA-28` (`GF-49`/`GF-64` $a_*$, non-effectivity, Toeplitz traps), `BA-44` (`GF-74` Jacobsthal doubling-map). |
| `transfer_counterexample` | 6 | A structural closure, monotonicity, invariance, or transfer principle fails via an explicit counterexample. | `BA-08` (`CR-03` normal+normal=nonnormal), `BA-09` (`DS-10` division changes $D_\infty$), `BA-12` (`GF-06`/`GF-08` $K_b$ product/inversion & congruence wash-out), `BA-14` (`GF-18` $K_b \subsetneq K_{b^k}$ & complementary cover), `BA-37` (`GF-59` all-prime gauge & OP-12/Sturmian/$Y_b$ non-monotonicity), `BA-48` (Stephan `arXiv:2610.21899`, Condition (TU) false). |
| `actual_restriction` | 9 | A proved restriction on denominator rate, rational period, insertion ratio, carry volume, or rigidity of an explicit constant/family. | `BA-03` (`CC-02` rate $1/2$), `BA-04` (`CC-42`/`CC-43` rate $5/12$), `BA-05` (`CC-45` ln 2 Lambert), `BA-10` (`OP-11`/`OP-22`/`SY-21` superpolynomial periods), `BA-11` (`SY-14` differential-algebra), `BA-33` (`GF-54` cyclotomic rigidity), `BA-36` (`GF-59` Pareto/Ridout/Fatou), `BA-43` (`GF-72` Frobenius quiet-band CC-50), `BA-45` (`GF-74` valuation-displacement & Genus–Pall). |
| `equivalence_reformulation` | 5 | An exact equivalence, algebraic collapse, or dichotomy showing a proposed mechanism reduces without independent distributional leverage. | `BA-29` (`GF-50`/`GF-64` Uvarov–Christoffel collapse), `BA-38` (`GF-62`/`GF-73` arcsine-Hankel & Norm-Form Padé Pell collapse), `BA-39` (`GF-62`/`GF-68`/`GF-73` piecewise grid-switching & Ostrowski equivalences), `BA-42` (`GF-72` Translate-Robustness Dichotomy), `BA-49` (`ST-35` zero-slack $4/11$ mixture reduction). |

### 2.2 Dedicated note on Ralf Stephan `arXiv:2610.21899` (`BA-48`, External input)

In `arXiv:math/0512404` (2005/2006), Richard Isaac reduced the base-2 simple normality of $\sqrt{s}$ (for every non-square integer $s \ge 2$) to a proposed dyadic tail-invariance property he called **Condition (TU)**: that the upper frequency of the binary digit $1$ in $\sqrt{\nu}$, along any subsequence, depends only on the tail of the dyadic expansion of $\nu$.

In the external unrefereed preprint *Isaac's Condition (TU) is false* (`arXiv:2610.21899` [math.NT], Oct 15, 2026), Ralf Stephan refutes Condition (TU) already for the full sequence via two proofs:
1. An **elementary proof by contradiction** under $(\mathrm{TU})_1$ constructing a Liouville square whose dyadic shift $+1/4$ yields incompatible upper frequencies ($0$ vs. $\ge 2/5$), without exhibiting a standalone counterexample;
2. A **measure-theoretic proof** pushing the fair base-$8$ Cantor measure forward under $g(\omega) = \sqrt{\omega^2/4 + 1/4}$ and invoking **Mosquera–Shmerkin** (Theorem 4.1, Fourier decay of smooth images) and **Davenport–Erdős–LeVeque** (Theorem 4.2, a.e. simple normality from Fourier decay), with Kaufman cited in Remark 4.5 for the ratio-$1/8$ Cantor measure decay estimate.

**Exact Lean 4 & evidence scope (`BA-48`):**
- Labeled strictly **`External input`** (external unrefereed preprint; **not** peer-reviewed and **not** in this repository's Lean 4 kernel).
- Per Appendix A of `arXiv:2610.21899`, Stephan reports Lean 4 machine verification of both proofs in his external development, where Proof 1 uses only standard Lean axioms and Proof 2 declares **exactly two** external axioms: `MS.fourierDecay_smoothImage` (Mosquera–Shmerkin Theorem 4.1) and `DEL.ae_simplyNormal_of_fourierDecay` (Davenport–Erdős–LeVeque Theorem 4.2) — there is no Kaufman axiom.
- Categorized as **`transfer_counterexample`** (blocking Isaac's tail-invariance reduction mechanism for $\sqrt{s}$; it leaves base-2 simple normality of $\sqrt{2}$, `BC-01`, completely open and changes no benchmark status).

### 2.3 Mechanical validation

Section 1 of `scripts/phase29_constraint_synthesis.py` parses `docs/atlas/BARRIERS_SCHEMA.md` directly and validates all 49 records (`2,199` exact checks): sequential unique `BA-01`–`BA-49` IDs, unique names, exact 14 fields per record, 5-category enum coverage ($\ge 5$ records per category), existence of all 49 referenced registry IDs in `docs/registry/*.toml`, existence of all 37 referenced `EA-*` IDs in `docs/atlas/expansions.toml`, existence of all `BC-*`/`BF-*` pointers in `docs/benchmarks/*.toml`, existence on disk of every cited repository file path, and mandatory coverage of all required Phase 29 Track A landmark barriers.

---

## 3. A3: Exact Rational LP, Dual-Certificate Engine & Stationary Markov Extension

### 3.1 The shift-consistent word polytope $\mathcal{P}_b(L)$

Fix $b \ge 2$ and word length $L \ge 2$. A probability vector $p = (p_w)_{w \in \Sigma_b^L} \in \mathbb{R}_{\ge 0}^{b^L}$ is **shift-consistent** if
$$\sum_{w \in \Sigma_b^L} p_w = 1, \qquad \sum_{a \in \Sigma_b} p_{a u} = \sum_{a \in \Sigma_b} p_{u a} \quad \text{for every } u \in \Sigma_b^{L-1}.$$
Let $\mathcal{P}_b(L) \subset \Delta(\Sigma_b^L)$ denote the compact convex rational polytope of all shift-consistent word distributions. Since the $b^{L-1}$ flow-conservation equations sum identically to $0 = 0$, $b^{L-1} - 1$ of them are independent (together with normalization), so $\dim \mathcal{P}_b(L) = b^L - b^{L-1} = (b - 1) b^{L-1}$. Any linear arithmetic constraint on word frequencies, digit means, NAF/signed-weight densities, carry-conservation expectations, or finite-column correlations takes the exact rational form $A_{\mathrm{ge}} p \ge b_{\mathrm{ge}}$ (or $A_{\mathrm{eq}} p = b_{\mathrm{eq}}$).

### 3.2 Stationary Markov Extension & Constructive Irrational Realizability

A critical soundness question for finite-horizon LP countermodels is whether a feasible $p \in \mathcal{P}_b(L)$ can ever be a "finite-level artifact" that fails to extend to a genuine shift-invariant probability measure on $\Sigma_b$, or fails to be realized by an actual irrational real number $x \in (0, 1)$. The next theorem resolves both questions affirmatively.

**Theorem A3.1 (Stationary Markov Extension Theorem).**
Let $b \ge 2$, $L \ge 2$, and $p \in \mathcal{P}_b(L)$. Then there exists a shift-invariant Borel probability measure $\mu_p \in \mathcal{M}_\sigma(\Sigma_b)$ whose length-$L$ cylinder marginal equals $p$: $\mu_p([w]) = p_w$ for all $w \in \Sigma_b^L$.

*Proof.* Put $q_u := \sum_{a \in \Sigma_b} p_{u a} = \sum_{a \in \Sigma_b} p_{a u}$ for $u \in \Sigma_b^{L-1}$. Define the order-$(L-1)$ transition probabilities $P(u, a)$ for $u \in \Sigma_b^{L-1}$ and $a \in \Sigma_b$ by
$$P(u, a) := \begin{cases} p_{u a} / q_u & \text{if } q_u > 0, \\ b^{-1} & \text{if } q_u = 0. \end{cases}$$
For every $m \ge L$ and every word $w = w_0 w_1 \cdots w_{m-1} \in \Sigma_b^m$, define inductively
$$\mu_p([w_0 \cdots w_{L-1}]) := p_{w_0 \cdots w_{L-1}}, \qquad \mu_p([w_0 \cdots w_{m-1}]) := \mu_p([w_0 \cdots w_{m-2}]) \cdot P(w_{m-L} \cdots w_{m-2},\ w_{m-1}).$$
We check right-marginal consistency (Kolmogorov compatibility) and left-marginal consistency ($\sigma$-invariance) by induction on $m \ge L$:
1. *Nonnegativity and right-marginal consistency:* Clearly $\mu_p([w]) \ge 0$, and for every $v = w_0 \cdots w_{m-2} \in \Sigma_b^{m-1}$ ($m \ge L + 1$), putting $u = w_{m-L} \cdots w_{m-2}$,
   $$\sum_{a \in \Sigma_b} \mu_p([v a]) = \mu_p([v]) \sum_{a \in \Sigma_b} P(u, a) = \mu_p([v]) \cdot 1 = \mu_p([v]),$$
   since $\sum_a P(u, a) = 1$ in both cases $q_u > 0$ and $q_u = 0$. By Kolmogorov's extension theorem (equivalently Riesz representation on locally constant functions on the compact Cantor space $\Sigma_b$), $\mu_p$ extends uniquely to a Borel probability measure on $\Sigma_b$ with $\mu_p([w]) = p_w$ for all $w \in \Sigma_b^L$.
2. *Shift-invariance (left-marginal consistency):* For $m = L + 1$ and $v = v_0 \cdots v_{L-1} \in \Sigma_b^L$, write $u = v_0 \cdots v_{L-2}$:
   $$\sum_{a \in \Sigma_b} \mu_p([a v]) = \left(\sum_{a \in \Sigma_b} p_{a u}\right) P(u, v_{L-1}) = q_u \cdot P(u, v_{L-1}) = p_{u v_{L-1}} = p_v.$$
   (When $q_u = 0$, both sides vanish because $0 \le p_{u v_{L-1}} \le \sum_c p_{u c} = q_u = 0$.) Inductively, for $m \ge L + 1$ and $v = v_0 \cdots v_{m-1} \in \Sigma_b^m$, the trailing transition factor $P(v_{m-L} \cdots v_{m-2}, v_{m-1})$ is independent of $a$, so
   $$\sum_{a \in \Sigma_b} \mu_p([a v]) = \left(\sum_{a \in \Sigma_b} \mu_p([a v_0 \cdots v_{m-2}])\right) P(v_{m-L} \cdots v_{m-2}, v_{m-1}) = \mu_p([v_0 \cdots v_{m-2}]) P(v_{m-L} \cdots v_{m-2}, v_{m-1}) = \mu_p([v]).$$
   Since cylinder sets generate the Borel $\sigma$-algebra, $\sigma_* \mu_p = \mu_p$, so $\mu_p \in \mathcal{M}_\sigma(\Sigma_b)$. $\square$

**Theorem A3.2 (Constructive Irrational Realizability via Hierholzer Cycle Decomposition).**
Every rational shift-consistent vector $p \in \mathcal{P}_b(L) \cap \mathbb{Q}^{b^L}$ is the exact limiting length-$L$ empirical word distribution of an explicit **irrational** real number $x \in (0, 1)$: $\lim_{N \to \infty} f_w(N; x) = p_w$ for every $w \in \Sigma_b^L$.

*Proof.* Let $M = \operatorname{lcm}_{w \in \Sigma_b^L} \operatorname{den}(p_w) \ge 1$, so $M p_w \in \mathbb{Z}_{\ge 0}$ and $\sum_w M p_w = M$. Form the directed multigraph $H$ on vertex set $\Sigma_b^{L-1}$ having $M p_w$ directed edges from $w_0 \cdots w_{L-2}$ to $w_1 \cdots w_{L-1}$ for each $w \in \Sigma_b^L$. Shift-consistency implies $\deg^-(u) = \deg^+(u)$ at every vertex $u$, so by Hierholzer's theorem (already kernel-verified in `HigherOrderTower.exists_euler_circuit`), $H$ decomposes into finitely many edge-disjoint directed Eulerian circuits $C_1, \ldots, C_k$ of lengths $\ell_1 + \cdots + \ell_k = M$, corresponding to periodic words $W_1, \ldots, W_k$ whose weighted edge multiset reproduces $M p_w$ identically.

Construct an infinite digit sequence $\omega \in \Sigma_b$ in rounds $r = 1, 2, \ldots$: in round $r$, concatenate $W_1^r$, a length-$L$ bridge word, $W_2^r$, …, $W_k^r$, and a single aperiodic marker bit flip (preventing eventual periodicity and preventing a $(b - 1)^\infty$ tail, using at most $k L + 2$ symbols per round). Because round $r$ has length $r M + O(k L)$ while the cumulative round-$r$ word counts equal $\frac{r(r+1)}{2} M p_w + O(r k L)$ and partial-round deviations contribute at most $O(r M / (r^2 M)) = O(1/r) \to 0$, the real number $x = \pi_b(\omega) \in (0, 1)$ is irrational and satisfies $f_w(N; x) \to p_w$ for every $w \in \Sigma_b^L$. $\square$

*Operational consequence.* Whenever our rational LP finds a feasible countermodel $p^* \in \mathcal{P}_b(L) \cap \mathbb{Q}^{b^L}$ satisfying constraints $K_1, \ldots, K_m$ with $p^*_w = 0$, Theorems A3.1–A3.2 turn $p^*$ into an unconditional mathematical proof that NO argument using only $K_1, \ldots, K_m$ can force $\liminf f_w(N; x) > 0$.

### 3.3 Exact `Fraction` Simplex, Zero-Trust Farkas Verifier, and Honest SOS Scope

In `scripts/phase29_constraint_synthesis.py`, we solve
$$\min \{ c^\top p : A_{\mathrm{eq}} p = b_{\mathrm{eq}},\ A_{\mathrm{ge}} p \ge b_{\mathrm{ge}},\ p \ge 0 \}$$
via an exact two-phase `Fraction` simplex implementation using Bland's anti-cycling rule (zero floating-point operations anywhere). Crucially, the proof checker (`verify_lp_optimal` / `verify_lp_infeasible`) is **zero-trust** with respect to the solver:
- **Optimal certificate $(p^*, u, y)$:** checks $p^* \ge 0$, $A_{\mathrm{eq}} p^* = b_{\mathrm{eq}}$, $A_{\mathrm{ge}} p^* \ge b_{\mathrm{ge}}$, $y \ge 0$, componentwise $u^\top A_{\mathrm{eq}} + y^\top A_{\mathrm{ge}} \le c^\top$, and strong duality $u^\top b_{\mathrm{eq}} + y^\top b_{\mathrm{ge}} = c^\top p^*$. For every feasible $p \ge 0$, this algebraically proves
  $$c^\top p \ge (u^\top A_{\mathrm{eq}} + y^\top A_{\mathrm{ge}}) p = u^\top b_{\mathrm{eq}} + y^\top (A_{\mathrm{ge}} p) \ge u^\top b_{\mathrm{eq}} + y^\top b_{\mathrm{ge}} = c^\top p^*.$$
- **Farkas infeasibility certificate $(u, y)$:** checks $y \ge 0$, $u^\top A_{\mathrm{eq}} + y^\top A_{\mathrm{ge}} \le 0$ componentwise, and $u^\top b_{\mathrm{eq}} + y^\top b_{\mathrm{ge}} > 0$, proving infeasibility of $B \cap \bigcap_i K_i$ unconditionally.

**Theorem A3.3 (Sound Rational Nonlinear/SOS Relaxations vs. Floating-Point Non-Evidence).**
When constraints are polynomial in $\mu$ (for example, $2 \times 2$ Toeplitz Gram determinant $\det G_2(1) = 1 - |S(1)|^2 \ge \gamma$ from `GF-49`, or variance bounds $\operatorname{Var}_\mu(g) \le V$), any exact rational identity
$$f_{\mathrm{obj}}(\mu) - v^* = \sum_i \lambda_i g_i(\mu) + q(\mu)^\top Q \, q(\mu) \qquad (\lambda_i \in \mathbb{Q}_{\ge 0},\ Q \in \mathbb{Q}^{d \times d}_{\mathrm{sym}} \text{ PSD})$$
is a **sound outer relaxation certificate** proving $\min f_{\mathrm{obj}} \ge v^*$ once $Q \succeq 0$ is verified by exact rational $L D L^\top$ factorization ($D_j \ge 0$, with $L_{ij} = 0$ consistency whenever $D_j = 0$, verified in `verify_exact_ldlt_psd`). Conversely, floating-point SDP/SOS solvers NEVER constitute mathematical proof of infeasibility or optimality — both because ill-conditioned interior-point residuals can violate primal/dual feasibility (promoting numerical infeasibility to a false proof) and because of intrinsic SOS ceilings such as `GF-53`'s modular moment-positivity barrier (`BA-31`).

---

## 4. A4: Combining Arithmetic Representations & Coupled Orbits

### 4.1 Common-orbit representation fusion ($\ln 2$, $\pi$, $\sqrt{2}$, Lambert)

Different representations of the same constant $x$ in the same radix $b$ share the identical canonical digit sequence $\omega(x) \in \Sigma_b$ and identical limit-measure set $C_b(x) \subseteq \mathcal{M}_\sigma(\Sigma_b)$:
- **$\ln 2$ (`BC-09`):** `EA-01` (Mercator–Euler), `EA-14` (Alladi–Robinson), `EA-40` (all-prime gauge), `EA-41` ($P_{4,\mathrm{sym}}$), `EA-42` (adaptive shifted multipole), `EA-43` (decoupled Rukhadze–Hata).
- **$\pi$ (`BC-08`):** `EA-04` (BBP), `EA-05` (Bellard), `EA-08` (Ramanujan), `EA-13` (Dalzell), `EA-44` (Machin kernel).
- **$\sqrt{2}$ (`BC-01`):** `EA-10` (central binomial), `EA-32` (bivariate diagonal), and Ostrowski/Pell dynamics (`GF-68`, `GF-73`).
- **Lambert series (`BC-37`, `BC-39`):** Lambert form $\sum 1/(2^{kn} \pm 1)$ vs. divisor-sum form $\sum a(n) 2^{-kn}$ vs. canonical NAF signed-weight representation (`GF-36`, `GF-42`, `GF-44`, `GF-51`, `GF-65`).

Consequently, if representation $r$ proves a weak-*-closed constraint $C_b(x) \subseteq K^{(r)}$, then $C_b(x) \subseteq \bigcap_r K^{(r)}$ unconditionally. Honest boundary: for $\ln 2, \pi, \sqrt{2}$, current representations yield only sublinear transition bounds ($O(\log N)$ for $\ln 2, \pi$ via `GF-50`/`GF-72`; $O(\sqrt{N})$ for $\sqrt{2}$ via BBCP / `GF-62`/`GF-73`), which vanish in the weak-* limit (Theorem A6.1); by contrast, for dense Lambert series $E(2^k), E_+(2^k)$, divisor-mass bounds (`GF-36`/`GF-44`) and carry-conservation / exit bounds (`GF-42`/`GF-51`/`GF-65`) both yield nontrivial linear inequalities directly on $C_2(x)$.

### 4.2 Exact rational-scaling orbit coupling ($q \{b^n y\} \equiv \{b^n x\} \pmod 1$)

Let $b \ge 2$ and $q \ge 2$ be integers (typically $\gcd(b, q) = 1$, such as $q = 3, 5, 7$ in base 2 for $y = x/q$ as in `GF-16`, `GF-20`, `GF-62`, `GF-73`). Suppose $x, y \in \mathbb{R}$ satisfy $q y \equiv x \pmod{\mathbb{Z}}$. Then for every $n \ge 0$, the fractional parts $u_n = \{b^n x\}$ and $v_n = \{b^n y\}$ satisfy $q v_n \equiv u_n \pmod 1$.

**Theorem A4.1 (Exact Joint Torus & $q$-State Carry-Transducer Coupling).**
1. *(Circle / harmonic coupling)* The joint empirical measures $\eta_N(x, y) := \frac{1}{N} \sum_{n=0}^{N-1} \delta_{(\{b^n x\}, \{b^n y\})}$ on $\mathbb{T}^2$ are supported on the closed $(T_b \times T_b)$-invariant 1-dimensional coupling graph $\mathcal{G}_q := \{(q v \bmod 1, v) : v \in \mathbb{T}\}$. Every cluster point $\eta \in C_b^{\mathbb{T}^2}(x, y)$ satisfies $(\mathrm{proj}_1)_* \eta = (M_q)_* ((\mathrm{proj}_2)_* \eta)$, and in Fourier harmonics
   $$\widehat{\nu_x}(k) = \widehat{\nu_y}(q k) \qquad \text{for all } k \in \mathbb{Z}.$$
2. *(Exact symbolic carry transducer $G_{b,q}$)* Define the carry state $c_n := \lfloor q \{b^n y\} \rfloor \in \{0, 1, \ldots, q - 1\}$ so that $q \{b^n y\} = c_n + \{b^n x\}$. Then for **every** $n \ge 0$, the base-$b$ digits $d_{n+1}(x), d_{n+1}(y) \in \{0, \ldots, b - 1\}$ obey the exact deterministic $q$-state transition law
   $$b c_n + d_{n+1}(x) = q d_{n+1}(y) + c_{n+1},$$
   with $d_{n+1}(y) = \lfloor (b c_n + d_{n+1}(x))/q \rfloor$ and $c_{n+1} = (b c_n + d_{n+1}(x)) \bmod q$. Furthermore, $(c, d_x, d_y, c') \mapsto (q - 1 - c,\ b - 1 - d_x,\ b - 1 - d_y,\ q - 1 - c')$ is an exact automorphism of $G_{b,q}$.

*Proof.* Write $\{b^n y\} = (d_{n+1}(y) + \{b^{n+1} y\})/b$ and $\{b^n x\} = (d_{n+1}(x) + \{b^{n+1} x\})/b$. Multiplying the first by $q$ and substituting $q \{b^m y\} = c_m + \{b^m x\}$ at $m = n, n+1$ yields
$$c_n + \frac{d_{n+1}(x) + \{b^{n+1} x\}}{b} = \frac{q d_{n+1}(y) + c_{n+1} + \{b^{n+1} x\}}{b}.$$
Canceling $\{b^{n+1} x\}/b$ and multiplying by $b$ gives $b c_n + d_{n+1}(x) = q d_{n+1}(y) + c_{n+1}$. Since $0 \le c_{n+1} < q$, division with remainder uniquely determines $(d_{n+1}(y), c_{n+1})$ from $(c_n, d_{n+1}(x))$. The complement automorphism follows from $b(q - 1 - c) + (b - 1 - d_x) = b q - 1 - (b c + d_x) = q(b - 1 - d_y) + (q - 1 - c')$. $\square$

### 4.3 Finite-grid & harmonic separation of genuine concentration from rational-grid switching (`GF-73`)

Specialize to $(b, q) = (2, 3)$ ($3\{2^n y\} \equiv \{2^n x\} \pmod 1$). The transducer $G_{2,3}$ has 3 states $\{0, 1, 2\}$, 6 edges $(c, d_x, d_y, c')$, 12 length-2 paths, and 24 length-3 paths (all exhaustively audited in `scripts/phase29_constraint_synthesis.py` §3):
$$e_0 = (0,0,0,0),\quad e_1 = (0,1,0,1),\quad e_2 = (1,0,0,2),\quad e_3 = (1,1,1,0),\quad e_4 = (2,0,1,1),\quad e_5 = (2,1,1,2).$$

**Theorem A4.2 (Exact $G_{2,3}$ Grid-Switching Characterization & Same-Index Transition Lift).**
1. *(Exact bad set $\tau(x) = 0$)* A stationary distribution on $G_{2,3}$ has zero $x$-transitions ($\tau(x) = 0$, i.e., $x \in B_{D^+=1}^{(2)}$) if and only if its $y$-marginal lies in the 3-torsion triangle
   $$\Delta_{\Gamma_3} := \operatorname{conv}\{\delta_{0^\infty},\ \delta_{1^\infty},\ \mu_{(01)^\infty}\},$$
   corresponding on $\mathbb{T}$ to $y$ concentrating on $\Gamma_3 = \{0, 1/3, 2/3\}$ (where $\widehat{\nu_y}(3) = \widehat{\nu_x}(1) = 1$, and on all of $\Delta_{\Gamma_3}$, $\int \cos(2\pi t)\, d\nu_y(t) = 1 - \frac{3}{2}\tau(y)$). This is the exact symbolic mechanism of `GF-73` Countermodels A–D (`BA-39`): $y = 1/3 + u$ ($u \in M_2$) maximizes $\tau(y) = 1$ while keeping $\tau(x) = 0$ ($x \in K_2$).
2. *(Pointwise same-index transition lift)* For every real $x, y$ with $3 y \equiv x \pmod 1$ and every $n \ge 0$:
   $$d_{n+1}(y) d_{n+2}(y) d_{n+3}(y) \in \{001, 110\} \implies d_{n+1}(x) \neq d_{n+2}(x).$$
3. *(Exact finite-sample bridge)* For every $N \ge 1$,
   $$\tau_N(x; 2) \ge f_{001}(N; y) + f_{110}(N; y) \ge \tau_N(y; 2) - f_{010}(N; y) - f_{101}(N; y) - \frac{2}{N}.$$
   In the stationary limit on $G_{2,3}$, $\min[\tau(x) - (\tau(y) - p_y(010) - p_y(101))] = 0$ (sharp, attained at $y = 1/5, x = 3/5$).

*Proof.* (1) Setting $d_x \equiv 0$ leaves only the fixed loop $e_0$ ($d_y = 0^\infty$) and the 2-cycle $e_2 \leftrightarrow e_4$ ($d_y = (01)^\infty$); setting $d_x \equiv 1$ leaves only $e_5$ ($d_y = 1^\infty$) and the 2-cycle $e_1 \leftrightarrow e_3$ ($d_y = (01)^\infty$). (2) If $d_{n+1}(y) d_{n+2}(y) d_{n+3}(y) = 001$, then $\{2^n y\} \in [1/8, 1/4)$, so $3\{2^n y\} \in [3/8, 3/4) \subset [1/4, 3/4)$, meaning $\{2^n x\} \in [1/4, 3/4)$, i.e. $d_{n+1}(x) \neq d_{n+2}(x)$. If $d_{n+1}(y) d_{n+2}(y) d_{n+3}(y) = 110$, then $\{2^n y\} \in [3/4, 7/8)$, so $3\{2^n y\} \in 2 + [1/4, 5/8)$, again forcing $\{2^n x\} \in [1/4, 3/4)$. (3) Disjointness of $[001]$ and $[110]$ gives $\tau_N(x; 2) \ge f_{001}(N; y) + f_{110}(N; y)$. By 1-step telescoping of `00` and `11` on $y$, $|f_{001}(N; y) - f_{100}(N; y)| \le 1/N$ and $|f_{110}(N; y) - f_{011}(N; y)| \le 1/N$. Since $[1/4, 3/4) = [010] \sqcup [011] \sqcup [100] \sqcup [101]$,
$$\tau_N(y; 2) - f_{010}(N; y) - f_{101}(N; y) = f_{011}(N; y) + f_{100}(N; y) \le f_{110}(N; y) + f_{001}(N; y) + \frac{2}{N} \le \tau_N(x; 2) + \frac{2}{N}. \quad \square$$

---

## 5. A5: Solved Controls, Combined-Constraint Theorems & Track D Lean 4 Blueprint

### 5.1 Calibration on seven solved control families

Before proving new combined-constraint theorems, we ran the exact rational engine (`scripts/phase29_constraint_synthesis.py` §4, 1,887 `[exact]` checks) across seven solved control families:

| Control Family | Input Constraint(s) | Exact Engine Output & Interpretation |
| --- | --- | --- |
| **1. Stoneham $\alpha(2, 3)$** (`EA-33`, `ST-01`) | $\mu = \lambda_2$ at $L = 2, 3, 4$ | Passes exact Markov extension & Hierholzer ($M = 2^L$ de Bruijn cycle); $D_\infty = 0$, $\tau = 1/2$, $\bar{\sigma}_1 = 1/3$. |
| **2. Disjunctive nonnormal $E(8)$** (`GF-36`, `GF-42`, `GF-52`) | `GF-36` kernel-verified $f_1 \le 29/60$ | Farkas-certifies $G_1 \cap K = \emptyset$ and $D^-(E(8); 2) \ge 1/60$; certifies $f_1 \le 29/60$ alone admits $\delta_{0^\infty} \in K_2$ ($\tau = 0$), while combining with `GF-42` zero-run exclusion ($f_{000} \le 2/5$) forces $\tau \ge 7/60$ and $D^+ \le 53/60 < 1$. |
| **3. Euler products $E_2$ (`GF-03`) & $E_2^2$ (`GF-74`)** | $E_2$: $\frac{1}{2}(\delta_{0^\infty} + \delta_{1^\infty})$; $E_2^2$: $c_* \le f_{0^4}, f_{1^4} \le 1 - c_*$ ($c_0=114825293/10^9<c_*$, a certified lower bound used here) | Certifies $E_2 \in G_1 \cap B_{D^+=1}^{(2)}$ (simply normal yet in $K_2$); for $E_2^2$, Farkas-certifies $G_4 \cap K = \emptyset$ ($D^- \ge c_0 - 1/16$), AND certifies via $E_2$ as primal witness ($\tau = 0$) that constant-block bounds alone cannot rule out $E_2^2 \in K_2$. |
| **4. `GF-45` prescribed reciprocals** | $(1 - \alpha)\lambda_2 + \alpha \delta_{0^\infty}$ ($\alpha \in \{0, 1/4, 1/2, 3/4, 1\}$) | Exact Markov extension and exact Toeplitz determinant identity $\det((1 - \alpha) I_r + \alpha J_r) = (1 - \alpha)^{r-1}(1 + (r - 1)\alpha)$ for $r = 2, 3, 4, 5$. |
| **5. Biased Bernoulli & symmetric Markov** | $\mathrm{Bern}(1/3)$; 2-state Markov $p \in \{1/4, 3/4\}$ | $\mathrm{Bern}(1/3)$: exact $\tau = 4/9 > 0$ ($D^+ < 1$, $[0, 1/4)$ excess $7/36$), contrasting with $a_* = 0$ (`GF-49`); symmetric Markov has $f_1 = 1/2$ and arbitrary $\tau = p$. |
| **6. Geometric reset countermodels** (`GF-47`, `GF-50`, `GF-55`) | Resets at $2^j - 1$ ($N = 2^6, 2^{10}, 2^{14}$) | Exact count $\tau_N \le 2 K / 2^K \to 0$, confirming $O(\log N)$ resets collapse to $\delta_{0^\infty} \in K_2$. |
| **7. Sparse signed-digit / NAF (`GF-44`)** | $\mu([3/16, 13/16)) \le 2\rho$ (admissible upper bounds, using $93694/100000 < 937/1000$: $E_+(8)$: $\rho = 937/3000$; $E_+(64)$: $\rho = 937/6000$) | Re-certifies exact 3-normal 4-cycle witness $\frac{1}{8}\delta_{0^\infty} + \frac{1}{8}\delta_{1^\infty} + \frac{3}{8}\mu_{(001)^\infty} + \frac{3}{8}\mu_{(110)^\infty}$ attaining $\bar{g}_3 = 1/4$; Farkas-certifies $G_4 \cap K_{E_+(8)} = \emptyset$; certifies exact pure-NAF bound $p_{0000} + p_{1111} \ge 1 - 4\rho = 563/1500$ for $E_+(64)$. |

### 5.2 Three genuine combined-constraint theorems (separate insufficiency + exact Farkas synergy)

Each theorem below combines **two distinct arithmetic information classes** that are **each separately insufficient** (proved by explicit shift-invariant countermodels realized by irrational reals via Theorem A3.2), yet **jointly force a sharp, strictly positive lower frequency or strict $D^+(x; 2) < 1$** via a human-checkable exact rational Farkas dual certificate.

#### Theorem A5.1 (Digit-Mass Upper Bound + Zero-Run Exclusion $\implies$ Positive Transition Density & $D^+(x; 2) < 1$)

Let $L \ge 2$ and $0 \le \alpha < \beta \le 1$. Suppose a real number $x \in \mathbb{R}$ satisfies simultaneously:
- **(C1) Digit-mass upper bound (cf. `GF-36`):** $\limsup_{N \to \infty} f_1(N; x) \le \alpha$;
- **(C2) Zero-run exclusion (cf. `GF-42`):** $\limsup_{N \to \infty} f_{0^L}(N; x) \le 1 - \beta$.

Then:
1. *(Separate insufficiency)* Hypothesis (C1) alone admits an irrational $x_1 \in K_2$ with $\tau_N(x_1; 2) \to 0$ and $D_N(x_1; 2) \to 1$ (any $x_1 \in M_2$ with limit $\delta_{0^\infty}$, e.g. $\sum 2^{-k!}$). Hypothesis (C2) alone admits an irrational $x_2 \in K_2$ with $\tau_N(x_2; 2) \to 0$ and $D_N(x_2; 2) \to 1$ (e.g. $1 - x_1$ with limit $\delta_{1^\infty}$, or simply normal Euler's product $E_2$ whenever $\beta \le 1/2$).
2. *(Exact finite-sample & asymptotic synergy)* For **every** $N \ge 1$,
   $$\tau_N(x; 2) \ge \frac{2}{L - 1}\Big(1 - f_{0^L}(N; x) - f_1(N; x)\Big) - \frac{L - 1}{N}.$$
   Consequently,
   $$\liminf_{N \to \infty} \tau_N(x; 2) \ge \frac{2(\beta - \alpha)}{L - 1} > 0, \qquad D^+(x; 2) \le \max\!\left(\frac{7}{8},\ 1 - \frac{2(\beta - \alpha)}{L - 1}\right) < 1.$$
3. *(Exactness / sharpness)* The bound is exact: at $L = 3, \alpha = 1/3, \beta = 1/2$, the periodic orbit $(0^8 1^4)^\infty$ (and its Theorem A3.2 irrational perturbation) attains $f_1 = 1/3$, $f_{000} = 1/2$, and $\tau = 1/6 = \frac{2(1/2 - 1/3)}{3 - 1}$ with zero slack.

*Proof & explicit Farkas dual.* Partition $\Sigma_2^L$ disjointly into $\{0^L\}$, $\{w : w_0 = 1\}$, and the $L - 1$ sets $E_j = [0^{j+1} 1]$ ($0 \le j \le L - 2$). Thus $1 - f_{0^L}(N; x) - f_1(N; x) = \sum_{j=0}^{L-2} f_{0^{j+1} 1}(N; x)$. Since $\sigma^n \omega \in [0^{j+1} 1] \implies \sigma^{n+j}\omega \in [01]$, shifting by $j$ steps yields $f_{0^{j+1} 1}(N; x) \le f_{01}(N; x) + j/N$. By 1-bit telescoping, $f_{01}(N; x) - f_{10}(N; x) = (d_{N+1} - d_1)/N \le 1/N$, so $f_{01}(N; x) \le \frac{1}{2}\tau_N(x; 2) + \frac{1}{2N}$. Summing over $j = 0, \ldots, L - 2$ gives
$$1 - f_{0^L}(N; x) - f_1(N; x) \le \frac{L - 1}{2}\tau_N(x; 2) + \frac{(L - 1)^2}{2 N}.$$
Multiplying by $\frac{2}{L - 1}$ gives the finite-sample bound; taking $\liminf_{N \to \infty}$ and applying `BinaryDiscrepancy.asymptoticDiscrepancy_le_transitions` yields $D^+(x; 2) < 1$. At $L = 3$, the Farkas dual on $\Sigma_2^3$ has potential $\theta(u_0 u_1) = \mathbf{1}_{u_0 = 1} + \mathbf{1}_{u = 01} \in \{0, 1\}$, satisfying the pointwise integer identity
$$\tau(w) + \big(\theta(w_1 w_2) - \theta(w_0 w_1)\big) - (1 - \mathbf{1}_{000}(w) - \mathbf{1}_{w_0 = 1}(w)) = \mathbf{1}_{101}(w) \ge 0 \qquad \forall w \in \Sigma_2^3.$$
Certified across $(L, \alpha, \beta) \in \{(3, 1/3, 1/2), (3, 29/60, 3/5), (4, 1/4, 1/2), (5, 1/5, 3/5)\}$ in `scripts/phase29_constraint_synthesis.py` §5. $\square$

#### Theorem A5.2 (Coupled-Orbit Rational Scaling $3\{2^n y\} \equiv \{2^n x\} \pmod 1$: $y$-Transitions + $3$-Torsion Suppression $\implies$ $D^+(x; 2) < 1$)

Let $x, y \in \mathbb{R}$ satisfy $3 y \equiv x \pmod{\mathbb{Z}}$ (e.g. $y = x/3$), and let $0 \le \gamma < \tau_0 \le 1$. Suppose $y$ satisfies simultaneously:
- **(C1) Lower transition density on $y$:** $\liminf_{N \to \infty} \tau_N(y; 2) \ge \tau_0$;
- **(C2) Upper bound on $3$-torsion alternating words of $y$:** $\limsup_{N \to \infty} \big(f_{010}(N; y) + f_{101}(N; y)\big) \le \gamma$.

Then:
1. *(Separate insufficiency — explaining `GF-73`)* Hypothesis (C1) alone admits an irrational pair $(x, y)$ with $x \in K_2$ ($\tau_N(x; 2) \to 0$, $D_N(x; 2) \to 1$): take $y = 1/3 + u$ for any irrational $u \in M_2$ (then $x = 3u \in K_2$, while $\tau_N(y; 2) \to 1 \ge \tau_0$). Hypothesis (C2) alone admits $y = u \in M_2$, $x = 3u \in K_2$ (then $f_{010}(N; y) + f_{101}(N; y) \to 0 \le \gamma$, while $\tau_N(x; 2) \to 0$).
2. *(Joint synergy)* Combining (C1), (C2), and the coupling $3\{2^n y\} \equiv \{2^n x\} \pmod 1$ yields, via Theorem A4.2(3),
   $$\liminf_{N \to \infty} \tau_N(x; 2) \ge \tau_0 - \gamma > 0, \qquad D^+(x; 2) \le \max\!\left(\frac{7}{8},\ 1 - (\tau_0 - \gamma)\right) < 1.$$
3. *(Exactness / sharpness)* Equality $\tau(x) = \tau_0 - \gamma$ is attained on $y = 1/5 = (0011)^\infty$, $x = 3/5 = (1001)^\infty$ ($\tau(y) = 1/2$, $f_{010}(y) + f_{101}(y) = 0$, $\tau(x) = 1/2$), and across the entire coupled 24-path LP polytope on $G_{2,3}$ (certified at $(\tau_0, \gamma) \in \{(1/2, 1/4), (1/2, 0), (3/5, 1/5)\}$ in `scripts/phase29_constraint_synthesis.py` §5).

*Proof.* Direct consequence of Theorem A4.2(3) and `BinaryDiscrepancy.asymptoticDiscrepancy_le_transitions`; the coupled 24-path exact rational Farkas dual is independently verified in §5 of the script. $\square$

#### Theorem A5.3 (NAF Signed-Weight Upper Bound + Binary Digit-`1` Lower Bound on $\Sigma_2^4$ $\implies$ Forced `1111` Runs)

Let $\rho \ge 0$ and $\alpha \in [0, 3/4]$ satisfy $\alpha > 3\rho$. Suppose $x \in \mathbb{R}$ satisfies simultaneously:
- **(C1) Canonical NAF signed-weight upper bound (`GF-44`, `NafGeometricTransfer.lean`):** $\limsup_{N \to \infty} \mu_N(x)([3/16, 13/16)) \le 2\rho$ (which follows directly from `NafDensityLE x ρ`);
- **(C2) Binary digit-`1` frequency lower bound:** $\liminf_{N \to \infty} f_1(N; x) \ge \alpha$.

Then:
1. *(Separate insufficiency)* Hypothesis (C1) alone admits $\delta_{0^\infty}$ (and irrational $x_1 \in M_2$), which has $\mu([3/16, 13/16)) = 0 \le 2\rho$ and $f_{1111} = 0$. Hypothesis (C2) alone admits the periodic orbit $(0111)^\infty$ (i.e. $7/15$, and its Theorem A3.2 irrational perturbation), which has $f_1 = 3/4 \ge \alpha$ and $f_{1111} = 0$.
2. *(Exact finite-sample & asymptotic synergy)* Define the integer potential $\Phi : \Sigma_2^3 \to \{-4, -3, -2, -1, 0\}$ by
   $$\Phi(000) = 0,\quad \Phi(001) = -3,\quad \Phi(010) = -3,\quad \Phi(011) = -3,\quad \Phi(100) = -1,\quad \Phi(101) = -4,\quad \Phi(110) = -2,\quad \Phi(111) = 0.$$
   Then for **every** $w \in \Sigma_2^4$,
   $$2 \mathbf{1}_{1111}(w) - 2 \mathbf{1}_{w_0 = 1}(w) + 3 \mathbf{1}_{[3/16, 13/16)}(w) - \big(\Phi(w_1 w_2 w_3) - \Phi(w_0 w_1 w_2)\big) \in \{0, 1, 2, 3, 4\} \subseteq \mathbb{Z}_{\ge 0},$$
   with **10 of the 16 words attaining exact zero slack** (`0000`, `0010`, `0111`, `1000`, `1010`, `1011`, `1100`, `1101`, `1110`, `1111`). Summing along any orbit $\sigma^n \omega(x)$ for $0 \le n < N$ yields, for **every** $N \ge 1$,
   $$f_{1111}(N; x) \ge f_1(N; x) - \frac{3}{2} \mu_N(x)([3/16, 13/16)) - \frac{2}{N},$$
   and hence
   $$\liminf_{N \to \infty} f_{1111}(N; x) \ge \alpha - 3\rho > 0.$$
3. *(Exactness / sharpness & application to $E_+(64)$)* The exact Farkas dual multipliers are $y = (3/2, 1)$, and equality $f_{1111} = \alpha - 3\rho$ holds for the mixture of the all-zero orbit, the all-one orbit and the period-four orbit $(0111)^\infty$ with respective weights $1-\alpha-\rho$, $\alpha-3\rho$ and $4\rho$. These are nonnegative throughout the stated range and sum to one. Two of the four cyclic windows of the last orbit lie in the central interval. The mixture therefore has central mass $2\rho$, digit-one mass $\alpha$, and four-one mass $\alpha-3\rho$. Using the admissible upper bound $\rho=937/6000$ implied by GF-44 for $E_+(64) = \sum_{n \ge 1} 1/(2^{6n} + 1)$ shows unconditionally that if $E_+(64)$ were simply normal ($f_1 = 1/2$), then $\liminf f_{1111}(N; E_+(64)) \ge 1/2 - 2811/6000 = 63/2000 = 0.0315 > 0$ (and symmetrically for $f_{0000}$).

*Proof.* Direct verification of all 16 cases $w \in \Sigma_2^4$ (checked exhaustively in `scripts/phase29_constraint_synthesis.py` §5), plus $|\Phi(w_N) - \Phi(w_0)| \le 4$ for the telescoping boundary error $4/(2N) = 2/N$. $\square$

#### Theorem A5.4 (Redundant-Constraint Control: Zero Synergy Benchmark)

Adding either the derived transition upper bound $\tau(\mu) = \mu([1/4, 3/4)) \le 2\rho$ (strictly implied by $[1/4, 3/4) \subset [3/16, 13/16)$) or the $\ell = 1$ NAF interior bound $\mu([011] \cup [100]) \le \rho$ to Theorem A5.3 at $(\rho = 1/10, \alpha = 1/2)$ produces exact Farkas dual weight $y_3 = 0$ and leaves the certified optimum completely unchanged ($1/5 \to 1/5$). Thus the framework cleanly distinguishes genuine cross-class synergy (Theorems A5.1–A5.3) from redundant constraint stacking (Theorem A5.4).

### 5.3 Concrete Lean 4 Blueprint for Track D (`NormalityChecker/ConstraintSynthesis.lean`)

All three combined-constraint theorems (A5.1, A5.2, A5.3) were engineered so that their finite-sample telescoping proofs require **zero** measure theory or simplex machinery inside Lean 4 and build directly on existing kernel-verified modules (`NormalityChecker.BinaryDiscrepancy`, `NormalityChecker.HigherOrderTower`, `NormalityChecker.NafGeometricTransfer`):

```lean
-- Blueprint for Track D: NormalityChecker/ConstraintSynthesis.lean
-- Imports: NormalityChecker.BinaryDiscrepancy, NormalityChecker.HigherOrderTower,
--          NormalityChecker.NafGeometricTransfer

-- 1. General finite-sample telescoping lemma for bounded potentials Φ : Fin (2 ^ k) → ℤ:
--    If ∀ w : Fin (2 ^ (k + 1)), c_obj w + (Φ (suffix w) - Φ (prefix w)) ≥ rhs w,
--    then summing over n ∈ Finset.range N yields a direct `wordFreq` inequality with error ≤ (max Φ - min Φ) / N.

-- 2. Target Theorem D1 (Theorem A5.1 — Digit-Mass + Zero-Run Exclusion ⇒ D^+ < 1):
--    theorem transitionFrequency_ge_of_digit_and_zeroRun (x : ℝ) (L : ℕ) (hL : 2 ≤ L) (N : ℕ) (hN : 0 < N) :
--      (2 : ℝ) / (L - 1) * (1 - wordFreq 2 L x 0 N - digitFreq 2 x 1 N) - (L - 1 : ℝ) / N
--        ≤ transitionFrequency x N
--    theorem asymptoticDiscrepancy_lt_one_of_digit_and_zeroRun
--      (h1 : limsup (digitFreq 2 x 1) atTop ≤ α)
--      (h0 : limsup (wordFreq 2 L x 0) atTop ≤ 1 - β) (hαβ : α < β) :
--      asymptoticDiscrepancy x ≤ max (7/8) (1 - 2 * (β - α) / (L - 1)) ∧ asymptoticDiscrepancy x < 1
--    (Plugs directly into BinaryDiscrepancy.asymptoticDiscrepancy_le_transitions!)

-- 3. Target Theorem D2 (Theorem A5.2 — Coupled Scaling 3y ≡ x (mod 1) ⇒ D^+(x; 2) < 1):
--    theorem transitionFrequency_three_mul_ge (y : ℝ) (N : ℕ) (hN : 0 < N) :
--      transitionFrequency y N - wordFreq 2 3 y 2 N - wordFreq 2 3 y 5 N - 2 / (N : ℝ)
--        ≤ transitionFrequency (3 * y) N
--    (Proved from two 3-line interval inclusions: y ∈ [1/8, 1/4) ∪ [3/4, 7/8) ⇒ fract(3y) ∈ [1/4, 3/4),
--     plus 1-step telescoping of wordFreq 2 3 y 1 vs 4 and 6 vs 3!)

-- 4. Target Theorem D3 (Theorem A5.3 — NAF + Digit-1 Lower Bound ⇒ Forced 1111 Runs):
--    def nafPotential : Fin 8 → ℤ := ![0, -3, -3, -3, -1, -4, -2, 0]
--    theorem naf_digitOne_pointwise (w : Fin 16) : ... (closed by `decide`!)
--    theorem wordFreq_1111_ge_of_naf_and_digitOne (x : ℝ) (N : ℕ) (hN : 0 < N) :
--      digitFreq 2 x 1 N - (3/2 : ℝ) * frequency (shift 2 x) (3/16) (13/16) N - 2 / (N : ℝ)
--        ≤ wordFreq 2 4 x 15 N
--    theorem liminf_wordFreq_1111_ge_of_nafDensityLE (hnaf : NafDensityLE x ρ)
--      (h1 : α ≤ liminf (digitFreq 2 x 1) atTop) :
--      α - 3 * ρ ≤ liminf (wordFreq 2 4 x 15) atTop
```

Notice that all three target theorems reduce in Lean 4 to elementary `Finset.sum` telescoping, `linarith`, `decide` on `Fin 16`, and existing `Filter.liminf`/`limsup` lemmas already used throughout `BinaryDiscrepancy.lean` and `NafGeometricTransfer.lean`.

---

## 6. A6: Honest Limits of Constraint Synthesis

A rigorous synthesis framework must state precisely where it **stops**. The five theorems below delimit the exact boundary of weak-limit constraint synthesis on $\mathcal{M}_\sigma(\Sigma_b)$.

**Theorem A6.1 (Vanishing of Sublinear Complexity in Weak Limits).**
Let $\phi \in C(\Sigma_b)$ satisfy $\phi \ge 0$, and suppose an arithmetic argument proves a sublinear lower bound $\sum_{n=0}^{N-1} \phi(\sigma^n \omega(x)) \ge g(N)$ with $g(N) = o(N)$ (such as $\chi_N(\ln 2) \ge 0.5694 \log_2 N$ in `GF-72`, $\chi_N(\sqrt{2}) \ge c \sqrt{N}$ from BBCP 2004 / `GF-62`, or Bugeaud–Evertse $(\log N)^{3/2}/(\log\log N)^{1/2}$ digit changes). Then the induced constraint on $C_b(x)$ is purely $\int \phi\, d\mu \ge 0$, which is **vacuous**. Formally, for every $\mu \in \mathcal{M}_\sigma(\Sigma_b)$ (including $\delta_{0^\infty} \in K_b$) and every $g(N) = o(N)$, there exists an irrational $x \in (0, 1)$ with $C_b(x) = \{\mu\}$ satisfying $\sum_{n < N} \mathbf{1}_{d_{n+1} \neq d_{n+2}} \ge g(N)$ for all sufficiently large $N$.

*Proof.* Starting from a realization $\omega_0$ of $\mu$ (Theorem A3.2), flip bits at a sparse set $S \subset \mathbb{N}$ of density $0$ whose counting function satisfies $2 |S \cap [0, N)| \ge g(N)$ and whose gaps tend to $\infty$ (for example, $S = \{k^2 : k \ge 2\}$ achieves $\ge \sqrt{N}$ transitions while $\tau_N \le 2/\sqrt{N} \to 0$, verified in §6 of the script). Each flip alters at most $L$ length-$L$ words, so $|\mu_N(x)([w]) - \mu_N(\omega_0)([w])| \le L |S \cap [0, N)| / N \to 0$, giving $C_b(x) = C_b(\omega_0) = \{\mu\}$. $\square$

**Theorem A6.2 (Non-Closed Constraints: Disjunctivity, $o(N)$ Collisions, and Mixed-Limit Nonnormality).**
1. *(Disjunctivity $D_{\mathrm{disj}}$)* The set of limit-measure sets $\{C_b(x) : x \text{ is base-}b\text{ disjunctive}\}$ contains every singleton $\{\mu\}$ ($\mu \in \mathcal{M}_\sigma(\Sigma_b)$), including $\{\delta_{0^\infty}\} \subset K_b$ (witnessed explicitly by $L_{\chi_4}(2)$ in `CC-48` and by padded concatenations of all finite words in §6 of the script). Hence disjunctivity imposes **zero** weak-*-closed constraints on $C_b(x)$.
2. *($o(N)$ collisions)* Collision lower bounds such as `GF-65`'s $\gg N/(\log N)^6$ for $E^*(4)$ or `GF-47`'s $o(N)$ fixed-distance collisions vanish in $\mu_N$ and impose zero weak-*-closed constraints.
3. *(Mixed-limit nonnormality $D^- = 0 < D^+$)* By Proposition A1.5, every weak-*-closed constraint $K \supseteq C_b(x)$ that excludes $\lambda_b$ forces $D^-(x; b) > 0$. Therefore weak-limit constraint synthesis on $C_b(x)$ can **never** certify nonnormality of any real with $D^-(x; b) = 0 < D^+(x; b)$ (such as resonant sums in `CR-04` or signed shells in `DS-01` where $\lambda_b \in C_b(x)$).

**Theorem A6.3 (Growing-Scale Marked States, Tightness, and Uniform Integrability Obstructions).**
Suppose an arithmetic expansion associates unbounded or scale-dependent marks $h_n \ge 0$ (such as carry depths $c_N$, divisor counts $\tau(n)$, $\sigma(n)$, or partition numbers $p(n)$ in `GF-17`, `GF-41`) with uniform finite average $\frac{1}{N} \sum_{n < N} h_n = 1$. Without a **uniform integrability** (tightness) bound
$$\lim_{M \to \infty} \sup_{N \ge 1} \frac{1}{N} \sum_{n < N} h_n \mathbf{1}_{h_n > M} = 0,$$
mass can escape to $+\infty$ along a density-zero set: placing mark $M_N \to \infty$ on $\lfloor N / M_N \rfloor$ positions and $0$ elsewhere keeps mean $1$ for every $N$ while the empirical distribution converges weakly to $\delta_0$ (verified in §6 of the script). Thus unbounded carry/divisor averages cannot be entered into $\mathcal{P}_b(L)$ without a separate certified tail-truncation bound (compare `CC-49`'s certified tail mean $\mu \in [2.076259, 2.076329]$ and `GF-41`'s overflow constant $\mu$). Similarly, growing-dimension Toeplitz determinants $\det G_{N, r(N)}(h)^{1/r(N)}$ (`GF-49`) depend sensitively on the growth schedule $r(N) \to \infty$ rather than on $C_b(x)$ at any fixed finite horizon $L$.

**Theorem A6.4 (Computability / Undecidability Incompleteness of Every R.E. Certificate Schema).**
Let $\mathcal{S}$ be any recursively enumerable schema of sound finite constraints and finite Farkas/SOS certificates on digit-oracle program codes $e \mapsto x_e$. By `AC-11` (`ComputableNormalityUndecidability.no_re_normality_recognizer_on_names`) and `GF-49` ($\{a_* = 1\}$ is $\Pi^0_3$-complete), the set of codes of base-2 normal numbers is not $\Sigma^0_1$ (not computably enumerable). Consequently, **no sound r.e. constraint-synthesis engine can ever be complete**: there necessarily exist computable base-2 normal real numbers whose normality cannot be certified by $\mathcal{S}$.

**Theorem A6.5 (Sharp Taxonomy: Finite-Certifiable vs. Non-Certifiable Arithmetic Information).**

| Arithmetic Information Class | Weak-*-Closed on $\mathcal{M}_\sigma(\Sigma_b)$? | Geometric Structure | Finite LP / Farkas / Exact SOS Certifiable? | Repository Examples & Governing Barriers |
| --- | --- | --- | --- | --- |
| Exact / bounded cylinder frequencies $f_w \in [a, b]$ | Yes | Linear half-spaces | **Yes (exact rational LP)** | `GF-03`, `GF-43`, `GF-74` ($E_2, E_2^2$), Thm A5.1 |
| Binary / base-$b$ digit-mass upper bounds (`GF-36`) | Yes | Linear half-space | **Yes (exact rational LP)** | `GF-36` ($E(2^k)$), `BA-18` (Senge–Straus non-dyadic wall) |
| Canonical NAF / signed-weight bounds (`GF-44`) | Yes (via $[3/16, 13/16)$ & $[3/8, 5/8)$) | Linear half-spaces | **Yes (exact rational LP)** | `GF-44` ($E_+(2^k)$), Thm A5.3, `BA-24` ($\bar{g}_3 = 1/4$ wall) |
| Finite-column carry conservation + certified tail overflow | Yes (once UI tail is bounded) | Linear half-spaces | **Yes (exact rational LP)** | `CC-49`, `GF-41`, `GF-51`, `BA-06` ($D_{\min} = 16$, $r_{\min} \ge 7$) |
| Rational-scaling coupling $q\{b^n y\} \equiv \{b^n x\} \pmod 1$ | Yes (on $G_{b,q}$ / $\mathbb{T}^2$) | Linear on $q$-state graph | **Yes (exact coupled LP)** | `GF-73`, Thm A4.2 & Thm A5.2, `BA-39` |
| Fixed-order Fourier / $2 \times 2$ Toeplitz Gram bounds | Yes | Convex quadratic / SDP | **Yes (exact rational LDLᵀ SOS)** | `GF-49` ($r = 2 \iff D^+ < 1$), Thm A3.3, `BA-28` |
| Growing-dimension Toeplitz $\det G_{N, r(N)}^{1/r(N)}$ | No fixed $L$; limit $a_*$ | Non-local in $L$ | **No** (schedule non-computable) | `GF-49`, `BA-27`, `BA-28` ($\Pi^0_3$-complete) |
| Sublinear transition / reset bounds ($O(\log N), O(\sqrt{N})$) | Vacuous ($\ge 0$) | Trivial | **No** (vanishes in $\mu_N$) | `GF-50`, `GF-55`, `GF-62`, `GF-72`, Thm A6.1, `BA-26` |
| Irrationality exponent $\mu(x) < \infty$ / bad approximability | Vacuous on $\mathcal{M}_\sigma(\Sigma_b)$ | Trivial | **No** (compatible with $K_2$ & $\lambda_2$) | `CC-50`, `GF-28`, `BA-07`, `BA-17` |
| Disjunctivity $D_{\mathrm{disj}}$ & $o(N)$ collision counts | **No** (dense open / $G_\delta$) | Non-closed | **No** ($L_{\chi_4}(2) \in D_{\mathrm{disj}} \cap K_2$) | `CC-48`, `GF-47`, `GF-52`, `GF-65`, Thm A6.2, `BA-25` |
| Unbounded non-UI carry / divisor means | **No** (mass escapes to $\infty$) | Non-tight | **No** (without certified UI tail) | `GF-08`, `GF-17`, `GF-41`, Thm A6.3, `BA-13`, `BA-22` |
| Persistent all-prime support & black-box digit-oracle codes | Vacuous / non-r.e. | Gauge-dependent / $\Pi^0_3$ | **No** (universal gauge & undecidable) | `AC-11`, `GF-59` (`EA-40`), Thm A6.4, `BA-02`, `BA-37` |

---

## 7. Verification Ledger, Evidence Boundaries & References

### 7.1 Exact verification ledger (`scripts/phase29_constraint_synthesis.py`)

Running `python -B scripts/phase29_constraint_synthesis.py` on Windows (Python standard library only, no WSL) exits with status `0`:

| Section | Scope | `[exact]` Assertions |
| --- | --- | --- |
| 0. AST zero-float audit | 14,307 AST nodes: 0 floats, 0 complex, 0 stray `/`, integer math/clock only | 1 |
| 1. Barrier atlas validation | 49 `BA-*` records vs `BARRIERS_SCHEMA.md`, 49 registry IDs, 37 `EA-*` IDs, benchmarks & paths | 2,199 |
| 2. A1 & A3 core engine | Markov extension ($L \to L+1 \to L+2$), single/multi-component Hierholzer, base-3 $B_{D^+=1}^{(3)} \subsetneq B_{\mathrm{trans}}^{(3)}$, $L=3$ adjacent-pair discrepancy, exact LDLᵀ SOS | 342 |
| 3. A4 coupled transducers | $G_{2,3}, G_{2,5}, G_{2,7}, G_{3,2}$ carry equations & automorphisms; 24-path $G_{2,3}$ audit & sharp LP bridge | 196 |
| 4. A5 solved controls | Stoneham $\alpha(2,3)$, $E(8)$, $E_2$, $E_2^2$, `GF-45` mixtures, $\mathrm{Bern}(1/3)$ / Markov, resets, `GF-44` NAF ($\bar{g}_3 = 1/4$, $E_+(8)$, $E_+(64)$) | 1,887 |
| 5. A5 combined theorems | Theorems A5.1, A5.2, A5.3 (separate countermodels, sharp minimizers, exact Farkas duals, Lean-ready integer potentials, finite-sample trajectories) & A5.4 zero-gain control | 3,350 |
| 6. A6 honest limits | Sublinear perturbation ($\sqrt{N}$ transitions with $\tau_N \le 2/\sqrt{N}$), non-UI mass escape, disjunctive $K_2$ prefix | 17 |
| **Total** | **Zero floats, zero failures** | **7,992** |

### 7.2 References

- Repository specifications & atlases: [`docs/research-objectives.md`](../../docs/research-objectives.md), [`docs/atlas/SCHEMA.md`](../../docs/atlas/SCHEMA.md), [`docs/atlas/expansions.toml`](../../docs/atlas/expansions.toml), [`docs/atlas/BARRIERS_SCHEMA.md`](../../docs/atlas/BARRIERS_SCHEMA.md), [`docs/atlas/barriers.toml`](../../docs/atlas/barriers.toml).
- Repository Lean 4 cores referenced in the Track D blueprint: [`NormalityChecker/Basic.lean`](../../NormalityChecker/Basic.lean), [`NormalityChecker/BinaryDiscrepancy.lean`](../../NormalityChecker/BinaryDiscrepancy.lean), [`NormalityChecker/HigherOrderTower.lean`](../../NormalityChecker/HigherOrderTower.lean), [`NormalityChecker/NafGeometricTransfer.lean`](../../NormalityChecker/NafGeometricTransfer.lean), [`NormalityChecker/DigitMassTransfer.lean`](../../NormalityChecker/DigitMassTransfer.lean), [`NormalityChecker/ToeplitzDeterminants.lean`](../../NormalityChecker/ToeplitzDeterminants.lean), [`NormalityChecker/HankelDeterminants.lean`](../../NormalityChecker/HankelDeterminants.lean), [`NormalityChecker/PellOstrowskiOrbit.lean`](../../NormalityChecker/PellOstrowskiOrbit.lean).
- External literature cited in the barrier atlas:
  - R. Isaac, *On the simple normality to base 2 of the square root of $s$, for $s$ not a perfect square*, `arXiv:math/0512404` (2005/2006).
  - R. Stephan, *Isaac's Condition (TU) is false*, `arXiv:2610.21899` [math.NT] (Oct 15, 2026, unrefereed preprint; external Lean 4 verification, not peer-reviewed).
  - H. G. Senge and E. G. Straus, *PV-numbers and sets of multiplicity*, Period. Math. Hungar. 3 (1973), 93–100; C. L. Stewart, *On the representation of an integer in two different bases*, J. Reine Angew. Math. 319 (1980), 63–72.
  - D. Ridout, *Rational approximations to algebraic numbers*, Mathematika 4 (1957), 125–131; P. Fatou, *Séries trigonométriques et séries de Taylor*, Acta Math. 30 (1906), 335–400.
  - J.-H. Evertse, *On sums of $S$-units and linear recurrences*, Compositio Math. 53 (1984), 225–244; C. L. Siegel, *Über die Classenzahl quadratischer Zahlkörper*, Acta Arith. 1 (1935), 83–86.
