# Independent Adversarial Mathematical and Code Review: Phase 95 Package F1 (`notes/phase95/Coupled/`)

- **Audited base commit:** `b54f1d26ea20f9839f13e6cbef5ae370c741a724` (`Prove joint slope entropy for floored parity drivers by moving a single flip`)
- **Audited files:** `notes/phase95/Coupled/README.md` (594 lines, 28,787 bytes), `notes/phase95/Coupled/verify.py` (317 lines, 11,195 bytes), `notes/phase95/Coupled/expected.txt` (111 lines, 5,029 bytes), `notes/phase95/Coupled/.gitattributes`
- **Cross-checked prerequisites:** `AGENTS.md`, `docs/phase95-dispatch.md` (§Common contract & §F1), `notes/phase94/Coupled/README.md` (`GF-681`), `reviews/phase94/F-review.md`, `notes/phase92/Partners/README.md` (`GF-659`), `notes/phase93/Coupled/README.md` (`GF-668`, `BA-362`)
- **Reviewer scope:** Fresh independent cross-family adversarial proof and code review of Codex-authored Package F1 (Gemini Neon, High). Every algebraic identity, measure-theoretic passage, ergodic argument, quantifier order, arithmetic criterion, and finite check was reconstructed from first principles and attacked for falsification independently of the package transcript.
- **Verdict:** **`ACCEPT WITH MINOR NOTES`**
- **Finding counts:** **0 Blocker / 0 Major / 3 Minor**

> **Standing Disclaimers.** Finite computations and replay scripts certify only the finite inputs actually evaluated; they never establish asymptotic limits, stationary cut laws, or benchmark status changes. Cross-model review is not independent human peer review. Evidence classes remain **`Paper proof`** for §§1–6 and **`Finite certificate`** for §7 (`verify.py`). No Lean 4 formalization is claimed in Package F1, and nothing in Package F1 makes any claim about the Collatz conjecture or individual positive-integer orbits.

---

## 1. Component Verdicts

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **Model & Inverse Transducer (§1)** | Forward-time inverse recurrence for $E^{(1)}, E^{(2)}$, $(T, R)$ elimination, division-by-2 precision budget, cosets, stationarity & quantifiers | **ACCEPT** | 0 | 0 | 0 |
| **Floors & Flip Domination (§2)** | Past-only transfer, explicit refutation of two-sided digit floor transfer, Borel flip involution $\psi_i$ & Radon–Nikodym ratio $[\gamma, \gamma^{-1}]$ | **ACCEPT** | 0 | 0 | 0 |
| **Return Bound & Moving Flip (§§3–4)** | $L_r \ge 2^{r/3}$ i.o., visit bound on invariant sets, moving-flip bit toggle, martingale change-of-law pullback, ergodic averaging contradiction | **ACCEPT** | 0 | 0 | 0 |
| **Product-Haar Law & Extensions (§5)** | Conditioning on $U_r^{(t)}$, $M_2$ mixing, $L^2$-projection proof for $M_1$, exact $2r - 4$ ($r \ge 3$), $(B, F) \perp (E, U_r)$, Haar intercepts, `GF-659` Lemma 2.6 | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 2 |
| **Carry Check & Replications (§6)** | $J = 2 J_E - J_F$ centering, exact $\|g_t\|_2^2 = \frac{1}{16}(5/8)^t$, `GF-681` §3 consistency check, fair & common-digit replications | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |
| **Finite Certificate (§7, `verify.py`)** | Exact zero-float integer/Fraction checks, certified outward-rounded $\ln/\log_2/H$ enclosures, dual $N = 16$ tables, isolated replay & corruptions | **ACCEPT** | 0 | 0 | 0 |
| **Total** | Phase 95 Package F1 (`notes/phase95/Coupled/`) | **ACCEPT WITH MINOR NOTES** | **0** | **0** | **3** |

No benchmark status, roster identity, or named-constant normality claim is altered by this package. All four files under `notes/phase95/Coupled/` are pure LF (0 CR bytes).

---

## 2. Hostile Mathematical Audit

### 2.1 Genuine Inverse Recurrence, Cosets, Stationarity, and Quantifiers (`README.md:9-120`)

- **Forward time and exact causal inverse (`README.md:32-52`):**
  - Reading LSB-first in increasing time from arbitrary incoming 2-adic state $S = (C_1, M_1, C_2, M_2) \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$ with odd multipliers $a, d$ and odd branch constants $c_1, c_2$, driving by $e = E_i = E^{(1)}_i$ defines $b = e \oplus (C_1 \bmod 2)$ and $f = b \oplus (C_2 \bmod 2)$, with $M'_1 = a^e M_1$, $2 C'_1 = a^e(C_1 + M_1 b) + c_1 e$, $M'_2 = d^f M_2$, $2 C'_2 = d^f(C_2 + M_2 b) + c_2 f$.
  - Parity verification: since $M_1, M_2$ are odd, $C_1 + M_1 b \equiv e \pmod 2$ and $C_2 + M_2 b \equiv f \pmod 2$, so both numerators are identically even for odd $a, d, c_1, c_2$. Time never reverses; $b$ is chosen from the current carry $C_1 \bmod 2$ including all prior updates, and induction yields exact length-$n$ causal prefix bijections $E^n \leftrightarrow B^n \leftrightarrow F^n$ for every incoming state.
  - Symmetrically, relabeling $(a, c_1, C_1, M_1) \leftrightarrow (d, c_2, C_2, M_2)$ covers the opposite parity driver $E^{(2)}$.
- **Itinerary maps and closed $(T, R)$ elimination (`README.md:54-74`):**
  - Undoing $w$ in reverse order from final value $0$ via $y \mapsto (2y - c_1 e) / a^e \pmod{2^{|w|}}$ defines compatible maps $q_1, q_2 : \{0, 1\}^{\mathbb{N}} \to \mathbb{Z}_2$ independent of the final value. Because $a, d$ are odd and each common prefix step multiplies differences by $2/a^e$ (or $2/d^f$), both $q_1$ and $q_2$ are exact $2$-adic isometries ($v_2(q_j(w') - q_j(w)) = \min\{k : w'_k \ne w_k\}$) and hence homeomorphic bijections $\{0, 1\}^{\mathbb{N}} \to \mathbb{Z}_2$.
  - Putting $R = M_2 / M_1 \in \mathbb{Z}_2^\times$ and $T = C_2 - R C_1 \in \mathbb{Z}_2$ eliminates $[B]$ cleanly: $q_2(F) = T + R q_1(E)$, $f = e \oplus (T \bmod 2)$, $R' = d^f a^{-e} R$, and
    ```math
    2 T' = 2(C'_2 - R' C'_1) = d^f(C_2 + M_2 b) + c_2 f - d^f a^{-e} R\bigl(a^e(C_1 + M_1 b) + c_1 e\bigr) = d^f T + c_2 f - R' c_1 e,
    ```
    where $d^f M_2 b - d^f R M_1 b = 0$ cancels identically and the right-hand side is identically even ($T + f - e \equiv 0 \pmod 2$).
- **Quantifier order, stationarity, and fixed cosets (`README.md:90-120`):**
  - Quantifiers are properly ordered: fix $0 < \alpha \le 1/2$ before $N$; allow arbitrary $N$-varying deterministic states $S_{0, N}$ (including $(0, 1, 0, 1)$) or random starts with the two-sided $\alpha$-floor imposed conditional on $S_{0, N}$; pad past $N$ by independent fair bits (which preserves the two-sided $\alpha$-floor at every position $i \ge 0$ and changes at most $k - 1$ cuts for a $k$-letter test); draw an independent uniform cut $\iota \sim \mathrm{Unif}\{0, \dots, N-1\}$; extract **any** subsequential weak limit $\nu$ in the compact product space. Telescoping gives stationarity with error $\le 2\|g\|_\infty / N$, and all growing-precision arguments ($r \to \infty$, $n \to \infty$) take place strictly inside one fixed limit $\nu$ (no $N \leftrightarrow r$ interchange).
  - For every odd integer $|a| \ge 3$, $h_a := v_2(a^2 - 1) \ge 3$ satisfies $v_2(a - 1) \le h_a - 1 < h_a$ (since $\gcd(a - 1, a + 1) = 2$), so $a \not\equiv 1 \pmod{2^{h_a}}$ and repeated squaring gives $\operatorname{ord}_{2^r}(a) = 2^{r - h_a + 1}$ for every $r \ge h_a$. Hence $\overline{\langle a \rangle} \subset \mathbb{Z}_2^\times$ is clopen of constant index $2^{h_a - 2}$, determined at precision $h_a$. Because the slope update never leaves the starting coset pair, conditioning a random-start weak limit on each clopen coset pair with positive limiting mass preserves stationarity and the conditional driver inequalities; mixtures over cosets retain the exact row independence law (since the conditional law of $(B, F)$ given $E$ is the same $4^{-k}$ on every coset) and the entropy lower bound by concavity.

### 2.2 Conditional Probability Floors, Moving Single-Bit Flip, and Relative Return Bounds (`README.md:122-336`)

- **No false upgrade from past-only to two-sided floors (`README.md:122-149`):**
  - Requiring $\Pr(E_i = b' \mid S_0, E_{-i}) \ge \alpha$ a.s. implies the past-only bound $\Pr(E_i = b' \mid S_0, E_{0:i}) \ge \alpha$ by averaging, which transfers across the causal bijection to both outputs $B$ and $F$ (giving $\ge \alpha^k$ on every next $k$-word and surviving passage to cut limits conditional on incoming $S$).
  - The README explicitly proves that the **two-sided** floor does **not** transfer to $B$: at $(0, 1, 0, 1)$ under i.i.d. $E \sim \mathrm{Ber}(1/4)$ for $(3, 1)$, the words $0^N$ and $10^{N-1}$ have parity weights $0$ and $\lceil N/2 \rceil$ (since $1 \mapsto 2 \mapsto 1 \mapsto \dots$), yielding
    ```math
    \Pr(B_0 = 1 \mid B_1 = \cdots = B_{N-1} = 0) = \frac{1}{1 + 3^{\lceil N/2 \rceil}} \longrightarrow 0,
    ```
    refuting every uniform positive two-sided floor on $B$ (and matching `1/6562` at $N = 16$) while remaining consistent with fair $B$ after random cutting (where $C_1$ is Haar-averaged).
- **Exact survival of the moving flip involution and Radon–Nikodym ratio (`README.md:151-173`):**
  - Fixing $i \ge 0$ and flipping $E_i$ while keeping the incoming cut state $S$ and all $E_j$ ($j \ne i$) fixed defines a continuous involution $\Phi_i$ on $\mathcal{S}$. On every cylinder $\{[S]_{2^L} = \bar{s}, E^m = u\}$ ($m > i$), conditioning on $(S_0, E_{0:\iota}, E_{\iota + j}\; (j \ne i, j < m))$ and averaging the two-sided $\alpha$-bound (with independent fair padding past $N$ contributing ratio $1 \in [\gamma, \gamma^{-1}]$) gives $\gamma \nu_N(C) \le \nu_N(\Phi_i^{-1}(C)) \le \gamma^{-1} \nu_N(C)$ ($\gamma = \alpha / (1 - \alpha)$). This passes to the weak limit $\nu$ on clopen cylinders and extends to all Borel sets by the $\pi$-$\lambda$ theorem.
  - Because $q_2(F^*) - q_2(F) = R(q_1(E^*) - q_1(E))$ eliminates $T$ and $q_2$ is a homeomorphic bijection, $\Phi_i$ descends equivariantly to the continuous involution $\psi_i(R, E, F) = (R, E^{\oplus i}, q_2^{-1}(q_2(F) + R(q_1(E^{\oplus i}) - q_1(E))))$ on the one-sided projection $(R, E, F)$, so $\mu^* = \psi_{i*} \mu = D_i \mu$ satisfies $D_i \in [\gamma, \gamma^{-1}]$ $\mu$-a.s. uniformly in $i$.
- **Relative-slope return bound and invariant-set entropy supply (`README.md:175-240`):**
  - Let $L_r := \min\{\max(x, y) : x, y \in \mathbb{Z}_{\ge 0},\; (x, y) \ne (0, 0),\; a^x \equiv d^y \pmod{2^r}\}$. Assuming $L_r < 2^{r/3}$ for all large $r$, eliminating $d$ between minimizers $v_r = (x_r, y_r)$ and $v_{r+1} = (x_{r+1}, y_{r+1})$ gives $\operatorname{ord}_{2^r}(a) \mid (x_r y_{r+1} - x_{r+1} y_r)$ with $|\det| \le L_r L_{r+1} < 2^{(2r+1)/3} < 2^{r - h_a + 1}$ for $r > 3 h_a - 2$ (and even $2 L_r L_{r+1} < 2^{r - h_a + 1}$ for $r > 3 h_a + 1$). Thus all large $v_r$ lie on one primitive ray $(u, v) \in \mathbb{Z}_{\ge 0}^2 \setminus \{(0, 0)\}$. Setting $z = a^u / d^v \in \mathbb{Q} \cap \mathbb{Z}_2^\times$, multiplicative independence ($|a|^x \ne |d|^y$ for $x, y \ge 1$) together with $|a|, |d| \ge 3$ forces $z \ne \pm 1$. By lifting the exponent (since $v_2(z^2 - 1) \ge 3$), $v_2(z^k - 1)$ equals $v_2(z - 1)$ for odd $k$ and $v_2(z^2 - 1) + v_2(k) - 1$ for even $k$, forcing $k_r \ge 2^{r - v_2(z^2 - 1) + 1} > 2^{r/3}$ for large $r$ — contradiction. Hence $L_r \ge 2^{r/3}$ for infinitely many $r$.
  - Between any two visits to a fixed residue $R_r = s$ within $L_r$ consecutive steps where the earlier visit has $E = 1$, the elapsed counts $(x, y)$ satisfy $1 \le x < L_r$, $0 \le y < L_r$, and $d^y a^{-x} \equiv 1 \pmod{2^r}$, impossible. Stationarity and the cut-limit driver floor $\Pr(E_0 = 1 \mid R_r = s) \ge \alpha$ give $\alpha \Pr(R_r = s) \le \Pr(R_r = s, E_0 = 1) \le 1/L_r$. On any event $A$ of mass $\beta > 0$, $\Pr_A(R_r = s) \le \Pr(R_r = s) / \beta \le 1/(\alpha \beta L_r)$ gives $H_A(R_r) \ge \log_2(\alpha \beta L_r)$ with **no** assumption that the $\alpha$-floor survives conditioning on $A$.
  - On any $S$-invariant positive-mass event $A$ in the two-sided stationary extension, the `GF-659` Proposition 2.4 monotonicity argument for $a_t(V) = H_A(P_t \mid P^t, V)$ gives $I_A(V; P^n) \le H_A(P^n) - n h_A(P) = o_A(n)$ and $I_A(V; P_t, \dots, P_{t+l-1} \mid P^t) \to 0$ uniformly in finite slope projections $V$. By the chain rule on $R_r = (1, K_1, \dots, K_{r-1})$, $\sum_{n=1}^{r-1} H_A(K_n \mid P^n, R_n) \ge H_A(R_r \mid P^r) \ge \log_2(\alpha \beta L_r) - o_A(r)$, precluding $H_A(K_n \mid P^n, R_n) \to 0$.
- **Moving flip, toggle identity, Radon–Nikodym pullback, and ergodic averaging (`README.md:242-336`):**
  - Fixing $l \ge 1, i \ge 0$, setting $t = n + i$, $K = K_n$, $Y = (-1)^{F_t}$, $\mathcal{D} = (P^t, E_t, \dots, E_{t+l-1})$, $\mathcal{G} = (\mathcal{D}, R_n)$, $\mathcal{H}_n = (P^n, R_n)$: the chain rule on $I(R_{n+1}; P_t, \dots, P_{t+l-1} \mid P^t) \to 0$ yields both $I(R_n; Y \mid \mathcal{D}) \to 0$ and $I(K; Y \mid \mathcal{G}) \to 0$, while $I(R_{n+1}; P_n, \dots, P_{n+i+l-1} \mid P^n) \to 0$ yields $I(K; \mathcal{G} \mid \mathcal{H}_n) \to 0$. Pinsker's inequality turns all three into vanishing $L^1$ prediction changes, including $\|\mathrm{Cov}_\mu(K, Y \mid \mathcal{G})\|_{L^1(\mu)} \to 0$.
  - Because $v_2(q_1(E^{\oplus i}) - q_1(E)) = i$ and $i < t = n + i$, $R \cdot \Delta q_1 \equiv R_n \Delta q_1 + 2^t K_n \pmod{2^{t+1}}$ (using oddness of $u = 2^{-i} \Delta q_1$). Since $E^{t+1}$ is $\mathcal{G}$-measurable ($l \ge 1$), $\psi_i$ maps $\mathcal{G}$ onto itself as an involution ($\psi_i^{-1}(\mathcal{G}) = \mathcal{G}$) and by the isometry property of $q_2$ and $q_2^{-1}$, $F^*_t = s_{\mathcal{G}} \oplus F_t \oplus K_n$, i.e. $Y^* = \sigma (-1)^K Y$ with $\mathcal{G}$-measurable sign $\sigma \in \{\pm 1\}$.
  - Because the fields $\mathcal{G}_n$ increase and generate the Borel $\sigma$-field of $(R, E, F)$, Lévy's upward martingale theorem gives $\|D_i - \bar{D}_n\|_{L^1(\mu)} \to 0$ ($\bar{D}_n = \mathbb{E}_\mu[D_i \mid \mathcal{G}_n] \ge \gamma$). By the abstract Bayes formula, for $|Z| \le 1$, $\|\mathbb{E}_{\mu^*}[Z \mid \mathcal{G}_n] - \mathbb{E}_\mu[Z \mid \mathcal{G}_n]\|_{L^1(\mu)} \le \gamma^{-1} \|D_i - \bar{D}_n\|_{L^1(\mu)} \to 0$. Applied to $K, Y, KY$, this passes vanishing covariance from $\mu$ to $\mu^*$, and pulling back by $\psi_i$ (using $\psi_i^{-1}(\mathcal{G}_n) = \mathcal{G}_n$, $K \circ \psi_i = K$, $Y \circ \psi_i = Y^*$) yields $\|\mathrm{Cov}_\mu(K, Y^* \mid \mathcal{G}_n)\|_{L^1(\mu)} = \|\mathrm{Cov}_{\mu^*}(K, Y \mid \mathcal{G}_n)\|_{L^1(\mu^*)} \to 0$ with **zero** ergodic-component assumption on $\psi_i$.
  - Algebraically, $|\mathrm{Cov}(K, Y \mid \mathcal{G})| = q(1 - q)|m_1 - m_0|$ and $|\mathrm{Cov}(K, Y^* \mid \mathcal{G})| = q(1 - q)|m_1 + m_0|$ force $\mathbb{E}[q(1 - q)|\mathbb{E}[Y \mid \mathcal{G}]|] \to 0$, hence $\mathbb{E}[w_n |\mathbb{E}[Y \mid \mathcal{D}]|] \to 0$ with $w_n = \min(q_n, 1 - q_n)$. Passing to the two-sided extension gives $\mathbb{E}[w_n (b_l \circ S^{n+i})] \to 0$ for each fixed $i$, and von Neumann's mean ergodic theorem + shift-invariance of $\bar{b}_l$ gives $\mathbb{E}[w_n \bar{b}_l] \to 0$. On $A = \{\bar{b}_l \ge \delta\}$ of mass $\beta > 0$, the unconditional Bayes predictor $\hat{K}_n = \mathbf{1}_{\{q_n \ge 1/2\}}$ has restricted error $\Pr_A(K_n \ne \hat{K}_n) \le \Pr_A(w_n > \eta) + \eta / \beta \to 0$, forcing $H_A(K_n \mid P^n, R_n) \to 0$ by Fano's inequality — contradicting §3. Letting $l \to \infty$ proves $\mathbb{E}[(-1)^{F_0} \mid (P_j)_{j < 0}, (E_j)_{j \ge 0}] = 0$ a.s. Every step is airtight.

### 2.3 Product-Haar Stationary Cut Limit, Exact $2r - 4$ Entropy, and Joint Independence (`README.md:338-397`)

- **Adding $U_r$ and fairness of $F$ (`README.md:340-347`):** Applying §3's fixed-block bound to $V = U_r$ gives $I(U_r; Y \mid \mathcal{D}) \to 0$, hence $\mathbb{E}[w_n |\mathbb{E}[Y \mid \mathcal{D}, U_r^{(t)}]|] \to 0$ (as $U_r^{(t)} \leftrightarrow U_r$ given $P^t$). Repeating the two-sided shift/ergodic contradiction for $b_{l, r}$ gives $\mathbb{E}[(-1)^{F_0} \mid (P_j)_{j < 0}, (E_j)_{j \ge 0}, U_r^{(0)}] = 0$ a.s. (see Minor 1). Since $(E^j, F^j)$ interconverts $U_r^{(j)}$ and $U_r^{(0)}$, the chain rule across consecutive times proves $F \sim \mathrm{Ber}(1/2)^{\mathbb{N}}$ independent of $(E, U_r)$ for every $r$.
- **Second slope $M_2$ Haar independent of $(M_1, E)$ (`README.md:349-357`):** Advancing $m$ steps multiplies $M_2$ by $d^J$ with $J \sim \mathrm{Bin}(m, 1/2)$ given $(E, U_r)$, while $(M_1^{(m)}, \mathsf{s}^m E)$ is measurable in $(E, U_r)$. Every nontrivial cycle character acquires factor $((1 + \zeta)/2)^m \to 0$, proving $M_2$ is Haar on its fixed coset independent of $(M_1, E)$.
- **First slope $M_1$ Haar independent of $E$ even under dependent floored laws (`README.md:359-380`):** Writing $M_1 \equiv m_1 a^X \pmod{2^r}$, for any nontrivial root $\zeta \ne 1$ of the cycle order $o_1$, $g(E) := \mathbb{E}[\zeta^X \mid E]$ satisfies $g(\mathsf{s} E) = \mathbb{E}[\zeta^{E_0} g(E) \mid \mathsf{s} E]$. Equal $L^2$ norms ($\|g(\mathsf{s} E)\|_2 = \|g(E)\|_2 = \|\zeta^{E_0} g(E)\|_2$) force the orthogonal projection to be an identity $g(\mathsf{s} E) = \zeta^{E_0} g(E)$ a.s. Iterating $i + 1$ times on $E$ and (by $\mu_E$-domination) on $E^{\oplus i}$, whose tails after $i$ coincide, gives $|g(E^{\oplus i}) - g(E)| = |1 - \zeta|\,|g(E)|$ a.s. Approximating $g$ in $L^1(\mu_E)$ by finite-prefix functions and using the $i$-uniform density bound $\le \gamma^{-1}$ sends the left-hand side to $0$ in $L^1$ as $i \to \infty$, forcing $g = 0$. Finite Fourier inversion yields product Haar slopes $(M_1, M_2)$ independent of $E$ on fixed starting cosets, with exact entropy
  ```math
  H(U_r) = \log_2(\operatorname{ord}_{2^r}(a)) + \log_2(\operatorname{ord}_{2^r}(d)) = 2r - h_a - h_d + 2 \qquad (r \ge \max(h_a, h_d)),
  ```
  which is **exact $2r - 4$ bits for $(3, 1), (5, 1)$ at every $r \ge 3$** ($h_3 = h_5 = 3$).
- **Both remaining rows $(B, F)$ fair independent of $(E, M_1, M_2)$ and Haar intercepts (`README.md:382-397`):** Applying `GF-659` Proposition 2.4(3) and Lemma 2.5 in the parity direction $E$ (with the $U_s$-conditioned subadditivity argument converting initial slopes to split slopes) forces $H(B^r, F^r \mid E^r, U_s) = 2r$ for every $r, s \ge 1$. Taking $r \to \infty$ and marginalizing proves $(B, F) \sim \mathrm{Ber}(1/2)^{\mathbb{N}} \otimes \mathrm{Ber}(1/2)^{\mathbb{N}}$ independent of $(E, M_1, M_2)$ — hence on fixed starting cosets $(M_1, M_2)$ is product Haar independent of all three future rows $(E, B, F)$. Solving $C_1 \equiv q_1(E^r) - M_1[B^r]$ and $C_2 \equiv q_2(F^r) - M_2[B^r] \pmod{2^r}$ successively using independent uniform $(B^r, F^r)$ conditional on $(M_1, M_2, E)$ yields independent additive Haar intercepts $(C_1, C_2)$ independent of $(M_1, M_2, E)$.

### 2.4 General Arithmetic Criterion, `GF-659` Lemma 2.6, Carry Consistency Check, and Scope (`README.md:399-524`)

- **General sufficient criterion (`README.md:399-411`):** Audited every step of §§1–5 for hidden $(3, 5)$-specific dependencies. None exist: the proof requires only odd branch constants $c_1, c_2$, odd integer multipliers $|a|, |d| \ge 3$, and $\limsup_r r^{-1} \log_2 L_r > 0$. By §3, multiplicative independence of $|a|, |d|$ (no positive integer powers with $|a|^u = |d|^v$) implies $L_r \ge 2^{r/3}$ infinitely often and is therefore a rigorous sufficient arithmetic test. Dependent powers (e.g., $a = 3, d = -3$ or $a = 3, d = 9$, where $L_r \le 2$ for all $r$) are honestly left outside the claim, with identical maps/states noted as a counterexample to full $2r$ entropy.
- **Finite-horizon exponential concentration (`README.md:413-428`):** Because Theorem F1 establishes cut rigidity across all incoming states $S_0 \in (\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$ for both parity directions $E^{(1)}, E^{(2)}$ and past-conditioning of a subblock preserves the two-sided $\alpha$-floor by averaging, `GF-659` Lemma 2.6 applies directly, giving uniform $e^{-bN}$ concentration for complete overlapping window frequencies of $(B, F)$ and $(E, B, F)$. Scope boundaries are stated cleanly: no efficient onset, no endpoint convergence rate, and zero claim for individual positive-integer Collatz orbits or the Collatz conjecture.
- **Relative carry correction and replications (`README.md:430-524`):**
  - At $p = 1/4$ on $E$, $\mathbb{E}[e - f] = -1/4 \ne 0$ precludes any $L^1$ stationary coboundary, whereas $J = 2 J_E - J_F$ (invertible torus shear $(X_1, 2 X_1 - X_2)$, determinant $-1$) has zero stationary mean.
  - Because $\overline{\langle 3, 5 \rangle} = \mathbb{Z}_2^\times$ is all odd units, the exact relative $L^2$ norm $\|g_t\|_2^2 = \frac{1}{16}(5/8)^t$ holds for all $t \ge 0$ without threshold shift (see Minor 3), Haar $(T, R)$ is preserved by each fixed driver letter $e$, and $\chi = -\sum_{t \ge 0} g_t$ satisfies the exact Poisson identity $\chi(T, R) = \mathbb{E}[2e - f + \chi(T', R') \mid T, R]$.
  - Every constant in the `GF-681` §3 consistency check ($\mathbb{E}_0 J = n/2$, good-set threshold $n^2/32$, truncation $|D| \le 4n$, $\|D_{\mathrm{tr}}\|_{2,0} \ge n/4$, $\Pr_0(J_E > 0, |D| \le 4n) \ge 1 - 2^{-n} - 1/64$, word factor $2^{-n}$, convolution range $[-6n, 6n]^2$, $\sum p_g^2 = O(4^n n^5 / M^2)$) was re-derived and checks out cleanly. The fair (`GF-668`) and common-digit (`GF-681`) replications match prior phases accurately.

### 2.5 Finite Residue Distributions, Division-by-2 Precision Tracking, and Markov Closure (`README.md:76-88, 526-594`)

- **Division-by-2 precision loss and non-closure (`README.md:76-88, 540-544`):** Both $(T, R) \bmod 2^r$ and $(C_1, M_1, C_2, M_2) \bmod 2^r$ fail to form autonomous Markov updates because division by $2$ consumes one bit per step. The explicit counterexample $C_2 = 0$ vs $C_2 = 2^r$ (equivalently $T = 0$ vs $T = 2^r$ with $R = 1, e = 0$) gives identical mod-$2^r$ inputs and mod-$2^r$ outputs separated by $2^{r-1} \not\equiv 0 \pmod{2^r}$ for every $r \ge 1$. Advancing $n$ steps while retaining $l$ bits requires and is exactly determined by $l + n$ bits of precision.
- **Exact stationary candidate transport (`README.md:551-560`, `verify.py:180-198`):** For the stationary candidate (Haar intercepts + uniform product slope cycles), one-step transport factors cleanly into (i) a mod-4 carry bijection sending uniform $(C_1, C_2) \bmod 4$ to uniform (other two output bits, $C'_1 \bmod 2, C'_2 \bmod 2$) for every fixed driver, letter, and odd $(M_1, M_2) \bmod 4$ (higher bits transform affinely by odd multipliers $a^e, d^f$, preserving uniformity with one lost top bit), and (ii) a bijection of the product slope cycles per parity pair $(e, f)$. The README explicitly notes that this verifies the stationary projection equations while identification with the actual cut limit rests on the paper proof.
- **Finite-horizon $N = 16$ tables and plateau interpretation (`README.md:561-594`, `verify.py:246-312`):** Dual independent exact-integer computations (direct digit enumeration vs full driver-tree traversal in `B, E, F`) match before reduction with no truncated carry recycling. At fixed $N$, the count pairs $(a, b) \in \{0, \dots, N\}^2$ permit at most $(N + 1)^2$ atoms at any precision $r$ (stabilizing at 170 cut atoms and 194 endpoint atoms for $r \ge 6$ at $N = 16$), honestly explaining why a fixed-$N$ finite plateau cannot refute the $N \to \infty$ cut limit.

---

## 3. Code Audit, Isolated Replay, Corruption Tests, and Independent Checks

### 3.1 Isolated Verifier Replay and Static Purity Audit (`notes/phase95/Coupled/verify.py`)

Executed in a clean isolated scratch directory containing only `verify.py` (no `expected.txt` present) under Python `3.13.13`:

- **`python -I -B verify.py`:** exit code `0`, `stderr` = `0` bytes, `stdout` = `5,029` bytes (0 CR bytes), byte-identical to `notes/phase95/Coupled/expected.txt`.
  - `SHA-256(stdout)       = 80f9e1d006a887655b5fb17c08789adc36de356600a85a69bce8f66dde5debd6`
  - `SHA-256(expected.txt) = 80f9e1d006a887655b5fb17c08789adc36de356600a85a69bce8f66dde5debd6`
- **`python -I -B -O verify.py`:** exit code `0`, `stderr` = `0` bytes, `stdout` = `5,029` bytes (0 CR bytes), byte-identical to `expected.txt` (same SHA-256 `80f9e1d006a887655b5fb17c08789adc36de356600a85a69bce8f66dde5debd6`).
- **`python -I -B verify.py --tables`:** exit code `0`, `stderr` = `0` bytes, `stdout` = `306,016` bytes; independently recomputed `mass_sha256` over all emitted `mass` lines for every $r = 1, \dots, 10$ (counts `[8, 16, 32, 128, 512, 1456, 1456, 1456, 1456, 1456]`): all 10 digests match `expected.txt` identically. Bad CLI arguments (`--bogus`) exit nonzero (`1`).
- **Static AST & line-ending audit:**
  - `assert` statements: `0`
  - `float` / `complex` literals: `0`
  - `/` (`ast.Div`) operators: `0` (exclusively integer `//` and exact `fractions.Fraction`)
  - References to `float`, `complex`, `open`, `eval`, `exec`, `math`: `0`
  - Imports: stdlib only (`collections`, `fractions`, `functools`, `hashlib`, `itertools`, `sys`)
  - CR (`0x0d`) bytes in `README.md`, `verify.py`, `expected.txt`: `0` in all three files
- **Certified outward-rounded entropy arithmetic (`verify.py:206-243`):** Independently audited every floor/ceiling rounding direction in `ln_scaled`, `log_bounds`, and `entropy`. With $z = (x - y)/(x + y) \in [0, 1/3]$, 24 floor-rounded terms lose $< 24$ units of $2^{-60}$, `check(9*u < 8*49*v, "log tail")` certifies the tail $< 1$ unit (actual tail at $m = 2$ is $< 2^{-18}$ units), so `[total, total + 25]` strictly brackets $2^{60} \ln(x/y)$, outward division by `[LN2_LOW, LN2_HIGH]` strictly brackets $2^{60} \log_2(x)$, and `entropy` strictly brackets $10^9 H$ within width $\le 2$.

### 3.2 Deliberate Corruption and Negative-Control Tests (under `python -I -B -O`)

In addition to the script's built-in `reject(...)` negative controls (14 rejections of the two-sided $1/4$ floor for $N = 3..16$ and 10 rejections of the lost-bit mod-$2^r$ closure for $r = 1..10$), 10 external mutations were run in isolated temp directories under `python -I -B -O`; all 10 exited with code `1`:

1. `drift_bug` (perturb origin 2-step drift): `ValueError: digit drift`
2. `two_sided_threshold` (shift rejection threshold `n >= 3` to `n >= 2`): `ValueError: accepted two-sided`
3. `flip_toggle_bug` (drop `k` from `(k ^ bit) << t`): `ValueError: flip toggle`
4. `carry_norm_bug` (`Q(1, 16) -> Q(1, 8)`): `ValueError: carry norm`
5. `carry_rec_bug` (`3*prev -> 2*prev`): `ValueError: carry recursion`
6. `orders_bug` (`1 << (2*r-4) -> 1 << (2*r-3)`): `ValueError: orders`
7. `log_tail_bug` (`range(24) -> range(10)`): `ValueError: log tail`
8. `driver_law_bug` (`mass*(3-2*bit) -> mass*(3-bit)`): `ValueError: driver law`
9. `entropy_width_bug` (`total+25 -> total+250000000000`): `ValueError: entropy width`
10. `relative_div_bug` (`+1` to numerator `u`): `ValueError: relative division`

### 3.3 Independent Exact Small-$r$ Markov Uniqueness and $L_r$ Checks

Independent scratch scripts (outside the repository) verified:

1. **Exact Haar-refreshed Markov chains for biased $p = 1/4$ parity drivers $E^{(1)}$ and $E^{(2)}$** on $(C_1 \bmod 2^l, X_1 \bmod 2^{r-2}, C_2 \bmod 2^l, X_2 \bmod 2^{r-2})$ (refreshing top intercept bits uniformly in $\{0, 1\}^2$ at each step):
   - Both $E^{(1)}$-driven and $E^{(2)}$-driven chains at $(r = 3, l = 1)$ (16 states, 8 self-loops), $(r = 3, l = 2)$ (64 states, 8 self-loops), and $(r = 4, l = 1)$ (64 states, 32 self-loops) are **irreducible, aperiodic, and uniquely stationary at the uniform distribution**, with exact slope entropy $H(U_3) = 2$ and $H(U_4) = 4$ bits ($= 2r - 4$).
2. **Independent $L_r(a, d)$ computation for $r = 1, \dots, 14$:**
   - $(3, 5)$: `[1, 1, 2, 2, 4, 6, 6, 6, 12, 22, 22, 44, 82, 82]` (exact match to `expected.txt` for $r = 1..10$).
   - Multiplicatively independent examples $(3, -5)$, $(3, 7)$, $(5, 7)$: grow to `41`, `80`, `66` by $r = 14$.
   - Multiplicatively dependent controls $(3, -3)$ and $(3, 9)$: plateau identically at `2` for all $r \ge 4$, confirming necessity of excluding equal positive absolute powers in §3's criterion.

---

## 4. Findings Ledger

**Summary:** **0 Blocker / 0 Major / 3 Minor.**

### Blocker Findings (0)

None.

### Major Findings (0)

None.

### Minor Findings (3)

1. **`notes/phase95/Coupled/README.md:340-347` (Minor — compressed justification for adjoining $U_r^{(t)}$ in §5):**
   - *Issue:* Lines 340–343 state that the current slope pair $U_r^{(t)}$ may be included in the conditioning for $F_0$ in §4 because it is interconvertible with the initial pair $U_r$ given $P^t$ and "The fixed-block information estimate in §3 makes the extra prediction cost tend to zero, exactly as for $R_n$." A careful reader might momentarily wonder whether $U_r$ must be pushed through the flip involution $\psi_i$ in §4 (where $\mathcal{G}$ only carries $R_n$). In fact it does not: one first obtains $\mathbb{E}[w_n |\mathbb{E}[Y \mid \mathcal{D}]|] \to 0$ from §4 as written, and then applies §3 with $V = U_r$ to get $I(U_r; Y \mid \mathcal{D}) \to 0$ and hence $\mathbb{E}|\mathbb{E}[Y \mid \mathcal{D}, U_r^{(t)}] - \mathbb{E}[Y \mid \mathcal{D}]| \to 0$ directly before shifting in the two-sided extension of the full state-row process $(S_j, E_j, B_j, F_j)_{j \in \mathbb{Z}}$.
   - *Impact:* None on mathematical validity; the deduction is completely sound.
   - *Resolution note:* Optional 1–2 sentence clarification if incorporated into a future manuscript.

2. **`notes/phase95/Coupled/README.md:4, 311, 382` (Minor — local symbol reuse and branch-base provenance note):**
   - *Issue:* (a) The symbol $S$ denotes the incoming state $(C_1, M_1, C_2, M_2)$ in §1 (line 34) and is reassigned to the time shift in §4 (line 311, explicitly announced: "let $S$ now denote the time shift"); similarly $W = (E, B, F)$ in §5 (line 382) denotes the full triple rather than the two-output pair of `GF-659` Lemma 2.5 (also explicitly defined inline). (b) Line 4 records `Base 76e855a872779cce7d218b7ae7ef26040db4c1df` (an ancestor commit on the branch where Package F1's builder worktree branched), whereas the reviewed package commit `b54f1d26ea20f9839f13e6cbef5ae370c741a724` sits atop `761a4d58...`.
   - *Impact:* Zero impact on mathematical or computational correctness; both notation shifts are locally unambiguous.
   - *Resolution note:* No edit needed; use distinct shift/triple symbols (e.g., $\mathsf{T}$ and $P_{\mathrm{all}}$) if expanded into a longer paper.

3. **`notes/phase95/Coupled/README.md:443-466` (Minor — scope remark on the zero-shift norm $\|g_t\|_2^2 = \frac{1}{16}(5/8)^t$ in §6):**
   - *Issue:* Section 6 derives the exact unshifted norm $\|g_t\|_2^2 = \frac{1}{16}(5/8)^t$ for all $t \ge 0$ using that $R$ is uniform on **all** odd 2-adic units $\mathbb{Z}_2^\times$ (which lines 445–447 explicitly establish for the main pair $(3, 5)$ since $\overline{\langle 3, 5 \rangle} = \mathbb{Z}_2^\times$). For a general multiplicatively independent pair $(a, d)$ whose subgroup $\overline{\langle a, d \rangle} \subsetneq \mathbb{Z}_2^\times$ has index $> 1$, the analogous relative carry bound would carry an initial precision shift $(t - h_{a, d})_+$ analogous to the single-partner shift on lines 515–518.
   - *Impact:* Zero impact on correctness, since §6 is explicitly scoped to the main $(3, 5)$ pair at $p = 1/4$ and is a post-hoc consistency check independent of the main proof in §§3–5.
   - *Resolution note:* No edit required; keep the $\overline{\langle 3, 5 \rangle} = \mathbb{Z}_2^\times$ hypothesis explicit if §6 is ever generalized.
