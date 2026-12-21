# Phase 83 · Wave 1 · Package F2: Prime-pool entropy and dyadic-frequency progression

*Research and proof note for Phase 83, Wave 1, Package F2 ([dispatch](../../../docs/phase83-dispatch.md#f--consolidate-the-arithmetic-frontiers), [Phase 82 baseline `GF-607`](../../phase82/Primes/README.md), [barrier `BA-328`](../../../docs/barriers.md#ba-328), [Phase 82 reviews `E-review.md`](../../../reviews/phase82/E-review.md) and [`E-recheck-1.md`](../../../reviews/phase82/E-recheck-1.md), [Phase 81 baseline `GF-600`](../../phase81/Primes/README.md), [Phase 80 baseline `GF-595`](../../phase80/Primes/README.md), [finite Lean core](../../../NormalityChecker/Phase80PrimeOrder.lean)). Cross-model review is internal and is not independent human peer review. Finite CRT witnesses, abelian-coset Parseval tables, coupled partial-pool factorizations, and shift-averaged Fourier enclosures below certify finite instances only and never serve as asymptotic evidence ([evidence rules](../../../docs/research-objectives.md#evidence-labels)). Zero benchmark statuses change.*

**Companion verification files in this folder:**
- [`.gitattributes`](.gitattributes) — LF enforcement for all files in `notes/phase83/Primes/` (`14` bytes, LF, SHA-256 `a79691a93b46e49ce460c26ef22afcc03d6eca1e63bf2edbc20e96159510f6c9`).
- [`inputs.json`](inputs.json) — deterministic finite integer verification parameters (`1385` bytes, LF, SHA-256 `e9897aec8fe909d5bcda0039b689b9d4539b8747bc8be886d06cf4d92a7ef6cc`).
- [`check_prime_crt_dyadic_progression.py`](check_prime_crt_dyadic_progression.py) — pure Python standard-library exact `int` and `fractions.Fraction` checker (`0` `assert` statements, `0` floating-point literals, `0` `float(...)` calls, `0` `ast.Div` `/` operations, `0` CR bytes; separated `upper_lhs <= lower_rhs` interval bounds throughout; executes byte-identically under `python3 -I -B` and `python3 -I -B -O`; `56196` bytes, `1313` lines, LF, SHA-256 `1be62f67f9e38c6ec89f98eed1aa969e1684a743b4054d48847f3efce7cbbcdc`).
- [`expected_output.txt`](expected_output.txt) — byte-for-byte reference output (`1681` bytes, LF, SHA-256 `5fc10146fd67e292cd009c2213519ce352a9ee8eb69e1ad675d948bd40403844`).

---

## Summary of definitions, quantifier order, discriminating-test outcomes, and claim ledger

Fix construction radix $b = 2$ and prefix fraction $\alpha = 1/2$. Throughout, $\log$ denotes the natural logarithm, $\{t\} := t - \lfloor t \rfloor \in [0, 1)$, $\|t\|_{\mathbb{T}} := \min(\{t\}, 1 - \{t\}) \in [0, 1/2]$, $e(t) := \exp(2 \pi i t)$, $\mathbb{T} := \mathbb{R}/\mathbb{Z}$ with Haar measure $\lambda_{\mathbb{T}}$, $T_2(x) := \{2 x\}$ on $[0, 1)$, and $\Sigma_2 := \{0, 1\}$. Partition the rational primes $\mathbb{P} = \{2, 3, 5, \dots\}$ into binary length classes ($k_2(n) := 1 + \lfloor \log_2 n \rfloor$):
$$
\mathcal{P}_k(2) := \bigl\{p \in \mathbb{P} : 2^{k - 1} \le p < 2^k\bigr\}, \qquad m_k := \bigl|\mathcal{P}_k(2)\bigr|, \qquad M_K := \sum_{k = 1}^{K} m_k = \pi(2^K - 1) \quad (\mathcal{P}_1(2) = \emptyset,\ M_0 = M_1 = 0).
$$
For $k \ge 2$, put $s_k := \lfloor k / 2 \rfloor \ge 1$, $y_k := 2^{k - s_k} = 2^{\lceil k / 2 \rceil}$, and $Q_k := 2^{s_k - 1}$ ($Q_k y_k = 2^{k - 1}$), partitioning $\mathcal{P}_k(2)$ into consecutive $\lfloor k / 2 \rfloor$-prefix pools
$$
\mathcal{U}_k^{1/2}(2) := \bigl[2^{s_k - 1},\, 2^{s_k}\bigr) \cap \mathbb{Z}, \qquad
\mathcal{P}_{k, u} := \mathcal{P}_k(2) \cap \bigl[u \, y_k,\; (u + 1) \, y_k\bigr), \qquad
m_{k, u} := \bigl|\mathcal{P}_{k, u}\bigr|,
$$
with odd pool denominator $D_{k, u} := \prod_{p \in \mathcal{P}_{k, u},\, p \ne 2} p$ and full class odd denominator $D_k := \prod_{u \in \mathcal{U}_k^{1/2}(2)} D_{k, u} = \prod_{p \in \mathcal{P}_k(2),\, p \ne 2} p$. Equip $\Omega_{1/2} := \prod_{k = 2}^{\infty} \prod_{u \in \mathcal{U}_k^{1/2}(2)} \mathfrak{S}(\mathcal{P}_{k, u})$ with the product uniform measure $\mathbb{P}_{1/2} := \bigotimes_{k = 2}^{\infty} \bigotimes_{u \in \mathcal{U}_k^{1/2}(2)} \mathrm{Unif}(\mathfrak{S}(\mathcal{P}_{k, u}))$ in increasing lexicographical order of $(k, u)$. Each $\boldsymbol{\sigma} \in \Omega_{1/2}$ induces an enumeration $(p_j(\boldsymbol{\sigma}))_{j \ge 1}$ of $\mathbb{P}$ with deterministic slot lengths $k_j = k_2(p_j)$, cumulative bit offsets $S_j := \sum_{i = 1}^{j} k_i$ ($S_0 := 0$), continuing reciprocal-prime sum $U_2(\boldsymbol{\sigma}) := \sum_{j = 1}^{\infty} 2^{-S_{j - 1}} \frac{2^{k_j - 1}}{p_j(\boldsymbol{\sigma})}$, coupled slot incoming offsets $\Phi_{j - 1}(\boldsymbol{\sigma}) := \{2^{S_{j - 1}} \alpha_{j - 1}(\boldsymbol{\sigma})\}$ ($\Phi_0 := 0$, obeying $\Phi_j = \{2^{k_j}(\Phi_{j - 1} + 2^{k_j - 1}/p_j)\}$), and pool outgoing Fourier kernel (`GF-607` Lemma 1.1):
$$
\Phi_{\mathrm{end}(k, u)} = \bigl\{2^{m_{k, u} k} \Phi_{\mathrm{start}(k, u)} + Z_{k, u}(\sigma_{k, u})\bigr\}, \qquad
Z_{k, u}(\sigma) := \sum_{t = 1}^{m_{k, u}} \frac{2^{(m_{k, u} - t + 2) k - 1}}{\sigma(t)}, \qquad
\Psi_{k, u}(h) := \frac{1}{m_{k, u}!} \sum_{\sigma \in \mathfrak{S}(\mathcal{P}_{k, u})} e\bigl(h \, Z_{k, u}(\sigma)\bigr).
$$

### Outcomes of the three Phase 83 F2 discriminating tests

1. **Discriminating Test 1 — Simultaneous Chinese Remainder Theorem (CRT) adversarial test of arbitrary coprime frequencies (`Paper proof` / `Obstruction`):**
   - `GF-607` proved $|\Psi_{k, u}(h)| \le \mathcal{B}_{k, u}^{\mathrm{pair}}(h) \le 1 - \frac{1}{484}(m_{k, u}/y_k)^2 \le 1 - c_1/k^2$ for $k \ge 1024$ across $1 \le |h| \le 2^{\lfloor k/4 \rfloor}$ on every large pool $u \in \mathcal{L}_k(\tau_k^{(0)})$ ($\tau_k^{(0)} = \frac{y_k}{6 k}$, $|\mathcal{L}_k(\tau_k^{(0)})|/Q_k > 1/35$), and asked in [`notes/phase82/Primes/README.md` §5](../../phase82/Primes/README.md#5-strongest-adversarial-objection-and-next-decisive-test) whether anti-concentration of $p \mapsto \{\xi g_k(p)\}$ ($g_k(p) := \frac{2^{2k - 1}(2^k - 1)}{p}$) establishes **Hypothesis $(\mathrm{UDG}_A)$** ($|\Psi_{k, u}(\xi)| \le 1 - c_*/k^A$ for all $\gcd(\xi, D_{k, u}) = 1$).
   - **We prove an explicit simultaneous CRT obstruction against `GF-607`'s single-pair mechanism, against every $O(k / \log k)$-slot marginal contraction, and against small/moderate-pool $(\mathrm{UDG}_A)$:**
     - *(Single-pair CRT collapse across the entire class $\mathcal{P}_k(2)$)*: For every $k \ge 3$, an explicit **odd** CRT integer $\xi_k^{(1)} \in [1, 2 D_k)$ with **$\gcd(\xi_k^{(1)}, 2 D_k) = 1$** (simultaneously coprime to $2$ and to $D_{k, u}$ for **every** pool $u \in \mathcal{U}_k^{1/2}(2)$) aligns $\{\xi_k^{(1)} g_k(p)\} \in \{0, 1/p\} \subset [0, 2^{-(k - 1)})$ for all $p \in \mathcal{P}_k(2)$, forcing $|\zeta_{k, u}(\xi_k^{(1)})| \ge 1 - \frac{\pi^2}{2} 4^{-(k - 1)}$ and `GF-607`'s single-pair upper bound $\mathcal{B}_{k, u}^{\mathrm{pair}}(\xi_k^{(1)}) \ge 1 - \frac{\pi^2}{2} 4^{-(k - 1)}$ on **every** nonsingleton pool $u \in \mathcal{U}_k^{1/2}(2)$ simultaneously (including **every** large pool $u \in \mathcal{L}_k(\tau_k^{(0)})$).
     - *(Multi-slot Dirichlet–CRT collapse up to $r \asymp k / \log k$)*: Factoring out the permutation-invariant phase $\sum_{p \in \mathcal{P}_{k, u}} x_p$, $|\Psi_{k, u}(\xi)|$ depends only on $(m - 1)$-dimensional difference vectors in $\mathbb{T}^{m - 1}$. For every $k \ge 3$ and $2 \le r \le k$, Dirichlet pigeonhole on $[0, 1)^{r - 1}$ plus CRT yields one **odd** integer $\xi_k^{(r)} \in [1, 2 D_k)$ with $\gcd(\xi_k^{(r)}, 2 D_k) = 1$ forcing the conditioned last-$r$-slot marginal modulus on **every** pool $u \in \mathcal{U}_k^{1/2}(2)$ with $m_{k, u} \ge r$ to satisfy $|\Psi_{k, u}^{[r]}(\xi_k^{(r)})| > 1 - \frac{2 \pi^2 (r - 1)^2}{\lfloor 2^{(k - 1)/(r - 1)} \rfloor^2}$, and forcing the **true full pool kernel** $|\Psi_{k, u}(\xi_k^{(r)})|$ to exceed the same bound on **every** pool with $2 \le m_{k, u} \le r$ (witnessed on the largest pool of class $6$, $m_{6, 5} = 3$, by $|\Psi_{6, 5}(\xi)| \in [0.995433, 0.995434]$, and the largest pool of class $8$, $m_{8, 14} = 4$, by $|\Psi_{8, 14}(\xi)| \in [0.980622, 0.980623]$). Taking $r_A(k) = 1 + \lfloor \frac{k - 1}{(A/2 + 2)\log_2 k} \rfloor$ beats $1 - c_*/k^A$ for every $A, c_* > 0$, ruling out any $O(k / \log k)$-slot proof of $(\mathrm{UDG}_A)$.
     - *(Complementary $(\mathbb{Z}/2\mathbb{Z})^{\lfloor m/2 \rfloor}$-coset permanent bound & two-sided Parseval rarity)*: Partitioning $\mathcal{P}_{k, u}$ into $s = \lfloor m_{k, u}/2 \rfloor$ disjoint adjacent pairs proves strict non-collision on every $(\mathbb{Z}/2\mathbb{Z})^s$-coset and upgrades `GF-607` Lemma 1.1(2)'s one-sided floor $\ge 1/m!$ to the **two-sided Parseval bracket** $\frac{1}{m_{k, u}!} \le \frac{1}{D_{k, u}} \sum_{h = 0}^{D_{k, u} - 1} |\Psi_{k, u}(h)|^2 \le 2^{-\lfloor m_{k, u}/2 \rfloor}$ (and $\le 2^{-\sum_{i = 1}^R \lfloor m_{k, v_i}/2 \rfloor}$ across $R$ pools on the CRT torus $\mathbb{Z}/D^*\mathbb{Z}$). Whether the full $m_{k, u}!$-permanent $|\Psi_{k, u}(\xi)|$ on large pools $u \in \mathcal{L}_k(\tau_k^{(0)})$ ($m_{k, u} \ge \frac{2^{\lceil k/2 \rceil}}{6 k} \gg k$, where $s \asymp \frac{\sqrt{p}}{\log p}$ exceeds the $k$-bit per-prime CRT freedom) obeys pointwise $(\mathrm{UDG}_A)$ lies at the $\sqrt{p}$ incomplete-progression barrier and remains **`Open`**.

2. **Discriminating Test 2 — Coupled shift-averaged dyadic-frequency progression in eq. (2.17), partial-pool retention, and three-level digit/entropy bridges (`Paper proof` + `Conditional` implications):**
   - Retaining **all coupled incoming and outgoing offsets** across completed classes, earlier pools of the active class, **partial active pools**, unfinished slots, and class boundaries (never decoupling offsets as in Control A2), we establish:
     - *(Exact global coupled correlation identity & un-dilated active-pool swap)*: For every shift $t$ and lag $d \ge 1$ with $T_{\mathrm{end}(\kappa, v)} \le t$, $\Phi_{\mathrm{end}(\kappa, v)}$ enters $z_{t + d} \overline{z_t}$ with exact global exponent $h(2^d - 1) 2^{t - T_{\mathrm{end}(\kappa, v)}}$ (even across class boundaries and inside partial pools), giving $\mathbb{E}_{\mathbb{P}_{1/2}}[z_{t + d} \overline{z_t}] = \mathcal{K}_{t, d}^{\mathrm{act}}(h) \prod_{(\kappa, v) < (k(t), u(t))} \Psi_{\kappa, v}(h(2^d - 1) 2^{t - T_{\mathrm{end}(\kappa, v)}})$. Inside any active pool $(k, u)$ (including partial pools) at draw $q(t) \ge 3$, swapping $(\pi_{q(t) - 2}, \pi_{q(t) - 1})$ leaves $\Phi_{\mathrm{start}(k, u)}$ coupled and produces the **un-dilated** Theorem 1.3 difference $h(2^d - 1) 2^{r(t)}(g_k(\pi_{q(t) - 2}) - g_k(\pi_{q(t) - 1}))$ (contracting unconditionally by $\le 1 - c_1/k^2$ on large pools when $|h|(2^d - 1) 2^{r(t)} \le 2^{\lfloor k/4 \rfloor}$, while deeper intra-pool pairs jump by $2^{2k} > p$ back into the modular regime).
     - *(Unconditional $(2\kappa - 1)$-shift binary-doubling escape bound on eq. (2.17) & single-pair persistence sharpness)*: Even when an adversary chooses $q$ by simultaneous CRT across all pools of class $\kappa = k - 1$, binary doubling along $A \in \{A_0, \dots, A_0 + 2\kappa - 2\}$ forces $\sum_{A = A_0}^{A_0 + 2\kappa - 2} (1 - |\Psi_{\kappa, v}(q \cdot 2^{A + E_v})|) \ge 1 - \frac{1}{\sqrt{2}} > \frac{29}{100}$ on **every** pool $v$ with $m_{\kappa, v} \ge 2$ and $\gcd(q, D_{\kappa, v}) = 1$, proving $\mathcal{A}_\kappa(q; L) := \frac{1}{L} \sum_{A = 0}^{L - 1} \prod_{v \in \mathcal{U}_\kappa^{1/2}(2)} |\Psi_{\kappa, v}(q \cdot 2^{A + E_v})| \le 1 - \frac{\lfloor L/(2\kappa - 1)\rfloor}{L}(1 - e^{-(1 - 1/\sqrt{2}) R})$ unconditionally for every $L \ge 1$. Conversely, under simultaneous CRT alignment $q_\kappa^{\mathrm{pair\text{-}adv}}$, the single-pair product bound $\prod_{v \in \mathcal{U}_\kappa^{1/2}(2)} \mathcal{B}_{\kappa, v}^{\mathrm{pair}}(q_\kappa^{\mathrm{pair\text{-}adv}} 2^{A + E_v})$ stays $\ge 1 - 16 \pi^2 2^{-\kappa/4}$ across all $0 \le A \le \lfloor \frac{9}{8}\kappa \rfloor$ (when $2^\kappa - 1 \notin \mathbb{P}$), proving that single-pair bounds cannot give $o(1)$ decay on a $(2\kappa - 1)$-window.
     - *(Rational-shift invariance, Kolmogorov $0$–$1$ tail constancy of $\dim_{\mathrm{FS}} / \mathrm{Dim}_{\mathrm{FS}}$, Fejér–Parseval Rényi-$2$ bridge, and three strictly distinct coupled observable implications)*: We prove inline that $\dim_{\mathrm{FS}}(x + r; g) = \dim_{\mathrm{FS}}(x; g)$ and $\mathrm{Dim}_{\mathrm{FS}}(x + r; g) = \mathrm{Dim}_{\mathrm{FS}}(x; g)$ for all $x \in \mathbb{R} \setminus \mathbb{Q}$, $r \in \mathbb{Q}$, and $g \ge 2$, whence $\dim_{\mathrm{FS}}(U_2; 2)$ and $\mathrm{Dim}_{\mathrm{FS}}(U_2; 2)$ are $\mathbb{P}_{1/2}$-a.s. deterministic constants in $[1/2, 1]$; we prove a new **Fejér–Parseval Rényi-$2$ word-collision inequality** $\sum_{w \in \Sigma_2^L} f_N(x; w)^2 \le \frac{\pi^4}{16 \cdot 2^L}(1 + 4 \sum_{h = 1}^{2^L - 1} (1 - \frac{h}{2^L})^2 |\mathcal{W}_N(h; x)|^2)$; and we replace $(\mathrm{UDG}_A)$ by three strictly ordered, CRT-spike-tolerant coupled shift-averaged hypotheses on macroscopic shift lengths $\lfloor 2^k / k^5 \rfloor \le L \le k m_k$ (absorbing shorter partial-pool/partial-class cuts via $L_{K, N}/N \le 12/K^5 = O((\log N)^{-5})$):
       - **Level I (`Fixed-bandwidth` $(\mathrm{SAD}_{H_0})$, testing only $1 \le h \le H_0$):** implies $\mathbb{P}_{1/2}$-a.s. $D^+(U_2; 2) \le \frac{\sqrt{2}}{\sqrt{H_0 + 1}}$ ($\le \frac{\sqrt{2}}{3} < \frac{1}{2} < 1$ and $\underline{f}(U_2; 0), \underline{f}(U_2; 1) \ge \frac{1}{2} - \frac{\sqrt{2}}{3} > \frac{1}{35}$ at $H_0 = 8$), while **provably not implying** simple normality, disjunctivity, $\dim_{\mathrm{FS}} > 0$, or full normality (separated by the explicit irrational $11$-torsion concatenation real $x_{\mathrm{alt}} \in (0, 1) \setminus \mathbb{Q}$ having $\mathcal{W}_N(h; x_{\mathrm{alt}}) \to 0$ for all $1 \le |h| \le 10$, $D(x_{\mathrm{alt}}; 2) = \frac{1}{11} < \frac{\sqrt{2}}{3}$, $f_N(x_{\mathrm{alt}}; 1) \to \frac{5}{11} \ne \frac{1}{2}$, and $\dim_{\mathrm{FS}} = \mathrm{Dim}_{\mathrm{FS}} = 0$);
       - **Level II (`Cesàro scale-by-scale` $(\mathrm{SAD}_{\mathrm{Ces}}(\beta))$, $\beta \in (1/2, 1]$):** implies $\mathbb{P}_{1/2}$-a.s. $\mathrm{Dim}_{\mathrm{FS}}(U_2; 2) \ge \beta > 1/2$ via Fatou + Kolmogorov $0$–$1$ (and $\dim_{\mathrm{FS}}(U_2; 2) \ge \beta > 1/2$ under $\limsup_N$ Cesàro $\ell^2$ mode decay) **without** requiring individual modes $\mathcal{W}_N(1) \to 0$ or simple normality;
       - **Level III (`All-mode` $(\mathrm{SAD}_{\mathrm{all}})$, strictly weaker than $(\mathrm{UDG}_A)$):** implies $\mathbb{P}_{1/2}$-a.s. **full base-$2$ normality** ($D_N(U_2; 2) \to 0$ across all cuts $N$, including partial pools and partial classes) and $\dim_{\mathrm{FS}}(U_2; 2) = \mathrm{Dim}_{\mathrm{FS}}(U_2; 2) = 1$.

3. **Discriminating Test 3 — Strict three-way distinction:**
   - All results strictly separate (i) **$\mathbb{P}_{1/2}$-typical half-prefix pool permutations** $U_2(\boldsymbol{\sigma})$, (ii) **deterministic increasing prime order** $U_2^{\mathrm{nat}}$ ($\alpha = 1$, a $\mathbb{P}_{1/2}$-null singleton where irrationality, $D^+ < 1$, $\dim_{\mathrm{FS}} > 0$, and normality remain `Open`), and (iii) the **Copeland–Erdős prime decimal** ([`BC-48`](../../../docs/constants/bc-48.md), $0.235711131719\ldots_{10}$, proved base-$10$ normal by Copeland & Erdős 1946 with open transcendence and open base-$2$ normality; noting that [`BC-27`](../../../docs/constants/bc-27.md) in the fixed 50-constant roster is Euler's pentagonal product $E_2$).

### Claim-by-claim ledger

| ID | Claim | Verdict & evidence label | Exact domain & quantifier order | External inputs |
| --- | --- | --- | --- | --- |
| **F2-83-1** | **Simultaneous odd-CRT single-pair and multi-slot Dirichlet–CRT obstruction:** For every $k \ge 3$, an explicit odd integer $\xi_k^{(1)} \in [1, 2 D_k)$ with $\gcd(\xi_k^{(1)}, 2 D_k) = 1$ forces $\{\xi_k^{(1)} g_k(p)\} \in \{0, 1/p\} \subset [0, 2^{-(k - 1)})$ ($\forall p \in \mathcal{P}_k(2)$) and $\mathcal{B}_{k, u}^{\mathrm{pair}}(\xi_k^{(1)}) \ge 1 - \frac{\pi^2}{2} 4^{-(k - 1)}$ simultaneously on all $u \in \mathcal{U}_k^{1/2}(2)$ with $m_{k, u} \ge 2$ (including all $u \in \mathcal{L}_k(\tau_k^{(0)})$); and for every $2 \le r \le k$, Dirichlet pigeonhole + CRT constructs an odd $\xi_k^{(r)} \in [1, 2 D_k)$ with $\gcd(\xi_k^{(r)}, 2 D_k) = 1$ forcing conditioned $r$-slot modulus $|\Psi_{k, u}^{[r]}(\xi_k^{(r)})| > 1 - \frac{2 \pi^2 (r - 1)^2}{\lfloor 2^{(k - 1)/(r - 1)} \rfloor^2}$ ($\forall m_{k, u} \ge r$) and full-pool modulus $|\Psi_{k, u}(\xi_k^{(r)})| > 1 - \frac{2 \pi^2 (m_{k, u} - 1)^2}{\lfloor 2^{(k - 1)/(r - 1)} \rfloor^2}$ ($\forall 2 \le m_{k, u} \le r$), obstructing every $O(k / \log k)$-slot marginal contraction proof of $(\mathrm{UDG}_A)$ (Theorem 1.1). | `Paper proof` (`Obstruction` to single-pair / $O(k/\log k)$-slot marginal contraction and small-pool $(\mathrm{UDG}_A)$; full-permanent $(\mathrm{UDG}_A)$ on $\mathcal{L}_k(\tau_k^{(0)})$ remains `Open`) | $\forall k \in \mathbb{Z}_{\ge 3},\ \exists \xi_k^{(1)} \in [1, 2 D_k)$ odd, $\gcd(\xi_k^{(1)}, 2 D_k) = 1,\ \forall u \in \mathcal{U}_k^{1/2}(2)$ with $m_{k, u} \ge 2$; $\forall k \ge 3,\ \forall 2 \le r \le k,\ \exists \xi_k^{(r)} \in [1, 2 D_k)$ odd, $\gcd(\xi_k^{(r)}, 2 D_k) = 1,\ \forall u \in \mathcal{U}_k^{1/2}(2)$ | None |
| **F2-83-2** | **Abelian $(\mathbb{Z}/2\mathbb{Z})^{\lfloor m/2 \rfloor}$-coset permanent bound and two-sided CRT Parseval rarity bracket:** For every $k \ge 3$, $u \in \mathcal{U}_k^{1/2}(2)$ ($m := m_{k, u} \ge 0$, $s := \lfloor m / 2 \rfloor$), and $\xi \in \mathbb{Z}$, $|\Psi_{k, u}(\xi)| \le \mathbb{E}_{\sigma}[\prod_{\ell = 1}^s |\cos(\pi 2^{2(\ell - 1) k}(2^k - 1)(x_{\sigma(m - 2\ell + 1)} - x_{\sigma(m - 2\ell + 2)}))|]$, every $(\mathbb{Z}/2\mathbb{Z})^s$-coset has $2^s$ distinct $\{Z_{k, u}\}$ atoms, $\frac{1}{m!} \le \frac{1}{D_{k, u}} \sum_{h = 0}^{D_{k, u} - 1} |\Psi_{k, u}(h)|^2 \le 2^{-s}$, and across any $R$ distinct pools $v_1, \dots, v_R \in \mathcal{U}_k^{1/2}(2)$ ($D^* := \prod_{i = 1}^R D_{k, v_i}$), $\frac{1}{D^*} \sum_{\xi = 0}^{D^* - 1} \prod_{i = 1}^R |\Psi_{k, v_i}(\xi 2^{E_{v_i}})|^2 \le 2^{-\sum_{i = 1}^R \lfloor m_{k, v_i}/2 \rfloor}$ (Proposition 1.2). | `Paper proof` | $\forall k \in \mathbb{Z}_{\ge 3},\ \forall u \in \mathcal{U}_k^{1/2}(2),\ \forall \xi \in \mathbb{Z}$; $\forall R \ge 1$ distinct pools $v_1, \dots, v_R \in \mathcal{U}_k^{1/2}(2)$ | None |
| **F2-83-3** | **Exact coupled all-pool / partial-pool correlation factorization and un-dilated active-pool swap contraction:** Retaining all coupled incoming/outgoing offsets across partial pools, unfinished slots, and class boundaries, $\mathbb{E}_{\mathbb{P}_{1/2}}[z_{t + d} \overline{z_t}] = \mathcal{K}_{t, d}^{\mathrm{act}}(h) \prod_{(\kappa, v) < (k(t), u(t))} \Psi_{\kappa, v}(h(2^d - 1) 2^{t - T_{\mathrm{end}(\kappa, v)}})$ with exact global exponent $t - T_{\mathrm{end}(\kappa, v)}$; when $t, t + d$ lie in pool $(k, u)$ at draw $q(t) \ge 3$, swapping $(\pi_{q(t) - 2}, \pi_{q(t) - 1})$ preserves $\Phi_{\mathrm{start}(k, u)}$ and gives un-dilated phase difference $h(2^d - 1) 2^{r(t)}(g_k(\pi_{q(t) - 2}) - g_k(\pi_{q(t) - 1}))$, yielding $|\mathcal{K}_{t, d}^{\mathrm{act}}(h)| \le 1 - \frac{1}{484}(m_{k, u}/y_k)^2 \le 1 - c_1/k^2$ for $k \ge 1024, u \in \mathcal{L}_k(\tau_k^{(0)}), 1 \le |h|(2^d - 1) 2^{r(t)} \le 2^{\lfloor k/4 \rfloor}$ (Proposition 2.1). | `Paper proof` | $\forall h \in \mathbb{Z} \setminus \{0\},\ \forall d \in \mathbb{Z}_{\ge 1},\ \forall t \in \mathbb{N}$; active contraction $\forall k \ge 1024,\ \forall u \in \mathcal{L}_k(\tau_k^{(0)})$ with $q(t) \ge 3$ and $1 \le |h|(2^d - 1) 2^{r(t)} \le 2^{\lfloor k/4 \rfloor}$ | `GF-607` Theorem 1.3 (`External input`: Montgomery–Vaughan 1973 Thm. 2 eq. (1.10)) for $c_1 = 1/17424$ only |
| **F2-83-4** | **Unconditional $(2\kappa - 1)$-shift binary-doubling escape bound on eq. (2.17) and single-pair CRT persistence sharpness:** For every $\kappa \ge 3$, $q \in \mathbb{Z}_{\ge 1}$, $A_0 \in \mathbb{N}$, and $v \in \mathcal{V}_\kappa(q) := \{v \in \mathcal{U}_\kappa^{1/2}(2) : m_{\kappa, v} \ge 2 \land \gcd(q, D_{\kappa, v}) = 1\}$ ($R := |\mathcal{V}_\kappa(q)|$), $\sum_{A = A_0}^{A_0 + 2\kappa - 2} (1 - |\Psi_{\kappa, v}(q 2^{A + E_v})|) \ge 1 - \frac{1}{\sqrt{2}} > \frac{29}{100}$ and $\mathcal{A}_\kappa(q; L) \le 1 - \frac{\lfloor L/(2\kappa - 1)\rfloor}{L}(1 - e^{-(1 - 1/\sqrt{2}) R})$ for all $L \ge 1$; conversely, whenever $2^\kappa - 1 \notin \mathbb{P}$ ($\kappa \ge 8$), simultaneous CRT $q_\kappa^{\mathrm{pair\text{-}adv}}$ forces $\prod_{v \in \mathcal{U}_\kappa^{1/2}(2)} \mathcal{B}_{\kappa, v}^{\mathrm{pair}}(q_\kappa^{\mathrm{pair\text{-}adv}} 2^{A + E_v}) \ge 1 - 16 \pi^2 2^{-\kappa/4}$ for all $0 \le A \le \lfloor \frac{9}{8}\kappa \rfloor$ (Theorem 2.2). | `Paper proof` | $\forall \kappa \in \mathbb{Z}_{\ge 3},\ \forall q \in \mathbb{Z}_{\ge 1},\ \forall A_0 \in \mathbb{N},\ \forall L \in \mathbb{Z}_{\ge 1}$; sharpness $\forall \kappa \ge 8$ with $2^\kappa - 1 \notin \mathbb{P},\ \forall 0 \le A \le \lfloor 9\kappa / 8 \rfloor$ | None |
| **F2-83-5** | **Rational-shift invariance & Kolmogorov $0$–$1$ tail constancy of $\dim_{\mathrm{FS}} / \mathrm{Dim}_{\mathrm{FS}}$, Fejér–Parseval Rényi-$2$ collision bridge, and three-level coupled shift-averaged observable implications:** (i) $\dim_{\mathrm{FS}}(x + r; g) = \dim_{\mathrm{FS}}(x; g)$ and $\mathrm{Dim}_{\mathrm{FS}}(x + r; g) = \mathrm{Dim}_{\mathrm{FS}}(x; g)$ ($\forall x \in \mathbb{R} \setminus \mathbb{Q}, r \in \mathbb{Q}, g \ge 2$), making $\dim_{\mathrm{FS}}(U_b; g)$ and $\mathrm{Dim}_{\mathrm{FS}}(U_b; g)$ $\mathbb{P}_\alpha$-a.s. deterministic constants; (ii) $\sum_{w \in \Sigma_2^L} f_N(x; w)^2 \le \frac{\pi^4}{16 \cdot 2^L}(1 + 4 \sum_{h = 1}^{2^L - 1} (1 - \frac{h}{2^L})^2 |\mathcal{W}_N(h; x)|^2)$; (iii) all-cut partial-pool second-moment bridge proving $(\mathrm{SAD}_{H_0}) \implies D^+(U_2; 2) \le \frac{\sqrt{2}}{\sqrt{H_0 + 1}}$ ($\le \frac{\sqrt{2}}{3} < \frac{1}{2}$ and positive digit densities at $H_0 = 8$, strictly separated from normality and $\dim_{\mathrm{FS}} > 0$ by irrational $x_{\mathrm{alt}}$), $(\mathrm{SAD}_{\mathrm{Ces}}(\beta)) \implies \mathrm{Dim}_{\mathrm{FS}}(U_2; 2) \ge \beta > 1/2$ a.s., and $(\mathrm{SAD}_{\mathrm{all}}) \implies$ $\mathbb{P}_{1/2}$-a.s. base-$2$ normality and $\dim_{\mathrm{FS}}(U_2; 2) = 1$, with $(\mathrm{UDG}_A) \implies (\mathrm{SAD}_{\mathrm{all}})$ strict against $O(2^k/k^8)$ CRT spikes (Lemma 3.1, Proposition 3.2, Theorem 3.3). | `Paper proof` (unconditional proof of invariance, Kolmogorov $0$–$1$ constancy, Rényi-$2$ bridge, $x_{\mathrm{alt}}$ separation, and all three coupled implications); `Conditional` conclusions under $(\mathrm{SAD}_{H_0})$, $(\mathrm{SAD}_{\mathrm{Ces}}(\beta))$, $(\mathrm{SAD}_{\mathrm{all}})$, whose unconditional verification remains `Open` | $\forall x \in \mathbb{R} \setminus \mathbb{Q},\ \forall r \in \mathbb{Q},\ \forall g \ge 2$ (Lemma 3.1); $\forall L \ge 1,\ \forall N \ge 1$ (Prop. 3.2); $\forall H_0 \ge 1$, $\forall \beta \in (1/2, 1]$ across all cuts $N \to \infty$ including partial pools (Theorem 3.3) | `GF-600` Thm. 2.2(2) ($U_2 \notin \mathbb{Q}$ a.s.) & Thm. 3.1(2) (tail error); `GF-607` Prop. 1.2(1) & Thm. 2.3(1–2); BHV (2005) / Case–Lutz (`arXiv:2109.14574v1`, Thm. 4.9) for $\dim_{\mathrm{FS}} = \underline{h}_{\mathrm{blk}}, \mathrm{Dim}_{\mathrm{FS}} = \overline{h}_{\mathrm{blk}}$ |
| **F2-83-6** | **Three-way separation ($\mathbb{P}_{1/2}$-typical $U_2(\boldsymbol{\sigma})$ vs. deterministic increasing order $U_2^{\mathrm{nat}}$ vs. Copeland–Erdős decimal `BC-48` and Euler product `BC-27`) and exact verification suite:** Zero transfer without proof from $\mathbb{P}_{1/2}$-a.s. laws to $U_2^{\mathrm{nat}}$ (`Open`) or `BC-48` (base-$10$ normal by Copeland–Erdős 1946; base-$2$ normality and transcendence `Open`); 6-section zero-float, zero-assert, zero-`Div` checker [`check_prime_crt_dyadic_progression.py`](check_prime_crt_dyadic_progression.py) replayed byte-identically on Hail (§§4–5). | `Paper proof` (scope separation); `Finite certificate` (Checks 1–6); `Open` ($U_2^{\mathrm{nat}}$ and unconditional $\dim_{\mathrm{FS}}(U_2; 2) > 1/2$) | Exact finite instances in [`inputs.json`](inputs.json) across Checks 1–6 | Copeland & Erdős (1946) cited only for benchmark separation of `BC-48` |

---

## 1. Simultaneous CRT adversarial frequency obstruction and abelian-coset Parseval rarity (F2-83-1, F2-83-2)

### 1.1 Simultaneous odd-CRT collapse of single-pair and $O(k / \log k)$-slot marginal contractions

Recall from `GF-607` Theorem 1.3(1) (`notes/phase82/Primes/README.md` eq. (1.9)) that for every $k \ge 3$, every pool $u \in \mathcal{U}_k^{1/2}(2)$ with $m := m_{k, u} \ge 2$, and every frequency $\xi \in \mathbb{Z}$, setting $N_k := 2^{2k - 1}(2^k - 1)$ and $g_k(p) := \frac{N_k}{p}$ gives the single-pair (last-pair transposition) upper bound
$$
\bigl|\Psi_{k, u}(\xi)\bigr|
\;\le\; \mathcal{B}_{k, u}^{\mathrm{pair}}(\xi) := \frac{1}{m(m - 1)} \sum_{\substack{p, q \in \mathcal{P}_{k, u} \\ p \ne q}} \Bigl|\cos\Bigl(\pi \, \xi \, \bigl(g_k(p) - g_k(q)\bigr)\Bigr)\Bigr|
\;\le\; \frac{3}{4} + \frac{1}{4} \bigl|\zeta_{k, u}(\xi)\bigr|^2, \qquad
\zeta_{k, u}(\xi) := \frac{1}{m} \sum_{p \in \mathcal{P}_{k, u}} e\bigl(\xi \, g_k(p)\bigr). \tag{1.1}
$$
More generally, for any $2 \le r \le m$ and any $(m - r)$-tuple $\mathbf{p}_{\le m - r} = (\pi_1, \dots, \pi_{m - r})$ of distinct primes in $\mathcal{P}_{k, u}$ with remaining $r$-element subset $S := \mathcal{P}_{k, u} \setminus \{\pi_1, \dots, \pi_{m - r}\}$, define the conditioned last-$r$-slot marginal modulus
$$
\bigl|\Psi_{k, u}^{[r]}(\xi;\, S)\bigr|
:= \left| \frac{1}{r!} \sum_{\tau \in \mathfrak{S}(S)} e\!\left(\xi \sum_{j = 0}^{r - 1} \frac{2^{(j + 2) k - 1}}{\tau(r - j)}\right) \right|, \qquad
\bigl|\Psi_{k, u}^{[r]}(\xi)\bigr| := \min_{\substack{S \subseteq \mathcal{P}_{k, u} \\ |S| = r}} \bigl|\Psi_{k, u}^{[r]}(\xi;\, S)\bigr|, \tag{1.2}
$$
so $|\Psi_{k, u}(\xi)| \le \mathbb{E}_S\bigl[|\Psi_{k, u}^{[r]}(\xi; S)|\bigr]$ when $m \ge r$ (recovering $\mathcal{B}_{k, u}^{\mathrm{pair}}(\xi)$ at $r = 2$), while **$|\Psi_{k, u}^{[m]}(\xi)| = |\Psi_{k, u}(\xi)|$ identically** whenever $m = r$.

#### Theorem 1.1 (Simultaneous odd-CRT obstruction to single-pair, $O(k / \log k)$-slot marginal, and small-pool arbitrary-coprime spectral gaps)
*Evidence label: `Paper proof` (`Obstruction`, elementary modular arithmetic and Dirichlet pigeonhole, zero external inputs; verified across $18$ pools in $5 \le k \le 8$, $373$ primes in $6 \le k \le 12$, and explicit full-pool witnesses $(6, 5), (7, 4), (8, 14)$ in Check 1 of [`check_prime_crt_dyadic_progression.py`](check_prime_crt_dyadic_progression.py)).*

1. **Simultaneous odd-CRT destruction of `GF-607`'s single-pair bound (1.1) and §5 phase-map anti-concentration across all pools of class $k$:** Fix any integer $k \ge 3$, and let $D_k := \prod_{p \in \mathcal{P}_k(2)} p$. Among all primes $p \in \mathcal{P}_k(2) = [2^{k - 1}, 2^k) \cap \mathbb{P}$, at most one prime divides $2^k - 1$ (namely $p = 2^k - 1$ itself when $2^k - 1$ is a Mersenne prime). By the Chinese Remainder Theorem on the pairwise coprime moduli $\{2\} \cup \mathcal{P}_k(2)$, there exists a unique **odd** integer $\xi_k^{(1)} \in [1, 2 D_k)$ satisfying $\gcd(\xi_k^{(1)}, 2 D_k) = 1$ (hence simultaneously coprime to $2$ and to $D_{k, u}$ for **every** pool $u \in \mathcal{U}_k^{1/2}(2)$) and
   $$
   \xi_k^{(1)} \equiv 1 \pmod 2, \qquad
   \xi_k^{(1)} \equiv \begin{cases}
   \bigl(2^{2k - 1}(2^k - 1)\bigr)^{-1} \pmod p, & \text{if } p \in \mathcal{P}_k(2) \text{ and } p \ne 2^k - 1, \\
   1 \pmod p, & \text{if } p = 2^k - 1 \in \mathcal{P}_k(2).
   \end{cases} \tag{1.3}
   $$
   Under $\xi_k^{(1)}$, every prime $p \in \mathcal{P}_k(2)$ has $\{\xi_k^{(1)} g_k(p)\} \in \{0, 1/p\} \subset [0, 2^{-(k - 1)})$, and **simultaneously on every nonsingleton pool $u \in \mathcal{U}_k^{1/2}(2)$ with $m_{k, u} \ge 2$** (including **every** large pool $u \in \mathcal{L}_k(\tau_k^{(0)})$):
   $$
   \bigl|\zeta_{k, u}(\xi_k^{(1)})\bigr| \;\ge\; \cos\bigl(\pi \, 2^{-(k - 1)}\bigr) \;\ge\; 1 - \frac{\pi^2}{2} \, 4^{-(k - 1)}, \qquad
   \mathcal{B}_{k, u}^{\mathrm{pair}}(\xi_k^{(1)}) \;\ge\; \cos\bigl(\pi \, 2^{-(k - 1)}\bigr) \;\ge\; 1 - \frac{\pi^2}{2} \, 4^{-(k - 1)}. \tag{1.4}
   $$
   *(On every pool $u < 2^{s_k} - 1$, $2^k - 1 \notin \mathcal{P}_{k, u}$ sharpens the phase diameter to $< y_k 2^{-(2k - 2)} = 2^{-\lfloor 3k/2 \rfloor + 2}$ and $1 - \mathcal{B}_{k, u}^{\mathrm{pair}}(\xi_k^{(1)}) \le \frac{\pi^2}{2} 2^{-2\lfloor 3k/2 \rfloor + 4} = O(2^{-3k})$.)*
2. **Simultaneous Dirichlet–CRT obstruction across $r$ slots and full-pool obstruction for $2 \le m_{k, u} \le r$:** Fix any $k \ge 3$ and any integer $2 \le r \le k$. There exists an explicit **odd** integer $\xi_k^{(r)} \in [1, 2 D_k)$ with $\gcd(\xi_k^{(r)}, 2 D_k) = 1$ (constructed deterministically in $O(p)$ operations per prime $p \in \mathcal{P}_k(2)$ plus one CRT combination) such that **simultaneously across every pool $u \in \mathcal{U}_k^{1/2}(2)$**:
   - if $m_{k, u} \ge r$, every $r$-element subset $S \subseteq \mathcal{P}_{k, u}$ satisfies
     $$
     \bigl|\Psi_{k, u}^{[r]}(\xi_k^{(r)};\, S)\bigr| \;>\; 1 - \frac{2 \pi^2 (r - 1)^2}{\bigl\lfloor 2^{(k - 1) / (r - 1)} \bigr\rfloor^2}; \tag{1.5}
     $$
   - if $2 \le m_{k, u} \le r$, the **true full pool kernel** satisfies
     $$
     \bigl|\Psi_{k, u}(\xi_k^{(r)})\bigr| \;>\; 1 - \frac{2 \pi^2 (m_{k, u} - 1)^2}{\bigl\lfloor 2^{(k - 1) / (r - 1)} \bigr\rfloor^2} \;\ge\; 1 - \frac{2 \pi^2 (r - 1)^2}{\bigl\lfloor 2^{(k - 1) / (r - 1)} \bigr\rfloor^2}. \tag{1.6}
     $$
   In particular, for **any** proposed polynomial gap exponent $A > 0$ and constant $c_* > 0$, choosing the growing slot count $r_A(k) := 1 + \bigl\lfloor \frac{k - 1}{(A/2 + 2) \log_2 k} \bigr\rfloor \asymp \frac{k}{\log k}$ yields $1 - |\Psi_{k, u}^{[r_A(k)]}(\xi_k^{(r_A(k))})| = O_A\bigl(k^{-A - 2} (\log k)^{-2}\bigr) < c_* / k^A$ for all large $k$ simultaneously across all large pools $u \in \mathcal{L}_k(\tau_k^{(0)})$, and refutes $|\Psi_{k, u}(\xi)| \le 1 - c_* / k^A$ outright on all pools of size $2 \le m_{k, u} \le r_A(k)$.

*Proof.*
(1) Since $k \ge 3$, every $p \in \mathcal{P}_k(2)$ satisfies $2^{k - 1} < p < 2^k$ and is odd, so $\{2\} \cup \mathcal{P}_k(2)$ consists of pairwise distinct primes. If $p \in \mathcal{P}_k(2)$ divides $2^k - 1$, then $1 \le \frac{2^k - 1}{p} < \frac{2^k}{2^{k - 1}} = 2$ forces $\frac{2^k - 1}{p} = 1$, i.e., $p = 2^k - 1$; for every $p \in \mathcal{P}_k(2) \setminus \{2^k - 1\}$, $\gcd(2^{2k - 1}(2^k - 1), p) = 1$. Hence each residue in (1.3) is coprime to its modulus, and CRT gives a unique $\xi_k^{(1)} \in [1, 2 D_k)$ with $\gcd(\xi_k^{(1)}, 2 D_k) = 1$. For $p \ne 2^k - 1$, $\xi_k^{(1)} N_k \equiv 1 \pmod p \implies \{\xi_k^{(1)} g_k(p)\} = \frac{1}{p} \in (2^{-k}, 2^{-(k - 1)})$; for $p = 2^k - 1$, $g_k(p) = 2^{2k - 1} \in \mathbb{Z} \implies \{\xi_k^{(1)} g_k(p)\} = 0$. Thus for all $p, q \in \mathcal{P}_{k, u}$, $\theta_p := \{\xi_k^{(1)} g_k(p)\} \in [0, 2^{-(k - 1)})$ satisfies $|\theta_p - \theta_q| < 2^{-(k - 1)} \le \frac{1}{4}$ ($k \ge 3$) and $|\theta_p - \theta_{\mathrm{mid}}| \le 2^{-k}$ around $\theta_{\mathrm{mid}} := 2^{-k}$ (including both $\theta_p = 0$ and $\theta_p = 1/p < 2^{-(k - 1)}$), giving $|\zeta_{k, u}(\xi_k^{(1)})| \ge \mathrm{Re}\bigl(e(-\theta_{\mathrm{mid}}) \zeta_{k, u}(\xi_k^{(1)})\bigr) = \frac{1}{m} \sum_{p \in \mathcal{P}_{k, u}} \cos\bigl(2\pi(\theta_p - \theta_{\mathrm{mid}})\bigr) \ge \cos(\pi 2^{-(k - 1)}) \ge 1 - \frac{\pi^2}{2} 4^{-(k - 1)}$. Likewise, since $|\cos(\pi(x + n))| = |\cos(\pi x)|$ for all $n \in \mathbb{Z}$ and $\xi_k^{(1)}(g_k(p) - g_k(q)) - (\theta_p - \theta_q) \in \mathbb{Z}$, $|\cos(\pi \xi_k^{(1)}(g_k(p) - g_k(q)))| = \cos(\pi |\theta_p - \theta_q|) > \cos(\pi 2^{-(k - 1)}) \ge 1 - \frac{\pi^2}{2} 4^{-(k - 1)}$, proving (1.4). When $u < 2^{s_k} - 1$, $2^k - 1 \notin \mathcal{P}_{k, u}$ gives $|\theta_p - \theta_q| = \frac{|q - p|}{p q} < \frac{y_k}{2^{2k - 2}} = 2^{-\lfloor 3k/2 \rfloor + 2}$.

(2) Fix $k \ge 3$ and $2 \le r \le k$. For every $p \in \mathcal{P}_k(2)$, $p - 1 \ge 2^{k - 1} \ge 2^{r - 1}$, so $q_r(p) := \bigl\lfloor (p - 1)^{1 / (r - 1)} \bigr\rfloor \ge \bigl\lfloor 2^{(k - 1) / (r - 1)} \bigr\rfloor \ge 2$ and $q_r(p)^{r - 1} \le p - 1 < p$. Partition $[0, 1)^{r - 1}$ into $q_r(p)^{r - 1}$ half-open cubes of side length $\frac{1}{q_r(p)}$. Mapping the $q_r(p)^{r - 1} + 1 \le p$ integers $z \in \{0, 1, \dots, q_r(p)^{r - 1}\}$ to $\mathbf{v}_p(z) := \bigl(\{\frac{(2^{j k} - 1) z}{p}\}\bigr)_{1 \le j \le r - 1} \in [0, 1)^{r - 1}$, the Pigeonhole Principle yields $0 \le z_1 < z_2 \le q_r(p)^{r - 1} \le p - 1$ in the same cube. Setting $r_p := z_2 - z_1 \in \{1, 2, \dots, p - 1\}$ gives $\gcd(r_p, p) = 1$ and, for every $1 \le j \le r - 1$,
$$
\left\| \frac{(2^{j k} - 1) r_p}{p} \right\|_{\mathbb{T}}
\;\le\; \left| \left\{\frac{(2^{j k} - 1) z_2}{p}\right\} - \left\{\frac{(2^{j k} - 1) z_1}{p}\right\} \right|
\;<\; \frac{1}{q_r(p)} \;\le\; \frac{1}{\bigl\lfloor 2^{(k - 1) / (r - 1)} \bigr\rfloor}.
$$
Since $\gcd(2^{2k - 1}, p) = 1$ for every odd prime $p \in \mathcal{P}_k(2)$, CRT produces a unique odd integer $\xi_k^{(r)} \in [1, 2 D_k)$ satisfying $\xi_k^{(r)} \equiv 1 \pmod 2$ and $\xi_k^{(r)} 2^{2k - 1} \equiv r_p \pmod p$ for all $p \in \mathcal{P}_k(2)$ (so $\gcd(\xi_k^{(r)}, 2 D_k) = 1$). Now let $u \in \mathcal{U}_k^{1/2}(2)$ and let $S \subseteq \mathcal{P}_{k, u}$ have size $s_0 := |S| \in \{2, \dots, r\}$ (taking $s_0 = r$ for (1.5) when $m_{k, u} \ge r$, and $S = \mathcal{P}_{k, u}, s_0 = m_{k, u}$ for (1.6) when $2 \le m_{k, u} \le r$). For every $\tau \in \mathfrak{S}(S)$,
$$
\xi_k^{(r)} \sum_{j = 0}^{s_0 - 1} \frac{2^{(j + 2) k - 1}}{\tau(s_0 - j)}
\;\equiv\; \sum_{j = 0}^{s_0 - 1} \frac{2^{j k} r_{\tau(s_0 - j)}}{\tau(s_0 - j)}
\;=\; \underbrace{\sum_{p \in S} \frac{r_p}{p}}_{\theta_S} + \sum_{j = 1}^{s_0 - 1} \frac{(2^{j k} - 1) r_{\tau(s_0 - j)}}{\tau(s_0 - j)} \pmod 1.
$$
Choosing for each $1 \le j \le s_0 - 1 \le r - 1$ the minimal signed residue $\delta_j(p) \in (-\frac{1}{2}, \frac{1}{2}]$ of $\frac{(2^{j k} - 1) r_p}{p} \bmod 1$ gives $|\delta_j(p)| < \frac{1}{\lfloor 2^{(k - 1)/(r - 1)} \rfloor}$, so $\delta(\tau) := \sum_{j = 1}^{s_0 - 1} \delta_j(\tau(s_0 - j))$ satisfies $|\delta(\tau)| < \frac{s_0 - 1}{\lfloor 2^{(k - 1)/(r - 1)} \rfloor}$. Using $\cos(2\pi \delta) = 1 - 2\sin^2(\pi \delta) \ge 1 - 2\pi^2 \delta^2$ ($\forall \delta \in \mathbb{R}$) and rotating by $e(-\theta_S)$ yields
$$
\left| \frac{1}{s_0!} \sum_{\tau \in \mathfrak{S}(S)} e\!\left(\xi_k^{(r)} \sum_{j = 0}^{s_0 - 1} \frac{2^{(j + 2) k - 1}}{\tau(s_0 - j)}\right) \right|
\;\ge\; \frac{1}{s_0!} \sum_{\tau \in \mathfrak{S}(S)} \cos\bigl(2\pi \delta(\tau)\bigr)
\;>\; 1 - \frac{2 \pi^2 (s_0 - 1)^2}{\bigl\lfloor 2^{(k - 1) / (r - 1)} \bigr\rfloor^2},
$$
proving both (1.5) and (1.6). At $r = r_A(k)$ (for large $k$ so $2 \le r_A(k) \le k$), $r - 1 \le \frac{k - 1}{(A/2 + 2)\log_2 k}$ implies $2^{(k - 1)/(r - 1)} \ge k^{A/2 + 2}$, so $\frac{2\pi^2(r - 1)^2}{\lfloor 2^{(k - 1)/(r - 1)} \rfloor^2} = O_A\bigl(\frac{(k/\log k)^2}{k^{A + 4}}\bigr) = O_A\bigl(k^{-A - 2}(\log k)^{-2}\bigr) < \frac{c_*}{k^A}$. $\square$

---

### 1.2 Complementary $(\mathbb{Z}/2\mathbb{Z})^{\lfloor m / 2 \rfloor}$-coset permanent bound and two-sided Parseval rarity law

Theorem 1.1 shows that CRT alignment easily defeats any bounded- or $O(k / \log k)$-slot marginal bound. On a large pool $u \in \mathcal{L}_k(\tau_k^{(0)})$, however, $m_{k, u} \ge \frac{2^{\lceil k/2 \rceil}}{6 k} \gg k$ grows exponentially in $k$. We now extract the simultaneous $\lfloor m_{k, u}/2 \rfloor$-pair abelian-coset structure of $\Psi_{k, u}(\xi)$, upgrading `GF-607` Lemma 1.1(2)'s one-sided Parseval floor $\ge 1/m!$ to a sharp two-sided bracket and proving that CRT near-alignment frequencies occupy an exponentially vanishing fraction of the CRT torus.

#### Proposition 1.2 (Abelian $(\mathbb{Z}/2\mathbb{Z})^{\lfloor m / 2 \rfloor}$-coset bound and two-sided CRT Parseval rarity)
*Evidence label: `Paper proof` (zero external inputs; verified across $51$ disjoint cosets, $12$ $(k, u, \xi)$ bounds, and multi-pool Parseval products in Check 2 of [`check_prime_crt_dyadic_progression.py`](check_prime_crt_dyadic_progression.py)).*

Fix $k \ge 3$ and $u \in \mathcal{U}_k^{1/2}(2)$ with $m := m_{k, u} \ge 0$ and $s := \lfloor m / 2 \rfloor$.
1. **Simultaneous $s$-pair cosine-product bound:** For every $\xi \in \mathbb{Z}$, putting $x_p(\xi) := \frac{(\xi \, 2^{2k - 1}) \bmod p}{p}$ for $p \in \mathcal{P}_{k, u}$,
   $$
   \bigl|\Psi_{k, u}(\xi)\bigr|
   \;\le\; \frac{1}{m!} \sum_{\sigma \in \mathfrak{S}(\mathcal{P}_{k, u})} \prod_{\ell = 1}^{s} \Bigl|\cos\Bigl(\pi \, 2^{2(\ell - 1) k} (2^k - 1) \bigl(x_{\sigma(m - 2\ell + 1)}(\xi) - x_{\sigma(m - 2\ell + 2)}(\xi)\bigr)\Bigr)\Bigr|. \tag{1.7}
   $$
2. **Coset non-collision and two-sided Parseval bracket:** Let $G_s := \langle \tau_1, \dots, \tau_s \rangle \cong (\mathbb{Z}/2\mathbb{Z})^s \le \mathfrak{S}_m$ be generated by the $s$ disjoint adjacent transpositions $\tau_\ell := (m - 2\ell + 1 \;\; m - 2\ell + 2)$ ($1 \le \ell \le s$). On **every** right coset $\sigma G_s \subseteq \mathfrak{S}(\mathcal{P}_{k, u})$, the $2^s$ fractional values $\{Z_{k, u}(\sigma \circ g)\} \in \frac{1}{D_{k, u}}\mathbb{Z} \cap [0, 1)$ ($g \in G_s$) are **pairwise distinct**; hence $|\mathrm{supp}(\{Z_{k, u}\})| \ge 2^s$ and
   $$
   \frac{1}{m_{k, u}!}
   \;\le\; \frac{1}{D_{k, u}} \sum_{h = 0}^{D_{k, u} - 1} \bigl|\Psi_{k, u}(h)\bigr|^2
   \;=\; \mathbb{P}_{1/2}\bigl(\{Z_{k, u}(\sigma)\} = \{Z_{k, u}(\sigma')\}\bigr)
   \;\le\; 2^{-\lfloor m_{k, u} / 2 \rfloor}. \tag{1.8}
   $$
3. **Exponential rarity of CRT near-alignment across pools:** Let $v_1, \dots, v_R \in \mathcal{U}_k^{1/2}(2)$ ($R \ge 1$) be any $R$ distinct pools, put $D^* := \prod_{i = 1}^{R} D_{k, v_i}$, and let $E_1, \dots, E_R \in \mathbb{N}$ be arbitrary dyadic shift exponents. Then
   $$
   \frac{1}{D^*} \sum_{\xi = 0}^{D^* - 1} \prod_{i = 1}^{R} \bigl|\Psi_{k, v_i}(\xi \, 2^{E_i})\bigr|^2
   \;=\; \prod_{i = 1}^{R} \left(\frac{1}{D_{k, v_i}} \sum_{h_i = 0}^{D_{k, v_i} - 1} \bigl|\Psi_{k, v_i}(h_i)\bigr|^2\right)
   \;\le\; 2^{-\sum_{i = 1}^{R} \lfloor m_{k, v_i} / 2 \rfloor}. \tag{1.9}
   $$
   In particular, across all pools of class $k \ge 3$, $\sum_{v \in \mathcal{U}_k^{1/2}(2)} \lfloor m_{k, v} / 2 \rfloor \ge \frac{1}{2}(m_k - Q_k)$ (which for large $k$ exceeds $c_2 \frac{2^k}{k}$ on $\mathcal{L}_k(\tau_k^{(0)})$ alone, giving full-torus Parseval mean $\le 2^{-c_2 2^k / k}$).

*Proof.*
(1) When $s = 0$ ($m \in \{0, 1\}$), the empty product equals $1 = |\Psi_{k, u}(\xi)|$. For $s \ge 1$, right multiplication by $G_s$ partitions $\mathfrak{S}(\mathcal{P}_{k, u})$ into $m! / 2^s$ cosets of size $2^s$. On any coset $\sigma G_s$, writing $g = \prod_{\ell = 1}^s \tau_\ell^{\epsilon_\ell}$ ($\epsilon_\ell \in \{0, 1\}$), the unpaired slot (if $m$ is odd, index $1$) contributes a constant phase factor while the $s$ disjoint pairs $(m - 2\ell + 1, m - 2\ell + 2)$ factor independently across $\ell = 1, \dots, s$:
$$
\frac{1}{2^s} \sum_{g \in G_s} e\bigl(\xi \, Z_{k, u}(\sigma \circ g)\bigr)
= e(\theta_{\mathrm{base}}(\sigma)) \prod_{\ell = 1}^{s} \frac{1}{2}\Bigl(e\bigl(2^{(2\ell - 1)k} x_{p_\ell} + 2^{(2\ell - 2)k} x_{q_\ell}\bigr) + e\bigl(2^{(2\ell - 1)k} x_{q_\ell} + 2^{(2\ell - 2)k} x_{p_\ell}\bigr)\Bigr),
$$
where $p_\ell := \sigma(m - 2\ell + 1)$ and $q_\ell := \sigma(m - 2\ell + 2)$. Taking moduli via $|\frac{e(a) + e(b)}{2}| = |\cos(\pi(a - b))|$ and averaging over $\sigma \in \mathfrak{S}(\mathcal{P}_{k, u})$ yields (1.7).

(2) Let $\sigma \in \mathfrak{S}(\mathcal{P}_{k, u})$ and suppose $g, g' \in G_s$ satisfy $Z_{k, u}(\sigma \circ g) \equiv Z_{k, u}(\sigma \circ g') \pmod 1$. Replacing $\sigma$ by $\sigma \circ g'$ and $g$ by $(g')^{-1} g \in G_s$, assume $Z_{k, u}(\sigma \circ g) \equiv Z_{k, u}(\sigma) \pmod 1$. If $g \ne \mathrm{id}$, some transposition $\tau_\ell$ occurs in $g$, swapping two distinct odd primes $p = \sigma(m - 2\ell + 1)$ and $q = \sigma(m - 2\ell + 2)$ in $\mathcal{P}_{k, u}$ while leaving every other prime outside $\{p, q\}$ untouched. By Theorem 1.1(1), at least one of $p, q$ — without loss of generality $p$ — satisfies $p \ne 2^k - 1$, hence $p \nmid (2^k - 1)$. Clearing $D_{k, u}$ and reducing modulo $p$ kills every slot except the two slots occupied by $p$ and $q$, and kills the $q$-terms as well ($p \mid D_{k, u} / q$), leaving
$$
0 \;\equiv\; D_{k, u}\bigl(Z_{k, u}(\sigma) - Z_{k, u}(\sigma \circ g)\bigr)
\;\equiv\; \pm \frac{D_{k, u}}{p} \, 2^{2\ell k - 1} (2^k - 1) \pmod p,
$$
impossible since $\gcd(D_{k, u}/p, p) = \gcd(2, p) = \gcd(2^k - 1, p) = 1$. Thus $g = \mathrm{id}$, proving that every coset $\sigma G_s$ maps injectively into $\frac{1}{D_{k, u}}\mathbb{Z} \cap [0, 1)$. Consequently, for every $x \in \frac{1}{D_{k, u}}\mathbb{Z} \cap [0, 1)$, each of the $m! / 2^s$ cosets contains at most one $\sigma$ with $\{Z_{k, u}(\sigma)\} = x$, so $\mathbb{P}_{1/2}(\{Z_{k, u}\} = x) \le 2^{-s}$. Combining $\sum_x p_x^2 \le (\max_x p_x) \sum_x p_x \le 2^{-s}$ with `GF-607` eq. (1.4) proves (1.8).

(3) Because the pools $\mathcal{P}_{k, v_1}, \dots, \mathcal{P}_{k, v_R}$ are pairwise disjoint sets of odd primes ($k \ge 3$), $D_{k, v_1}, \dots, D_{k, v_R}$ are pairwise coprime odd integers. By CRT, $\xi \mapsto (\xi \bmod D_{k, v_1}, \dots, \xi \bmod D_{k, v_R})$ is a ring isomorphism $\mathbb{Z}/D^*\mathbb{Z} \xrightarrow{\sim} \prod_{i = 1}^R \mathbb{Z}/D_{k, v_i}\mathbb{Z}$, and since $\gcd(2^{E_i}, D_{k, v_i}) = 1$, $h_i := \xi 2^{E_i} \bmod D_{k, v_i}$ is a bijection on each factor. Since $\Psi_{k, v_i}$ has period $D_{k, v_i}$, the average over $\xi \in \mathbb{Z}/D^*\mathbb{Z}$ factors into the product of single-pool averages, and applying (1.8) gives (1.9). $\square$

*Remark 1.3 (Exact boundary of what remains `Open` for pointwise $(\mathrm{UDG}_A)$ on large pools).* On large pools $u \in \mathcal{L}_k(\tau_k^{(0)})$, $s = \lfloor m_{k, u}/2 \rfloor \asymp \frac{2^{k/2}}{k} \asymp \frac{\sqrt{p}}{\log p}$ exceeds the $k = \lfloor \log_2 p \rfloor + 1$ bits of per-prime CRT freedom, so Theorem 1.1(2)'s pigeonhole obstruction stops well short of $r = m_{k, u}$. Conversely, turning (1.7) into an unconditional pointwise bound $|\Psi_{k, u}(\xi)| \le 1 - c_*/k^A$ across all $\gcd(\xi, D_{k, u}) = 1$ requires bounding the clustering of length-$s$ geometric progressions $\bigl(2^{2(\ell - 1)k}(2^k - 1) x_p \bmod 1\bigr)_{1 \le \ell \le s}$ of length $s \asymp \frac{\sqrt{p}}{\log p}$ across primes $p$ in a short interval of width $y_k \asymp \sqrt{p}$ without unproved lower bounds on $\mathrm{ord}_p(2^{2k})$ — right at the $\sqrt{p}$ Pólya–Vinogradov / incomplete-subgroup barrier. Instead of relying on pointwise $(\mathrm{UDG}_A)$, §2 and §3 analyze the **coupled shift-averaged dyadic progression** that actually governs $U_2(\boldsymbol{\sigma})$.

---

## 2. Coupled shift-averaged dyadic-frequency progression in eq. (2.17) and universal $(2\kappa - 1)$-shift escape (F2-83-3, F2-83-4)

### 2.1 Global coupled correlation factorization across partial pools and un-dilated active-pool contraction

Recall from `GF-607` eq. (2.10) that for any $\boldsymbol{\sigma} \in \Omega_{1/2}$, cut $N \ge 1$, mode $h \in \mathbb{Z} \setminus \{0\}$, and bit shift $t \ge 0$ (lying in unique global slot $j(t) \ge 1$ of class $k(t) = k_{j(t)} \ge 2$ and pool $u(t) \in \mathcal{U}_{k(t)}^{1/2}(2)$ at intra-pool draw $q(t) \in \{1, \dots, m_{k(t), u(t)}\}$ and internal bit offset $r(t) = t - S_{j(t) - 1} \in \{0, \dots, k(t) - 1\}$), the tail-free Weyl summand is
$$
z_t(\boldsymbol{\sigma}) := e\bigl(h \, \Theta_t(\boldsymbol{\sigma})\bigr), \qquad
\Theta_t(\boldsymbol{\sigma}) := 2^{r(t)} \left(\Phi_{j(t) - 1}(\boldsymbol{\sigma}) + \frac{2^{k(t) - 1}}{p_{j(t)}(\boldsymbol{\sigma})}\right), \qquad
\widetilde{\mathcal{W}}_N\bigl(h; U_2(\boldsymbol{\sigma})\bigr) = \frac{1}{N} \sum_{t = 0}^{N - 1} z_t(\boldsymbol{\sigma}). \tag{2.1}
$$
For every pool $(\kappa, v)$ ($\kappa \ge 2, v \in \mathcal{U}_\kappa^{1/2}(2)$), denote its deterministic start and end bit offsets by
$$
T_{\mathrm{start}(\kappa, v)} := S_{J_{< (\kappa, v)}}, \qquad
T_{\mathrm{end}(\kappa, v)} := S_{J_{< (\kappa, v)} + m_{\kappa, v}} = T_{\mathrm{start}(\kappa, v)} + \kappa \, m_{\kappa, v}. \tag{2.2}
$$
Crucially, unlike decoupled Control A2 (`GF-607` Theorem 2.2(2)), we retain the **true coupled transition** $\Phi_{\mathrm{start}(\kappa', v')} = \Phi_{\mathrm{end}(\kappa_{\mathrm{prev}}, v_{\mathrm{prev}})}$ across every pool boundary, partial pool, and class boundary.

#### Proposition 2.1 (Exact coupled all-pool / partial-pool correlation factorization and un-dilated active-pool swap contraction)
*Evidence label: `Paper proof` (clauses (1)–(2) use zero external inputs; clause (3) invokes `GF-607` Theorem 1.3; verified across all $48$ realizations of $2 \le k \le 5$, $5{,}328$ partial-pool/cross-class phase differences, $6$ complex expectations, and $1{,}944$ active-pool swaps in Check 3 of [`check_prime_crt_dyadic_progression.py`](check_prime_crt_dyadic_progression.py)).*

1. **Global coupled phase telescoping and exact all-pool correlation product (including partial pools and class-straddling lags):** Fix any integers $t \ge 0$, $d \ge 1$, and $h \in \mathbb{Z} \setminus \{0\}$. For **every** pool $(\kappa_{\mathrm{cut}}, v_{\mathrm{cut}}) < (k(t), u(t))$ strictly preceding the active pool $(k(t), u(t))$ (so $T_{\mathrm{end}(\kappa_{\mathrm{cut}}, v_{\mathrm{cut}})} \le T_{\mathrm{start}(k(t), u(t))} \le t < t + d$),
   $$
   \Theta_{t + d}(\boldsymbol{\sigma}) - \Theta_t(\boldsymbol{\sigma})
   \;\equiv\; (2^d - 1) \, 2^{t - T_{\mathrm{end}(\kappa_{\mathrm{cut}}, v_{\mathrm{cut}})}} \, \Phi_{\mathrm{end}(\kappa_{\mathrm{cut}}, v_{\mathrm{cut}})}(\boldsymbol{\sigma})
   + R_{t, d}^{> (\kappa_{\mathrm{cut}}, v_{\mathrm{cut}})}(\boldsymbol{\sigma}) \pmod 1, \tag{2.3}
   $$
   where $R_{t, d}^{> (\kappa_{\mathrm{cut}}, v_{\mathrm{cut}})}(\boldsymbol{\sigma})$ depends **only** on the pool permutations between $(k(t), u(t))$ and $(k(t + d), u(t + d))$ when $(\kappa_{\mathrm{cut}}, v_{\mathrm{cut}})$ is the immediate predecessor of $(k(t), u(t))$ (and in general only on pools $(\kappa', v')$ with $(\kappa_{\mathrm{cut}}, v_{\mathrm{cut}}) < (\kappa', v') \le (k(t + d), u(t + d))$). Consequently, iterating backward across all pools $(\kappa, v) < (k(t), u(t))$ down to $\Phi_0 = 0$ yields the **exact coupled identity**
   $$
   \mathbb{E}_{\mathbb{P}_{1/2}}\bigl[z_{t + d} \overline{z_t}\bigr]
   = \mathcal{K}_{t, d}^{\mathrm{act}}(h) \prod_{(\kappa, v) < (k(t), u(t))} \Psi_{\kappa, v}\!\left(h (2^d - 1) \, 2^{t - T_{\mathrm{end}(\kappa, v)}}\right), \tag{2.4}
   $$
   where $\mathcal{K}_{t, d}^{\mathrm{act}}(h) := \mathbb{E}\bigl[e\bigl(h R_{t, d}^{\ge (k(t), u(t))}\bigr)\bigr]$ averages over the active pools $(k(t), u(t)) \le (\kappa', v') \le (k(t + d), u(t + d))$ ($|\mathcal{K}_{t, d}^{\mathrm{act}}(h)| \le 1$). In particular, whenever $t$ and $t + d$ lie in class $k \ge 3$ ($A_t := t - S_{M_{k - 1}}$, $E_v := (k - 1)\sum_{w > v} m_{k - 1, w} = S_{M_{k - 1}} - T_{\mathrm{end}(k - 1, v)}$, so $t - T_{\mathrm{end}(k - 1, v)} = A_t + E_v$), (2.4) refines `GF-607` eq. (2.17) across **all** shifts $t$ in completed and partial pools of class $k$:
   $$
   \Bigl|\mathbb{E}_{\mathbb{P}_{1/2}}\bigl[z_{t + d} \overline{z_t}\bigr]\Bigr|
   = \bigl|\mathcal{K}_{t, d}^{\mathrm{act}}(h)\bigr| \prod_{(\kappa, v) < (k, u(t))} \Bigl|\Psi_{\kappa, v}\!\left(h (2^d - 1) \, 2^{t - T_{\mathrm{end}(\kappa, v)}}\right)\Bigr|
   \;\le\; \prod_{v \in \mathcal{U}_{k - 1}^{1/2}(2)} \Bigl|\Psi_{k - 1, v}\!\left(h (2^d - 1) \, 2^{A_t + E_v}\right)\Bigr|. \tag{2.5}
   $$
2. **Exact active-pool coupled swap identity (including partial active pools):** Suppose $t$ and $t + d$ both lie inside the **same** pool $(k, u)$ ($k \ge 3$, including any partial active pool at cut $N > t + d$) with intra-pool draw indices $3 \le q_1 := q(t) \le q_2 := q(t + d) \le m_{k, u}$ and bit offsets $r_1 := r(t), r_2 := r(t + d) \in \{0, \dots, k - 1\}$. Let $\tau_{q_1} := (q_1 - 2 \;\; q_1 - 1) \in \mathfrak{S}_{m_{k, u}}$ swap the $(q_1 - 2)$-nd and $(q_1 - 1)$-st primes of $\sigma_{k, u} = (\pi_1, \dots, \pi_{m_{k, u}})$. Then $\Phi_{\mathrm{start}(k, u)}$ and every slot $i \notin \{q_1 - 2, q_1 - 1\}$ cancel identically in $\bigl(\Theta_{t + d} - \Theta_t\bigr)(\sigma_{k, u}) - \bigl(\Theta_{t + d} - \Theta_t\bigr)(\sigma_{k, u} \circ \tau_{q_1})$, leaving the **un-dilated** Theorem 1.3 phase difference
   $$
   h \Bigl(\bigl(\Theta_{t + d} - \Theta_t\bigr)(\sigma_{k, u}) - \bigl(\Theta_{t + d} - \Theta_t\bigr)(\sigma_{k, u} \circ \tau_{q_1})\Bigr)
   = h (2^d - 1) \, 2^{r_1} \bigl(g_k(\pi_{q_1 - 2}) - g_k(\pi_{q_1 - 1})\bigr). \tag{2.6}
   $$
3. **Unconditional low-shift active-pool contraction vs. deeper-pair modular jump:** Consequently, for every $k \ge 1024$, every large active pool $u \in \mathcal{L}_k(\tau_k^{(0)})$ (including partial active pools once $q(t) \ge 3$), and every $(h, d, t)$ with $u(t) = u(t + d) = u$ and $1 \le |h|(2^d - 1) 2^{r(t)} \le 2^{\lfloor k / 4 \rfloor}$,
   $$
   \bigl|\mathcal{K}_{t, d}^{\mathrm{act}}(h)\bigr|
   \;\le\; \mathcal{B}_{k, u}^{\mathrm{pair}}\!\left(h (2^d - 1) 2^{r(t)}\right)
   \;\le\; 1 - \frac{1}{484}\left(\frac{m_{k, u}}{y_k}\right)^2
   \;\le\; 1 - \frac{c_1}{k^2} \qquad \left(c_1 = \frac{1}{17424}\right) \tag{2.7}
   $$
   holds unconditionally without CRT vulnerability ($|h|(2^d - 1) 2^{r(t)} < 2^{k - 1} \le \min \mathcal{P}_{k, u}$). By contrast, swapping an earlier disjoint intra-pool pair $(q_1 - 2\ell, q_1 - 2\ell + 1)$ ($\ell \ge 2$) multiplies the effective frequency on $g_k$ by $2^{2(\ell - 1) k} \ge 2^{2k} > p$, jumping immediately above `GF-607` Theorem 1.3(3)'s $2^{\lfloor k / 2 \rfloor}$ smooth Kusmin–Landau horizon.

*Proof.*
(1) Fix any slot $j_0 := J_{< (\kappa_{\mathrm{cut}}, v_{\mathrm{cut}})} + m_{\kappa_{\mathrm{cut}}, v_{\mathrm{cut}}} < j(t)$, so $S_{j_0} = T_{\mathrm{end}(\kappa_{\mathrm{cut}}, v_{\mathrm{cut}})}$ and $\Phi_{j_0} = \Phi_{\mathrm{end}(\kappa_{\mathrm{cut}}, v_{\mathrm{cut}})}$. Walking backward one slot at a time from $j_1 := j(t)$ to $j_0 + 1$ using $\Phi_{i} = \{2^{k_i} \Phi_{i - 1} + 2^{2 k_i - 1} / p_i\}$ (where the multiplier $2^{k_i}$ is the length of the **completed** slot $i \le j_1 - 1$, regardless of whether $k_{j_1} = k_i$ or $j_1$ has crossed into a higher length class!) gives
$$
\Theta_t(\boldsymbol{\sigma})
\;\equiv\; 2^{r(t) + \sum_{i = j_0 + 1}^{j_1 - 1} k_i} \, \Phi_{j_0}(\boldsymbol{\sigma})
+ \frac{2^{r(t) + k_{j_1} - 1}}{p_{j_1}(\boldsymbol{\sigma})}
+ \sum_{i = j_0 + 1}^{j_1 - 1} \frac{2^{r(t) + (\sum_{\ell = i + 1}^{j_1 - 1} k_\ell) + 2 k_i - 1}}{p_i(\boldsymbol{\sigma})} \pmod 1.
$$
Because $\sum_{i = j_0 + 1}^{j_1 - 1} k_i + r(t) = (S_{j_1 - 1} - S_{j_0}) + (t - S_{j_1 - 1}) = t - T_{\mathrm{end}(\kappa_{\mathrm{cut}}, v_{\mathrm{cut}})}$ identically at both $t$ and $t + d$, subtracting $\Theta_t$ from $\Theta_{t + d}$ gives $(2^{t + d - T_{\mathrm{end}}} - 2^{t - T_{\mathrm{end}}}) \Phi_{\mathrm{end}} = (2^d - 1) 2^{t - T_{\mathrm{end}}} \Phi_{\mathrm{end}}$ plus terms depending only on slots $j_0 < i \le j(t + d)$, proving (2.3). Conditioning first on $\mathcal{F}_{< (k(t), u(t))}$ separates $\mathcal{K}_{t, d}^{\mathrm{act}}(h)$ by independence of pools $\ge (k(t), u(t))$, and applying `GF-607` Lemma 1.1(1) eq. (1.2) sequentially backward across all $(\kappa, v) < (k(t), u(t))$ (noting $T_{\mathrm{end}(\kappa, v)} + \kappa' m_{\kappa', v'} = T_{\mathrm{end}(\kappa', v')}$ across consecutive pools, terminating at $\Phi_0 = 0$ with $e(0) = 1$) yields (2.4) and (2.5).

(2)–(3) When $u(t) = u(t + d) = u$ in class $k$, taking $(\kappa_{\mathrm{cut}}, v_{\mathrm{cut}})$ to be the pool immediately preceding $(k, u)$ gives $t - T_{\mathrm{start}(k, u)} = (q_1 - 1) k + r_1$ and $(q_2 - 1) k + r_2 = (q_1 - 1) k + r_1 + d$, so
$$
R_{t, d}^{\ge (k, u)}(\sigma_{k, u})
= (2^d - 1) \sum_{i = 1}^{q_1} \frac{2^{(q_1 - i + 1) k - 1 + r_1}}{\pi_i}
+ \sum_{i = q_1 + 1}^{q_2} \frac{2^{(q_2 - i + 1) k - 1 + r_2}}{\pi_i}.
$$
When $q_1 \ge 3$, only the $i = q_1 - 2$ and $i = q_1 - 1$ summands of the first sum move under $\tau_{q_1} = (q_1 - 2 \;\; q_1 - 1)$, with exponents $3 k - 1 + r_1$ and $2 k - 1 + r_1$. Their difference under $\sigma_{k, u}$ minus $\sigma_{k, u} \circ \tau_{q_1}$ is $(2^d - 1) 2^{r_1}(2^{3k - 1} - 2^{2k - 1})(\frac{1}{\pi_{q_1 - 2}} - \frac{1}{\pi_{q_1 - 1}}) = (2^d - 1) 2^{r_1}(g_k(\pi_{q_1 - 2}) - g_k(\pi_{q_1 - 1}))$, proving (2.6). Averaging over the involution $\sigma_{k, u} \mapsto \sigma_{k, u} \circ \tau_{q_1}$ bounds $|\mathcal{K}_{t, d}^{\mathrm{act}}(h)| \le \mathcal{B}_{k, u}^{\mathrm{pair}}(h(2^d - 1) 2^{r_1})$, and `GF-607` Theorem 1.3(2)–(4) gives (2.7). Replacing $(q_1 - 2, q_1 - 1)$ by $(q_1 - 2\ell, q_1 - 2\ell + 1)$ ($\ell \ge 2$) shifts both exponents up by $2(\ell - 1) k$, multiplying the integer frequency by $2^{2(\ell - 1) k} \ge 2^{2k}$. $\square$

---

### 2.2 Universal $(2\kappa - 1)$-shift binary-doubling escape bound on eq. (2.17) and single-pair persistence sharpness

We now study the shift-averaged dyadic progression of eq. (2.5) / `GF-607` eq. (2.17) across intra-class shifts $A = A_t \in \{0, 1, \dots, L - 1\}$:
$$
\mathcal{A}_\kappa(q;\, L)
:= \frac{1}{L} \sum_{A = 0}^{L - 1} \prod_{v \in \mathcal{U}_\kappa^{1/2}(2)} \Bigl|\Psi_{\kappa, v}\bigl(q \cdot 2^{A + E_v}\bigr)\Bigr| \qquad \bigl(\kappa = k - 1 \ge 3,\ q = |h|(2^d - 1) \ge 1,\ L \ge 1\bigr). \tag{2.8}
$$

#### Theorem 2.2 (Universal $(2\kappa - 1)$-shift binary-doubling escape bound and single-pair CRT persistence sharpness)
*Evidence label: `Paper proof` (zero external inputs; verified across $294$ doubling-escape windows in $5 \le \kappa \le 8$, adversarial-CRT shift averages at $\kappa \in \{5, 6\}$, and single-pair persistence at $\kappa = 8$ in Check 4 of [`check_prime_crt_dyadic_progression.py`](check_prime_crt_dyadic_progression.py)).*

Fix any class $\kappa \ge 3$ and any integer $q \ge 1$, and define the active coprime nonsingleton pool set
$$
\mathcal{V}_\kappa(q) := \Bigl\{v \in \mathcal{U}_\kappa^{1/2}(2) : m_{\kappa, v} \ge 2 \;\text{ and }\; \gcd(q, D_{\kappa, v}) = 1\Bigr\}, \qquad
R := \bigl|\mathcal{V}_\kappa(q)\bigr|. \tag{2.9}
$$
1. **Consecutive-bit doubling escape across every $(2\kappa - 1)$-shift block (defeating arbitrary CRT initialization):** For **every** pool $v \in \mathcal{V}_\kappa(q)$ (including any pool containing a Mersenne prime $2^\kappa - 1$), **every** pair of distinct primes $p \ne p'$ in $\mathcal{P}_{\kappa, v}$, and **every** starting shift $A_0 \in \mathbb{N}$, there exists at least one shift $a_* \in \{A_0, A_0 + 1, \dots, A_0 + 2\kappa - 2\}$ such that
   $$
   \frac{1}{4} \;\le\; \Bigl\| q \cdot 2^{a_* + E_v} \bigl(g_\kappa(p) - g_\kappa(p')\bigr) \Bigr\|_{\mathbb{T}} \;\le\; \frac{1}{2}, \qquad
   \Bigl|\cos\Bigl(\pi \, q \cdot 2^{a_* + E_v} \bigl(g_\kappa(p) - g_\kappa(p')\bigr)\Bigr)\Bigr| \;\le\; \frac{1}{\sqrt{2}}. \tag{2.10}
   $$
   Consequently, for **every** $v \in \mathcal{V}_\kappa(q)$ and **every** $A_0 \in \mathbb{N}$,
   $$
   \sum_{A = A_0}^{A_0 + 2\kappa - 2} \Bigl(1 - \bigl|\Psi_{\kappa, v}(q \cdot 2^{A + E_v})\bigr|\Bigr)
   \;\ge\; \sum_{A = A_0}^{A_0 + 2\kappa - 2} \Bigl(1 - \mathcal{B}_{\kappa, v}^{\mathrm{pair}}(q \cdot 2^{A + E_v})\Bigr)
   \;\ge\; c_0 := 1 - \frac{1}{\sqrt{2}} \;>\; \frac{29}{100}, \tag{2.11}
   $$
   and for **every** shift length $L \ge 1$ (covering both full classes and partial-pool / partial-class cuts),
   $$
   \mathcal{A}_\kappa(q;\, L)
   \;\le\; 1 - \frac{\bigl\lfloor L / (2\kappa - 1) \bigr\rfloor}{L} \Bigl(1 - \exp\bigl(-c_0 \, R\bigr)\Bigr). \tag{2.12}
   $$
2. **Sharpness of the $(2\kappa - 1)$-window scale for single-pair bounds against simultaneous CRT alignment:** For every class $\kappa \ge 8$ with $2^\kappa - 1 \notin \mathbb{P}$ (in particular every composite $\kappa \ge 8$), let $q_\kappa^{\mathrm{pair\text{-}adv}} \in [1, 2 D_\kappa)$ be the unique **odd** CRT integer ($\gcd(q_\kappa^{\mathrm{pair\text{-}adv}}, 2 D_\kappa) = 1$) satisfying $q_\kappa^{\mathrm{pair\text{-}adv}} 2^{E_v} \equiv \xi_\kappa^{(1)} \pmod{D_{\kappa, v}}$ for all $v \in \mathcal{U}_\kappa^{1/2}(2)$. Then across **all $\lfloor \frac{9}{8}\kappa \rfloor + 1$ initial consecutive shifts** $0 \le A \le \lfloor \frac{9}{8}\kappa \rfloor$, the full-class product of single-pair bounds satisfies
   $$
   \prod_{v \in \mathcal{U}_\kappa^{1/2}(2)} \mathcal{B}_{\kappa, v}^{\mathrm{pair}}\!\left(q_\kappa^{\mathrm{pair\text{-}adv}} \cdot 2^{A + E_v}\right)
   \;\ge\; 1 - 16 \pi^2 \, 2^{-\kappa / 4}, \tag{2.13}
   $$
   forcing $\frac{1}{2\kappa - 1} \sum_{A = 0}^{2\kappa - 2} \prod_{v \in \mathcal{U}_\kappa^{1/2}(2)} \mathcal{B}_{\kappa, v}^{\mathrm{pair}}(q_\kappa^{\mathrm{pair\text{-}adv}} 2^{A + E_v}) \ge \frac{\lfloor 9\kappa / 8 \rfloor + 1}{2\kappa - 1}(1 - 16\pi^2 2^{-\kappa/4}) \ge \frac{9}{16} - o(1) > \frac{1}{2}$ as $\kappa \to \infty$. Thus single-pair transposition bounds alone **cannot** produce $o(1)$ decay on a single $(2\kappa - 1)$-shift window against a simultaneous CRT frequency.

*Proof.*
(1) Let $v \in \mathcal{V}_\kappa(q)$ and let $p \ne p'$ be distinct primes in $\mathcal{P}_{\kappa, v} \subset [2^{\kappa - 1}, 2^\kappa)$. Put $\Delta := q \cdot 2^{E_v}(g_\kappa(p) - g_\kappa(p')) \in \mathbb{Q}$. By Theorem 1.1(1), at least one of $p, p'$ — say $p$ — satisfies $p \ne 2^\kappa - 1$, hence $\gcd(2^\kappa - 1, p) = 1$. Since $p \mid D_{\kappa, v}$ and $\gcd(q, D_{\kappa, v}) = 1$, we have $\gcd(q \cdot 2^{E_v + 2\kappa - 1}(2^\kappa - 1), p) = 1$, while $p \nmid p'$; thus in $p p' \Delta = q \cdot 2^{E_v + 2\kappa - 1}(2^\kappa - 1)(p' - p)$, the prime $p$ does not divide the numerator, so the reduced denominator $D_{p, p'}$ of $\Delta$ satisfies $p \mid D_{p, p'} \mid p p'$. In particular, $D_{p, p'}$ is **odd** and satisfies $4 < 2^{\kappa - 1} < p \le D_{p, p'} \le p p' < 2^{2\kappa}$.

Now fix $A_0 \in \mathbb{N}$ and set $\delta_0 := \|2^{A_0} \Delta\|_{\mathbb{T}}$. Because $\gcd(2^{A_0}, D_{p, p'}) = 1$, $2^{A_0} \Delta$ also has reduced denominator $D_{p, p'} > 1$, so $\delta_0 \ge \frac{1}{D_{p, p'}} > 2^{-2\kappa}$.
- If $\delta_0 \ge \frac{1}{4}$, then $a_* := A_0 \in \{A_0, \dots, A_0 + 2\kappa - 2\}$ gives $\|2^{a_*} \Delta\|_{\mathbb{T}} = \delta_0 \in [\frac{1}{4}, \frac{1}{2}]$.
- If $2^{-2\kappa} < \delta_0 < \frac{1}{4}$, let $j \ge 1$ be the least positive integer with $2^j \delta_0 \ge \frac{1}{4}$; since $2^{2\kappa - 2} \delta_0 > 2^{2\kappa - 2} \cdot 2^{-2\kappa} = \frac{1}{4}$, we have $1 \le j \le 2\kappa - 2$. For every real $u$ with $\|u\|_{\mathbb{T}} < \frac{1}{4}$, writing $u = n + \varepsilon$ ($n \in \mathbb{Z}, |\varepsilon| = \|u\|_{\mathbb{T}} < \frac{1}{4}$) gives $2 u = 2 n + 2 \varepsilon$ with $|2\varepsilon| < \frac{1}{2}$, so $\|2 u\|_{\mathbb{T}} = 2 \|u\|_{\mathbb{T}}$. By minimality of $j$, $2^{i - 1} \delta_0 < \frac{1}{4}$ for $1 \le i \le j$, so induction yields $\|2^{A_0 + j} \Delta\|_{\mathbb{T}} = 2^j \delta_0 \in [\frac{1}{4}, \frac{1}{2})$ at $a_* := A_0 + j \in \{A_0 + 1, \dots, A_0 + 2\kappa - 2\}$.

Writing $2^{a_*} \Delta = n_* + \varepsilon_*$ ($n_* \in \mathbb{Z}, |\varepsilon_*| \in [\frac{1}{4}, \frac{1}{2}]$) gives $|\cos(\pi \cdot 2^{a_*} \Delta)| = \cos(\pi |\varepsilon_*|) \le \cos(\frac{\pi}{4}) = \frac{1}{\sqrt{2}}$, proving (2.10). Averaging $1 - |\cos(\pi q 2^{A + E_v}(g_\kappa(p) - g_\kappa(p')))| \ge 0$ over all $m(m - 1)$ ordered distinct pairs $(p, p')$ in $\mathcal{P}_{\kappa, v}$ and summing over $A = A_0, \dots, A_0 + 2\kappa - 2$ via (1.1) proves (2.11).

To deduce (2.12), put $M := 2\kappa - 1$. On any block $I = \{A_0, \dots, A_0 + M - 1\}$, $|\Psi_{\kappa, v}| \le 1$ and $x \le e^{-(1 - x)}$ give $\prod_{v \in \mathcal{U}_\kappa^{1/2}(2)} |\Psi_{\kappa, v}(q 2^{A + E_v})| \le e^{-S_A}$, where $S_A := \sum_{v \in \mathcal{V}_\kappa(q)} (1 - |\Psi_{\kappa, v}(q 2^{A + E_v})|) \ge 0$ satisfies $C := \sum_{A \in I} S_A \ge c_0 R$ by (2.11). If $C = 0$ ($R = 0$), $\sum_{A \in I} e^{-S_A} = M = M - (1 - e^{-c_0 R})$. If $C > 0$, setting $\lambda_A := S_A / C \in [0, 1]$ ($\sum_{A \in I} \lambda_A = 1$) and applying convexity of $u \mapsto e^{-u}$ on $[0, C]$ gives $e^{-S_A} = e^{-(1 - \lambda_A) \cdot 0 - \lambda_A C} \le (1 - \lambda_A) + \lambda_A e^{-C} = 1 - \lambda_A(1 - e^{-C})$; summing over $A \in I$ yields $\sum_{A \in I} e^{-S_A} \le M - (1 - e^{-C}) \le M - (1 - e^{-c_0 R})$. Partitioning $\{0, \dots, L - 1\}$ into $Q := \lfloor L / M \rfloor$ disjoint blocks of length $M$ plus $L - Q M$ remaining terms bounded by $1$ gives $\mathcal{A}_\kappa(q; L) \le \frac{Q(M - (1 - e^{-c_0 R})) + (L - Q M)}{L} = 1 - \frac{Q}{L}(1 - e^{-c_0 R})$, proving (2.12).

(2) Assume $\kappa \ge 8$ and $2^\kappa - 1 \notin \mathbb{P}$. By CRT on $\{2\} \cup \mathcal{P}_\kappa(2)$ ($\gcd(2^{E_v + 2\kappa - 1}(2^\kappa - 1), p) = 1$ for every $p \in \mathcal{P}_\kappa(2)$), there is a unique odd $q_\kappa^{\mathrm{pair\text{-}adv}} \in [1, 2 D_\kappa)$ such that $q_\kappa^{\mathrm{pair\text{-}adv}} 2^{E_v} g_\kappa(p) = N_p + \frac{1}{p}$ ($N_p \in \mathbb{Z}$) for every $v \in \mathcal{U}_\kappa^{1/2}(2)$ and $p \in \mathcal{P}_{\kappa, v}$. For any $A \in \mathbb{N}$ and $p, p' \in \mathcal{P}_{\kappa, v}$, $q_\kappa^{\mathrm{pair\text{-}adv}} 2^{A + E_v}(g_\kappa(p) - g_\kappa(p')) = 2^A(N_p - N_{p'}) + \frac{2^A(p' - p)}{p p'}$ with $2^A(N_p - N_{p'}) \in \mathbb{Z}$, while $|p' - p| < y_\kappa = 2^{\lceil \kappa/2 \rceil}$ and $p p' > 2^{2\kappa - 2}$ give $\bigl|\frac{2^A(p' - p)}{p p'}\bigr| < 2^{A - \lfloor 3\kappa/2 \rfloor + 2}$. Whenever $0 \le A \le \lfloor \frac{9}{8}\kappa \rfloor$, we have $A - \lfloor 3\kappa/2 \rfloor + 2 \le \frac{9}{8}\kappa - (\frac{3}{2}\kappa - \frac{1}{2}) + 2 = \frac{5}{2} - \frac{3}{8}\kappa$ (note at $\kappa = 8$, $\frac{5}{2} - 3 = -\frac{1}{2}$, and more sharply $9 - 12 + 2 = -1$ at $\kappa = 8$; for all $\kappa \ge 8$, $\lfloor \frac{9}{8}\kappa \rfloor - \lfloor \frac{3}{2}\kappa \rfloor + 2 \le \frac{9}{8}\kappa - \frac{3}{2}\kappa + \frac{5}{2} = \frac{5}{2} - \frac{3}{8}\kappa$, so squaring gives $2^{2(A - \lfloor 3\kappa/2 \rfloor + 2)} \le 32 \cdot 2^{-3\kappa/4}$). Using $|\cos(\pi x)| \ge 1 - \frac{\pi^2}{2} x^2$ ($\forall x \in \mathbb{R}$) gives $1 - \mathcal{B}_{\kappa, v}^{\mathrm{pair}}(q_\kappa^{\mathrm{pair\text{-}adv}} 2^{A + E_v}) \le 16 \pi^2 \cdot 2^{-3\kappa/4}$ on every nonsingleton pool $v \in \mathcal{U}_\kappa^{1/2}(2)$. Since $|\mathcal{U}_\kappa^{1/2}(2)| = Q_\kappa = 2^{\lfloor \kappa/2 \rfloor - 1} \le \frac{1}{2} 2^{\kappa/2}$ and $\prod_v (1 - \eta_v) \ge 1 - \sum_v \eta_v$ for $\eta_v \in [0, 1]$ (if $16\pi^2 2^{-3\kappa/4} > 1$, $1 - 16\pi^2 2^{-\kappa/4} < 0 \le \prod_v \mathcal{B}_{\kappa, v}^{\mathrm{pair}}$ holds trivially), we obtain $\prod_{v \in \mathcal{U}_\kappa^{1/2}(2)} \mathcal{B}_{\kappa, v}^{\mathrm{pair}}(q_\kappa^{\mathrm{pair\text{-}adv}} 2^{A + E_v}) \ge 1 - Q_\kappa \cdot 16 \pi^2 2^{-3\kappa/4} \ge 1 - 8 \pi^2 2^{-\kappa/4} > 1 - 16 \pi^2 2^{-\kappa/4}$, proving (2.13). $\square$

---

## 3. Rational-shift invariance, Fejér–Parseval Rényi-$2$ bridge, and three-level coupled observable implications (F2-83-5)

### 3.1 Rational-shift invariance and Kolmogorov $0$–$1$ tail constancy of $\dim_{\mathrm{FS}}$ and $\mathrm{Dim}_{\mathrm{FS}}$

Because changing finitely many pool permutations in $\boldsymbol{\sigma} \in \Omega_\alpha$ shifts $U_b(\boldsymbol{\sigma})$ by an additive rational number whose denominator contains odd primes (not merely $b$-adic rationals), standard left-to-right finite-state transducers do not immediately cover unbounded right-to-left addition carries. We supply a direct five-line block-tag proof valid in every radix $g \ge 2$.

#### Lemma 3.1 (Rational-shift invariance of $\dim_{\mathrm{FS}}, \mathrm{Dim}_{\mathrm{FS}}$ and Kolmogorov $0$–$1$ tail constancy for $U_b(\boldsymbol{\sigma})$)
*Evidence label: `Paper proof` (inline proof using BHV 2005 / Case–Lutz 2021 Thm. 4.9 only for $\dim_{\mathrm{FS}} = \underline{h}_{\mathrm{blk}}, \mathrm{Dim}_{\mathrm{FS}} = \overline{h}_{\mathrm{blk}}$; finite $\le 2 Q$ block-tag congruence certified across $90$ cases in Check 5 of [`check_prime_crt_dyadic_progression.py`](check_prime_crt_dyadic_progression.py)).*

1. **Universal rational-shift invariance:** For **every** integer radix $g \ge 2$, **every** irrational $x \in \mathbb{R} \setminus \mathbb{Q}$, and **every** rational $r = \frac{a}{Q} \in \mathbb{Q}$ ($a \in \mathbb{Z}, Q \in \mathbb{Z}_{\ge 1}$), every aligned block width $L \ge 1$ and prefix $m \ge L$ satisfy
   $$
   \Bigl| h_{g, L}^{\mathrm{al}}\bigl((x + r) \upharpoonright_m^{(g)}\bigr) - h_{g, L}^{\mathrm{al}}\bigl(x \upharpoonright_m^{(g)}\bigr) \Bigr|
   \;\le\; \frac{\log_g(2 Q)}{L}, \tag{3.1}
   $$
   and therefore $\dim_{\mathrm{FS}}(x + r; g) = \dim_{\mathrm{FS}}(x; g)$ and $\mathrm{Dim}_{\mathrm{FS}}(x + r; g) = \mathrm{Dim}_{\mathrm{FS}}(x; g)$.
2. **Kolmogorov $0$–$1$ tail constancy of $\dim_{\mathrm{FS}}(U_b; g)$ and $\mathrm{Dim}_{\mathrm{FS}}(U_b; g)$:** Fix any construction radix $b \ge 2$ and $\alpha \in [0, 1)$. For each integer radix $g \ge 2$, there exist **deterministic constants** $1 - \alpha \le d_{\mathrm{FS}}^*(b, \alpha; g) \le D_{\mathrm{FS}}^*(b, \alpha; g) \le 1$ such that $\mathbb{P}_\alpha$-almost surely
   $$
   \dim_{\mathrm{FS}}\bigl(U_b(\boldsymbol{\sigma}); g\bigr) = d_{\mathrm{FS}}^*(b, \alpha; g)
   \qquad \text{and} \qquad
   \mathrm{Dim}_{\mathrm{FS}}\bigl(U_b(\boldsymbol{\sigma}); g\bigr) = D_{\mathrm{FS}}^*(b, \alpha; g). \tag{3.2}
   $$
   *(Note that discrepancy $D^\pm(x; g)$ does **not** share invariance under non-$g$-adic rational addition $x \mapsto x + r$, e.g. $D^+(0; 2) = 1 \ne \frac{2}{3} = D^+(1/3; 2)$.)*

*Proof.*
(1) Put $y := x + r \in \mathbb{R} \setminus \mathbb{Q}$ (neither $\{x\}$ nor $\{y\}$ is a $g$-adic rational, so both have unique greedy base-$g$ expansions without $0^\omega$ or $(g - 1)^\omega$ tails) and $N_0 := \lfloor x + r \rfloor - \lfloor x \rfloor \in \mathbb{Z}$, so $\{y\} = \{x\} + r - N_0$. Fix $L \ge 1$. For each $t \ge 1$, the $t$-th aligned $L$-blocks $B_t(x), B_t(y) \in \Sigma_g^L$ satisfy $\mathrm{val}_g(B_t(x)) = \lfloor g^{t L} \{x\} \rfloor \bmod g^L$ and $\mathrm{val}_g(B_t(y)) = \lfloor g^{t L} \{y\} \rfloor \bmod g^L$. Write $g^{s L} a = q_s Q + \rho_s$ with $q_s \in \mathbb{Z}$ and $\rho_s := (g^{s L} a) \bmod Q \in \{0, 1, \dots, Q - 1\}$ ($s \ge 0$). Multiplying $g^{(t - 1) L} a = q_{t - 1} Q + \rho_{t - 1}$ by $g^L$ gives $\lfloor g^{t L} r \rfloor = q_t = g^L q_{t - 1} + \lfloor g^L \rho_{t - 1} / Q \rfloor$. Since $0 < \{g^{t L} \{x\}\} < 1$ and $0 \le \rho_t / Q < 1$, their sum lies in $(0, 2)$, so $c_t := \bigl\lfloor \{g^{t L} \{x\}\} + \frac{\rho_t}{Q} \bigr\rfloor \in \{0, 1\}$ and
$$
\mathrm{val}_g\bigl(B_t(y)\bigr)
\;\equiv\; \mathrm{val}_g\bigl(B_t(x)\bigr) + \left\lfloor \frac{g^L \rho_{t - 1}}{Q} \right\rfloor + c_t \pmod{g^L}. \tag{3.3}
$$
Thus the state tag $\tau_t := (\rho_{t - 1}, c_t) \in \{0, \dots, Q - 1\} \times \{0, 1\}$ takes at most $2 Q$ values, and given $\tau_t$, $B_t(x)$ and $B_t(y)$ determine one another bijectively. For $m \ge L$ ($q := \lfloor m / L \rfloor \ge 1$) and $T \sim \mathrm{Unif}(\{1, \dots, q\})$, base-$g$ Shannon entropy satisfies $H_g(B_T(x)) \le H_g(B_T(x), \tau_T) = H_g(B_T(y), \tau_T) \le H_g(B_T(y)) + H_g(\tau_T) \le H_g(B_T(y)) + \log_g(2 Q)$ and symmetrically $H_g(B_T(y)) \le H_g(B_T(x)) + \log_g(2 Q)$; dividing by $L$ gives (3.1). Taking $\liminf_{m \to \infty}$ and $\limsup_{m \to \infty}$ and then $\inf_{L \ge 1}$ (`GF-600` §2.2 / Case–Lutz `arXiv:2109.14574v1` Thm. 4.9) yields $\dim_{\mathrm{FS}}(x + r; g) = \dim_{\mathrm{FS}}(x; g)$ and $\mathrm{Dim}_{\mathrm{FS}}(x + r; g) = \mathrm{Dim}_{\mathrm{FS}}(x; g)$.

(2) By `GF-600` Theorem 2.2(2), $\Omega_\alpha^* := \{\boldsymbol{\sigma} \in \Omega_\alpha : U_b(\boldsymbol{\sigma}) \notin \mathbb{Q}\}$ has $\mathbb{P}_\alpha(\Omega_\alpha^*) = 1$. If $\boldsymbol{\sigma}, \boldsymbol{\sigma}' \in \Omega_\alpha$ agree on all pools $(k, u)$ beyond any finite threshold, they differ on only finitely many slots $1 \le j \le J_0$, so $U_b(\boldsymbol{\sigma}') - U_b(\boldsymbol{\sigma}) = \sum_{j = 1}^{J_0} b^{-S_{j - 1}}(\frac{b^{k_j - 1}}{p_j(\boldsymbol{\sigma}')} - \frac{b^{k_j - 1}}{p_j(\boldsymbol{\sigma})}) \in \mathbb{Q}$. Hence $\Omega_\alpha^*$ is a tail event and, by (1), $\boldsymbol{\sigma} \mapsto \mathbf{1}_{\Omega_\alpha^*}(\boldsymbol{\sigma}) \dim_{\mathrm{FS}}(U_b(\boldsymbol{\sigma}); g)$ and $\boldsymbol{\sigma} \mapsto \mathbf{1}_{\Omega_\alpha^*}(\boldsymbol{\sigma}) \mathrm{Dim}_{\mathrm{FS}}(U_b(\boldsymbol{\sigma}); g)$ are tail-measurable with respect to the independent pool coordinates $(\sigma_{k, u})_{k, u}$. Kolmogorov's $0$–$1$ law and `GF-600` Theorem 2.2(2) ($\ge 1 - \alpha$ a.s.) yield (3.2). $\square$

---

### 3.2 Fejér–Parseval Rényi-$2$ word-collision inequality

In `GF-607` Theorem 2.3(2), the weighted $\ell^1$ mode premise (2.13) across all $L \ge 1$ forced every fixed mode $\widetilde{\mathcal{W}}_N(h; U_2) \to 0$ as $L \to \infty$ (hence full normality). To obtain an intermediate dimension bridge to $\dim_{\mathrm{FS}} > 1/2$ or $\mathrm{Dim}_{\mathrm{FS}} > 1/2$ that **does not** require $\mathcal{W}_N(1; x) \to 0$ or simple normality, we bound the Rényi-$2$ word-collision sum via discrete Fourier orthogonality of degree-$2^L$ Fejér translates.

#### Proposition 3.2 (Fejér–Parseval Rényi-$2$ word-collision inequality and Cesàro $\ell^2$ dimension bridge)
*Evidence label: `Paper proof` (certified across $L \in \{2, 3, 4\}$ in Check 5 of [`check_prime_crt_dyadic_progression.py`](check_prime_crt_dyadic_progression.py)).*

1. **Exact finite Fejér–Parseval word-collision bound:** For every $x \in \mathbb{R} \setminus \mathbb{Q}$, every block length $L \in \mathbb{Z}_{\ge 1}$ ($M := 2^L$), and every prefix $N \in \mathbb{Z}_{\ge 1}$, the empirical sliding $L$-word frequencies $f_N(x; w) = \frac{1}{N} \sum_{n = 0}^{N - 1} \mathbf{1}_{I_w^{(2)}}(\{2^n x\})$ satisfy
   $$
   \sum_{w \in \Sigma_2^L} f_N(x; w)^2
   \;\le\; \frac{\pi^4}{16 \cdot 2^L} \left(1 + 4 \sum_{h = 1}^{2^L - 1} \left(1 - \frac{h}{2^L}\right)^2 \bigl|\mathcal{W}_N(h; x)\bigr|^2\right). \tag{3.4}
   $$
2. **Cesàro $\ell^2$ mode decay implies $\mathrm{Dim}_{\mathrm{FS}} \ge \beta$ and $\dim_{\mathrm{FS}} \ge \beta$ without mode-by-mode vanishing:** Fix $\beta \in (0, 1]$ and $x \in \mathbb{R} \setminus \mathbb{Q}$:
   - If $\liminf_{N \to \infty} \frac{1}{2^L} \sum_{h = 1}^{2^L - 1} |\mathcal{W}_N(h; x)|^2 \le C_* \, 2^{-\beta L}$ for all $L \ge 1$ ($C_* < \infty$), then **$\mathrm{Dim}_{\mathrm{FS}}(x; 2) \ge \beta$**.
   - If $\limsup_{N \to \infty} \frac{1}{2^L} \sum_{h = 1}^{2^L - 1} |\mathcal{W}_N(h; x)|^2 \le C_* \, 2^{-\beta L}$ for all $L \ge 1$, then **$\dim_{\mathrm{FS}}(x; 2) \ge \beta$** *(satisfied, for example, by any normal-in-Bernoulli$(3/4)$ sequence, which is not simply normal and has $|\mathcal{W}_N(1; x)| \not\to 0$ yet satisfies $\dim_{\mathrm{FS}}(x; 2) \ge 3 - \log_2 5 > 0.678 > 1/2$)*.

*Proof.*
(1) Identify $w \in \Sigma_2^L$ with $\mathrm{val}_2(w) \in \{0, \dots, M - 1\}$ ($M = 2^L$) and set $\theta_w := \frac{w + 1/2}{M}$. Every $t \in I_w^{(2)} = [\frac{w}{M}, \frac{w + 1}{M})$ satisfies $\|t - \theta_w\|_{\mathbb{T}} \le \frac{1}{2 M}$, where Fejér's kernel $K_M(u) = \sum_{|h| < M} (1 - \frac{|h|}{M}) e(h u) = \frac{\sin^2(\pi M u)}{M \sin^2(\pi u)} \ge 0$ ($K_M(0) = M$) satisfies $K_M(u) \ge \frac{4}{\pi^2} M$ by $\sin(\pi M \|u\|_{\mathbb{T}}) \ge 2 M \|u\|_{\mathbb{T}}$ and $\sin(\pi \|u\|_{\mathbb{T}}) \le \pi \|u\|_{\mathbb{T}}$. Thus $0 \le \mathbf{1}_{I_w^{(2)}}(t) \le \frac{\pi^2}{4 M} K_M(t - \theta_w)$ for all $t \in \mathbb{T}$. Averaging over $t = \{2^n x\}$ ($0 \le n < N$) gives $0 \le f_N(x; w) \le \frac{\pi^2}{4 M} \sum_{|h| < M} a_h e(-h \theta_w)$ with $a_h := (1 - \frac{|h|}{M}) \mathcal{W}_N(h; x)$ ($a_{-h} = \overline{a_h}$, $a_0 = 1$). Since $|h' - h| \le 2 M - 2 < 2 M$,
$$
\sum_{w = 0}^{M - 1} e\!\left((h' - h) \frac{w + 1/2}{M}\right)
= e\!\left(\frac{h' - h}{2 M}\right) \sum_{w = 0}^{M - 1} e\!\left(\frac{(h' - h) w}{M}\right)
= \begin{cases}
M, & \text{if } h' = h, \\
-M, & \text{if } h' - h = \pm M, \\
0, & \text{otherwise}.
\end{cases}
$$
Squaring and summing over $w = 0, \dots, M - 1$, then pairing $h = r$ with $h = r - M$ ($1 \le r \le M - 1$) via $|a_r|^2 + |a_{r - M}|^2 - a_{r - M}\overline{a_r} - a_r \overline{a_{r - M}} = |a_r - a_{r - M}|^2 \le 2(|a_r|^2 + |a_{r - M}|^2) = 4 |a_r|^2$, yields
$$
\sum_{w = 0}^{M - 1} f_N(x; w)^2
\;\le\; \frac{\pi^4}{16 M^2} \cdot M \left(|a_0|^2 + \sum_{r = 1}^{M - 1} \bigl|a_r - a_{r - M}\bigr|^2\right)
\;\le\; \frac{\pi^4}{16 M} \left(1 + 4 \sum_{h = 1}^{M - 1} \left(1 - \frac{h}{M}\right)^2 \bigl|\mathcal{W}_N(h; x)\bigr|^2\right),
$$
proving (3.4).

(2) For any prefix $m \ge L$ ($q := \lfloor m / L \rfloor \ge 1$, $N := m - L + 1$), `GF-607` eq. (2.12) gives $\frac{c_w^{\mathrm{al}}(x \upharpoonright_m^{(2)})}{q} \le L f_N(x; w)$, while Jensen's inequality on $-\log_2$ gives $L \cdot h_{2, L}^{\mathrm{al}}(x \upharpoonright_m^{(2)}) = -\sum_w p_w^{\mathrm{al}} \log_2 p_w^{\mathrm{al}} \ge -\log_2 \sum_w (p_w^{\mathrm{al}})^2 \ge -\log_2\bigl(L^2 \sum_w f_N(x; w)^2\bigr)$. Since $2^{-L} \le 2^{-\beta L}$ for $\beta \le 1$, (3.4) bounds $\liminf_{m \to \infty} L^2 \sum_w f_{m - L + 1}(x; w)^2 \le \frac{\pi^4}{16}(1 + 4 C_*) L^2 2^{-\beta L}$ under the $\liminf$ premise (and $\limsup$ under the $\limsup$ premise); dividing $-\log_2$ by $L$ and letting $L \to \infty$ proves both conclusions. $\square$

---

### 3.3 All-cut partial-pool second-moment bound and three strictly distinct coupled shift-averaged observable theorems

We now connect the coupled shift-averaged dyadic progression $\mathcal{A}_{k - 1}(q; L)$ of (2.8) to digit, discrepancy, finite-state dimension, and normality observables across **all** cuts $N \to \infty$ (including partial pools and partial classes), strictly distinguishing fixed-bandwidth hypotheses, Cesàro dimension hypotheses, and full-normality hypotheses.

#### Theorem 3.3 (Coupled shift-averaged second-moment bound, three-level observable implications, and strict separation controls)
*Evidence label: `Paper proof` (unconditional proof of clauses (1)–(3) and of the $x_{\mathrm{alt}}$ / CRT-spike separation controls in clause (4); conclusions under $(\mathrm{SAD}_{H_0})$, $(\mathrm{SAD}_{\mathrm{Ces}}(\beta))$, and $(\mathrm{SAD}_{\mathrm{all}})$ are `Conditional` on those explicit coupled shift-averaged hypotheses, which remain `Open` unconditionally).*

1. **All-cut coupled second-moment reduction to macroscopic shift averages (retaining partial pools and partial classes):** For every mode $h \in \mathbb{Z} \setminus \{0\}$, every cut $N \ge 16$ (setting $k_0(N) := \max(5, \lfloor \frac{1}{2} \log_2 N \rfloor)$ and active class $K(N) := k_{J(N)}$), and every lag window $2 \le W \le \lfloor (\log_2 N)^3 \rfloor$,
   $$
   \mathbb{E}_{\mathbb{P}_{1/2}}\Bigl[\bigl|\widetilde{\mathcal{W}}_N(h; U_2)\bigr|^2\Bigr]
   \;\le\; \frac{2}{W}
   + 4 \max_{1 \le d \le W - 1} \;\max_{\substack{k_0(N) \le k \le K(N) \\ \lfloor 2^k / k^5 \rfloor \le k m_k}} \;\max_{\lfloor 2^k / k^5 \rfloor \le L \le k m_k} \mathcal{A}_{k - 1}\!\left(|h|(2^d - 1);\, L\right)
   + \mathcal{E}_{\mathrm{cut}}(N), \tag{3.5}
   $$
   where the deterministic cut/boundary remainder $\mathcal{E}_{\mathrm{cut}}(N)$ (absorbing early classes $k < k_0(N)$, class-straddling lags, and any early partial-pool / partial-class active cut with $N - S_{M_{K(N) - 1}} - d < \lfloor 2^{K(N)} / K(N)^5 \rfloor$) satisfies $\mathcal{E}_{\mathrm{cut}}(N) = O\bigl((\log N)^{-5}\bigr)$ uniformly in $h$ and $W \le \lfloor (\log_2 N)^3 \rfloor$. *(Notice that every tested length $L \ge \lfloor 2^k / k^5 \rfloor$ in (3.5) exceeds $\max \mathcal{P}_{k - 1}(2) < 2^{k - 1}$ for all $k \ge 30$.)*
2. **Three strictly distinct coupled shift-averaged hypotheses and proved observable implications:**
   - **Level I · Fixed-bandwidth coupled shift-averaged hypothesis $(\mathrm{SAD}_{H_0})$ ($H_0 \in \mathbb{Z}_{\ge 1}$ fixed):**
     > **$(\mathrm{SAD}_{H_0})$:** *For the finite mode set $1 \le h \le H_0$, $\max_{1 \le h \le H_0} \max_{1 \le d < k^3} \max_{\lfloor 2^k / k^5 \rfloor \le L \le k m_k} \mathcal{A}_{k - 1}(h(2^d - 1); L) = O_{H_0}(k^{-3})$ as $k \to \infty$.*

     **If $(\mathrm{SAD}_{H_0})$ holds**, then $\mathbb{P}_{1/2}$-almost surely across **all** cuts $N \to \infty$ (including partial pools and partial classes), $\lim_{N \to \infty} \mathcal{W}_N(h; U_2(\boldsymbol{\sigma})) = 0$ for all $1 \le |h| \le H_0$, and consequently
     $$
     D^+\bigl(U_2(\boldsymbol{\sigma}); 2\bigr) \;\le\; \frac{\sqrt{2}}{\sqrt{H_0 + 1}}, \qquad
     \underline{f}\bigl(U_2(\boldsymbol{\sigma}); w\bigr) \;\ge\; 2^{-L} - \frac{\sqrt{2}}{\sqrt{H_0 + 1}} \quad (\forall w \in \Sigma_2^L). \tag{3.6}
     $$
     In particular, already at **$H_0 = 8$**, $(\mathrm{SAD}_8)$ implies $\mathbb{P}_{1/2}$-almost surely **$D^+(U_2(\boldsymbol{\sigma}); 2) \le \frac{\sqrt{2}}{3} < 0.471405 < \frac{1}{2} < 1$** ($U_2(\boldsymbol{\sigma}) \notin K_2$) and strictly positive lower binary digit densities $\underline{f}(U_2(\boldsymbol{\sigma}); 0), \underline{f}(U_2(\boldsymbol{\sigma}); 1) \ge \frac{1}{2} - \frac{\sqrt{2}}{3} > \frac{1}{35} > 0$.
   - **Level II · Cesàro scale-by-scale coupled shift-averaged hypothesis $(\mathrm{SAD}_{\mathrm{Ces}}(\beta))$ ($\beta \in (\frac{1}{2}, 1]$):**
     > **$(\mathrm{SAD}_{\mathrm{Ces}}(\beta))$:** *There exists $C_* < \infty$ such that for every $L \in \mathbb{Z}_{\ge 1}$ (putting $W_L := \lceil 2^{\beta L} \rceil$), $\limsup_{k \to \infty} \frac{1}{2^L} \sum_{h = 1}^{2^L - 1} \max_{1 \le d < W_L} \max_{\lfloor 2^k / k^5 \rfloor \le L' \le k m_k} \mathcal{A}_{k - 1}(h(2^d - 1); L') \le C_* \, 2^{-\beta L}$.*

     **If $(\mathrm{SAD}_{\mathrm{Ces}}(\beta))$ holds**, then **$\mathrm{Dim}_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2) \ge \beta > \frac{1}{2}$ $\mathbb{P}_{1/2}$-almost surely** (via Fatou's lemma and Lemma 3.1(2)'s Kolmogorov $0$–$1$ tail constancy, requiring zero decay rate in $N$ at fixed $L$).
   - **Level III · All-mode coupled shift-averaged hypothesis $(\mathrm{SAD}_{\mathrm{all}})$:**
     > **$(\mathrm{SAD}_{\mathrm{all}})$:** *For every fixed integer $h \ge 1$, $\max_{1 \le d < k^3} \max_{\lfloor 2^k / k^5 \rfloor \le L \le k m_k} \mathcal{A}_{k - 1}(h(2^d - 1); L) = O_h(k^{-3})$ as $k \to \infty$.*

     **If $(\mathrm{SAD}_{\mathrm{all}})$ holds**, then $\mathbb{P}_{1/2}$-almost surely $U_2(\boldsymbol{\sigma})$ is **normal in base $2$** ($D_N(U_2(\boldsymbol{\sigma}); 2) \to 0$ across **all** cuts $N \to \infty$, including partial pools and partial classes) and satisfies **$\dim_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2) = \mathrm{Dim}_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2) = 1 > \frac{1}{2}$**.
3. **Strict weakening relative to Phase 82's $(\mathrm{UDG}_A)$ (CRT-spike tolerance):** Phase 82's pointwise Hypothesis $(\mathrm{UDG}_A)$ implies $(\mathrm{SAD}_{\mathrm{all}})$ (hence $(\mathrm{SAD}_{H_0})$ for all $H_0$ and $(\mathrm{SAD}_{\mathrm{Ces}}(1))$), whereas $(\mathrm{SAD}_{\mathrm{all}})$ remains valid even if on every class $k$ and lag $d$ up to $O_h(2^k / k^8)$ exceptional shifts $A \in \{0, \dots, L - 1\}$ suffer complete simultaneous CRT alignment $\prod_{v \in \mathcal{U}_{k - 1}^{1/2}(2)} |\Psi_{k - 1, v}(h(2^d - 1) 2^{A + E_v})| = 1$.
4. **Explicit irrational separation control between Level I ($H_0 = 8$) and simple/full normality or $\dim_{\mathrm{FS}} > 0$:** Let $w_{11} := \mathtt{0001011101} \in \Sigma_2^{10}$ ($\mathrm{val}_2(w_{11}) = 93 = \frac{2^{10} - 1}{11}$, the binary period of $\frac{1}{11}$), and concatenate $B_n := w_{11}^{10 n} (0^{10})^n$ ($|B_n| = 110 n$) across $n = 1, 2, \dots$ to define $x_{\mathrm{alt}} := 0.B_1 B_2 B_3 \cdots_2 \in (0, 1)$. Then $x_{\mathrm{alt}} \notin \mathbb{Q}$ is **irrational** and satisfies across **all** cuts $N \to \infty$:
   - $\lim_{N \to \infty} \mathcal{W}_N(h; x_{\mathrm{alt}}) = 0$ for **all** $11 \nmid h$ (in particular **exact zero** on all $1 \le |h| \le 10$, satisfying Level I's Weyl conclusion through $H_0 = 10$), and $D^-(x_{\mathrm{alt}}; 2) = D^+(x_{\mathrm{alt}}; 2) = \frac{1}{11} < \frac{\sqrt{2}}{3} < \frac{1}{2} < 1$;
   - **yet** $\lim_{N \to \infty} \mathcal{W}_N(11; x_{\mathrm{alt}}) = 1 \ne 0$, $\lim_{N \to \infty} f_N(x_{\mathrm{alt}}; 1) = \frac{5}{11} \ne \frac{1}{2}$ (**not simply normal**), $x_{\mathrm{alt}}$ is **not disjunctive**, and **$\dim_{\mathrm{FS}}(x_{\mathrm{alt}}; 2) = \mathrm{Dim}_{\mathrm{FS}}(x_{\mathrm{alt}}; 2) = 0$**.

*Proof.*
(1) Recall `GF-607` eq. (2.16) (obtained by applying Cauchy–Schwarz to zero-extended length-$W$ windows, expanding the square, and taking $\mathbb{E}_{\mathbb{P}_{1/2}}[\cdot]$ before taking absolute values):
$$
\mathbb{E}_{\mathbb{P}_{1/2}}\Bigl[\bigl|\widetilde{\mathcal{W}}_N(h; U_2)\bigr|^2\Bigr]
\;\le\; \frac{2}{W} + \frac{4}{N W} \sum_{d = 1}^{W - 1} \sum_{t = 0}^{N - 1 - d} \Bigl|\mathbb{E}_{\mathbb{P}_{1/2}}\bigl[z_{t + d} \overline{z_t}\bigr]\Bigr|. \tag{3.7}
$$
Fix $1 \le d \le W - 1$ and partition $\{0, 1, \dots, N - 1 - d\}$ by class $k = k(t) \in \{2, \dots, K(N)\}$ (noting `GF-607` Prop. 1.2(1) gives $k m_k \ge \frac{1}{6} 2^k$ for all $k \ge 2$, so $N > S_{M_{K(N) - 1}} \ge \frac{1}{12} 2^{K(N)}$ and $N \le S_{M_{K(N)}} < K(N) 2^{K(N)}$, whence $K(N) = \Theta(\log N)$):
- *Early classes $2 \le k < k_0(N)$:* $\sum_{k < k_0(N)} k m_k < k_0(N) 2^{k_0(N)} = O(\sqrt{N} \log N)$ shifts, contributing $O((\log N) / \sqrt{N})$ after dividing by $N$.
- *Class-straddling shifts ($t < S_{M_k} \le t + d$):* At most $d < W \le (\log_2 N)^3$ shifts per class boundary across $K(N) = O(\log N)$ classes, contributing $O((\log N)^4 / N)$.
- *Same-class shifts $t \in [S_{M_{k - 1}}, \min(N, S_{M_k}) - d)$ for $k_0(N) \le k \le K(N)$:* Here $A_t = t - S_{M_{k - 1}}$ runs over $\{0, 1, \dots, L_{k, N, d} - 1\}$ with $L_{k, N, d} := \max(0, \min(N, S_{M_k}) - S_{M_{k - 1}} - d) \le k m_k$.
  - For every **completed** class $k < K(N)$ (at large $N$), $L_{k, N, d} = k m_k - d \ge \frac{1}{6} 2^k - (\log_2 N)^3 \ge \lfloor 2^k / k^5 \rfloor$.
  - If the **single partial active class** $k = K(N)$ has $0 \le L_{K, N, d} < \lfloor 2^K / K^5 \rfloor$ (which covers any early partial-pool or first-slot cut in class $K$), bounding $|\mathbb{E}[z_{t + d} \overline{z_t}]| \le 1$ on those shifts contributes at most $\frac{L_{K, N, d}}{N} < \frac{2^K / K^5}{2^K / 12} = \frac{12}{K(N)^5} = O((\log N)^{-5})$.
  - On every remaining class $k \in [k_0(N), K(N)]$ with $\lfloor 2^k / k^5 \rfloor \le L_{k, N, d} \le k m_k$ (including macroscopic partial-pool cuts in $K(N)$), Proposition 2.1(1) eq. (2.5) sums over $A_t \in \{0, \dots, L_{k, N, d} - 1\}$ to at most $L_{k, N, d} \cdot \mathcal{A}_{k - 1}(|h|(2^d - 1); L_{k, N, d})$, and $\sum_k \frac{L_{k, N, d}}{N} \le 1$.

Combining these bounds in (3.7) proves (3.5).

(2) Under $(\mathrm{SAD}_{H_0})$, choose $W := \lfloor k_0(N)^3 \rfloor = \Theta((\log N)^3)$ (so $2 \le W \le \lfloor (\log_2 N)^3 \rfloor$ for large $N$, and $1 \le d \le W - 1 < k_0(N)^3 \le k^3$ holds for every $k \in [k_0(N), K(N)]$). Then (3.5) gives $\mathbb{E}_{\mathbb{P}_{1/2}}[|\widetilde{\mathcal{W}}_N(h; U_2)|^2] = O_{H_0}((\log N)^{-3})$ for each $1 \le h \le H_0$. Along $N_m := \lfloor \exp(m^{3/4}) \rfloor$, Markov's inequality gives $\sum_{m \ge 1} \mathbb{P}_{1/2}(|\widetilde{\mathcal{W}}_{N_m}(h; U_2)| > m^{-1/4}) \ll_{H_0} \sum_{m \ge 1} m^{-7/4} < \infty$, so First Borel–Cantelli, interpolation $|N \widetilde{\mathcal{W}}_N - N_m \widetilde{\mathcal{W}}_{N_m}| \le N_{m + 1} - N_m = O(m^{-1/4} N_m)$ across **all** $N \in [N_m, N_{m + 1}]$ (covering every partial pool and unfinished slot), and uniform tail elimination (`GF-600` Thm. 3.1(2)) yield $\lim_{N \to \infty} \mathcal{W}_N(h; U_2) = 0$ ($\forall 1 \le |h| \le H_0$) $\mathbb{P}_{1/2}$-a.s.; `GF-607` Theorem 2.3(1) eq. (2.11) then gives (3.6).

Under $(\mathrm{SAD}_{\mathrm{Ces}}(\beta))$, fix any $L \ge 1$ and apply (3.5) at $W = W_L = \lceil 2^{\beta L} \rceil$ (for $N$ large enough that $\lfloor (\log_2 N)^3 \rfloor \ge W_L$): averaging over $1 \le h \le 2^L - 1$ gives $\limsup_{N \to \infty} \mathbb{E}_{\mathbb{P}_{1/2}}[\frac{1}{2^L} \sum_{h = 1}^{2^L - 1} |\widetilde{\mathcal{W}}_N(h; U_2)|^2] \le (2 + 4 C_*) 2^{-\beta L}$. Since $|\mathcal{W}_N(h; U_2) - \widetilde{\mathcal{W}}_N(h; U_2)| = O_L(1 / \log N) \to 0$ uniformly on $\Omega_{1/2}$, Fatou's lemma yields $\mathbb{E}_{\mathbb{P}_{1/2}}[\liminf_{N \to \infty} \frac{1}{2^L} \sum_{h = 1}^{2^L - 1} |\mathcal{W}_N(h; U_2)|^2] \le (2 + 4 C_*) 2^{-\beta L}$. By Markov's inequality along $L \ge 1$, $\sum_{L = 1}^\infty \mathbb{P}_{1/2}\bigl(\liminf_{N \to \infty} \frac{1}{2^L} \sum_{h = 1}^{2^L - 1} |\mathcal{W}_N(h; U_2)|^2 > L^2 (2 + 4 C_*) 2^{-\beta L}\bigr) \le \sum_{L = 1}^\infty L^{-2} < \infty$, so First Borel–Cantelli and Proposition 3.2(2) (noting $-\frac{1}{L}\log_2(L^2) \to 0$) prove $\mathrm{Dim}_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2) \ge \beta$ $\mathbb{P}_{1/2}$-almost surely (matching Lemma 3.1(2)'s constant $D_{\mathrm{FS}}^*(2, 1/2; 2) \ge \beta$).

Under $(\mathrm{SAD}_{\mathrm{all}})$, applying the $(\mathrm{SAD}_{H_0})$ argument at each fixed $h \in \mathbb{Z}_{\ge 1}$ and intersecting countable probability-$1$ events gives $\lim_{N \to \infty} \mathcal{W}_N(h; U_2(\boldsymbol{\sigma})) = 0$ for all $h \in \mathbb{Z} \setminus \{0\}$ $\mathbb{P}_{1/2}$-a.s., hence base-$2$ normality by Weyl's criterion and $\dim_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2) = \mathrm{Dim}_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2) = 1$.

(3) Under $(\mathrm{UDG}_A)$, `GF-607` Theorem 2.3(3) bounds every summand $0 \le A < L$ of $\mathcal{A}_{k - 1}(h(2^d - 1); L)$ ($1 \le d < k^3$) by $\exp(-c' 2^{k/2} k^{-A - 1/2}) = O_h(k^{-3})$, giving $(\mathrm{SAD}_{\mathrm{all}})$. Conversely, altering up to $C_h 2^k / k^8$ summands $A \in \{0, \dots, L - 1\}$ to $1$ when $L \ge \lfloor 2^k / k^5 \rfloor$ increases $\mathcal{A}_{k - 1}(h(2^d - 1); L)$ by at most $\frac{C_h 2^k / k^8}{\lfloor 2^k / k^5 \rfloor} = O_h(k^{-3})$, preserving $(\mathrm{SAD}_{\mathrm{all}})$ while violating any pointwise bound $< 1$ on those shifts.

(4) For $x_{\mathrm{alt}}$, $93 \times 11 = 1023 = 2^{10} - 1$ gives $0.w_{11} w_{11} \cdots_2 = \frac{1}{11}$, and $x_{\mathrm{alt}}$ has infinitely many `1`s alongside arbitrarily long zero runs ($10 n + 3$ consecutive `0`s across $(0^{10})^n$ and the start of $B_{n + 1}$), so $x_{\mathrm{alt}} \notin \mathbb{Q}$. Set $T_n := \sum_{j = 1}^n 110 j = 55 n(n + 1)$. Fixing any buffer $R \in \mathbb{Z}_{\ge 1}$, on each block $B_j$ ($j > R$): the first $10 j - R$ copies of $w_{11}$ ($100 j - 10 R$ shifts $t$) match $\{2^r / 11\}$ ($r = (t - T_{j - 1}) \bmod 10$) to within $2^{-10 R}$; the first $j - R$ copies of $0^{10}$ ($10 j - 10 R$ shifts $t$) match $0$ to within $2^{-10 R}$; the $20 R$ buffered shifts per block contribute $O(R / j) \to 0$; and for $N \in [T_{n - 1}, T_n)$, the partial block $B_n$ has length $\le 110 n = O(1 / \sqrt{N}) \cdot N$. Letting $N \to \infty$ and then $R \to \infty$ shows that $\frac{1}{N} \sum_{t = 0}^{N - 1} \delta_{\{2^t x_{\mathrm{alt}}\}}$ converges weakly across **all** cuts $N \to \infty$ to $\nu_{\mathrm{mix}} := \frac{10}{11}\bigl(\frac{1}{10} \sum_{r = 0}^9 \delta_{\{2^r / 11\}}\bigr) + \frac{1}{11} \delta_0 = \frac{1}{11} \sum_{a = 0}^{10} \delta_{a / 11}$ (since $\mathrm{ord}_{11}(2) = 10$). Hence $\lim_{N \to \infty} \mathcal{W}_N(h; x_{\mathrm{alt}}) = \widehat{\nu}_{\mathrm{mix}}(h) = \mathbf{1}_{11 \mid h}$, $D^\pm(x_{\mathrm{alt}}; 2) = \sup_{J \subseteq \mathbb{T}} |\nu_{\mathrm{mix}}(J) - \lambda_{\mathbb{T}}(J)| = \frac{1}{11}$, and $f_N(x_{\mathrm{alt}}; 1) \to \frac{10 \cdot 5 + 1 \cdot 0}{110} = \frac{5}{11} \ne \frac{1}{2}$ (as $w_{11}$ has five `1`s). Finally, for any multiple $L = 10 \ell$ ($\ell \ge 1$), every aligned $10 \ell$-block of $x_{\mathrm{alt}}$ outside at most $2$ transition blocks per $B_j$ ($O(\sqrt{m})$ blocks among $\lfloor m / (10 \ell) \rfloor$) equals either $w_{11}^\ell$ or $0^{10 \ell}$, so $\limsup_{m \to \infty} h_{2, 10 \ell}^{\mathrm{al}}(x_{\mathrm{alt}} \upharpoonright_m^{(2)}) \le \frac{\log_2 2}{10 \ell} = \frac{1}{10 \ell} \to 0$ as $\ell \to \infty$, proving $\dim_{\mathrm{FS}}(x_{\mathrm{alt}}; 2) = \mathrm{Dim}_{\mathrm{FS}}(x_{\mathrm{alt}}; 2) = 0$. $\square$

---

## 4. Strict three-way separation: $\mathbb{P}_{1/2}$-typical pool permutations vs. increasing prime order vs. the Copeland–Erdős decimal (F2-83-6)

Nothing proved for $\mathbb{P}_{1/2}$-typical permutations transfers without separate proof to increasing prime order or to the Copeland–Erdős prime concatenation:

| Target | Definition & randomness | Irrationality & measure/support dimension | Base-$2$ / base-$10$ digit & entropy status | Exact boundary |
| --- | --- | --- | --- | --- |
| **1. $\mathbb{P}_{1/2}$-typical half-prefix prime-pool permutations $U_2(\boldsymbol{\sigma})$** | $U_2(\boldsymbol{\sigma}) = \sum_{j \ge 1} 2^{-S_{j - 1}} \frac{2^{k_j - 1}}{p_j(\boldsymbol{\sigma})}$, $\boldsymbol{\sigma} \sim \mathbb{P}_{1/2}$ on $\Omega_{1/2}$ ($\lfloor k/2 \rfloor$-prefix pools in natural pool order, uniform independent intra-pool permutations) | $U_2(\boldsymbol{\sigma}) \notin \mathbb{Q}$ $\mathbb{P}_{1/2}$-a.s.; $\dim_H(\mu_{1/2}) = \overline{\dim}_B(K_{1/2}) = \frac{1}{2}$ (`GF-600`), $T_2(K_{1/2}) \not\subseteq K_{1/2}$ (`GF-607`) | $\dim_{\mathrm{FS}}(U_2; g) = d_{\mathrm{FS}}^*(2, 1/2; g) \in [\frac{1}{2}, 1]$ and $\mathrm{Dim}_{\mathrm{FS}}(U_2; g) = D_{\mathrm{FS}}^*(2, 1/2; g) \in [\frac{1}{2}, 1]$ $\mathbb{P}_{1/2}$-a.s. (`Lem. 3.1`); conditional $D^+ \le \frac{\sqrt{2}}{3} < \frac{1}{2}$, $\mathrm{Dim}_{\mathrm{FS}} \ge \beta > \frac{1}{2}$, and base-$2$ normality under $(\mathrm{SAD}_8), (\mathrm{SAD}_{\mathrm{Ces}}(\beta)), (\mathrm{SAD}_{\mathrm{all}})$ (`Thm. 3.3`); unconditional $\dim_{\mathrm{FS}}(U_2; 2) > \frac{1}{2}$ and normality **`Open`** | Almost-sure statements hold on $\mathbb{P}_{1/2}$-full-measure sets and exclude any specified $\mathbb{P}_{1/2}$-null point. |
| **2. Deterministic increasing prime order $U_2^{\mathrm{nat}}$ ($\alpha = 1$)** | $U_2^{\mathrm{nat}} = \sum_{j \ge 1} 2^{-S_{j - 1}} \frac{2^{k_j - 1}}{p_j}$ with $2 = p_1 < 3 = p_2 < 5 = p_3 < \cdots$ ($\|\Omega_1\| = 1$, $\Psi_{k, u}^{(1)} \equiv 1$) | $\mathbb{P}_{1/2}(\{\boldsymbol{\sigma}^{\mathrm{nat}}\}) = \prod_{k, u} (m_{k, u}!)^{-1} = 0$ (already $\frac{1}{48}$ on $k \le 5$); irrationality **`Open`** | $0 \le \dim_{\mathrm{FS}}(U_2^{\mathrm{nat}}; 2) \le \mathrm{Dim}_{\mathrm{FS}}(U_2^{\mathrm{nat}}; 2) \le 1$; $\dim_{\mathrm{FS}} > 0$, $D^+(U_2^{\mathrm{nat}}; 2) < 1$, simple normality, and full normality in every base $g \ge 2$ all **`Open`** | All-shift Weyl average reduces modulo $O_h(1/\log N)$ to deterministic unit-term sums $\widetilde{\mathcal{W}}_N(h; U_2^{\mathrm{nat}})$ (`GF-600`, `GF-607`). |
| **3. Copeland–Erdős prime decimal ([`BC-48`](../../../docs/constants/bc-48.md))** | $0.23571113171923293137\ldots_{10}$ (direct base-$10$ digit concatenation of $p_1 < p_2 < \cdots$, **no** reciprocals and **zero** continuing tails) | Irrational (being base-$10$ normal, Copeland & Erdős 1946); transcendence **`Open`** | **Proved normal in base $10$** (hence in every $10^r$, $r \ge 1$, $\dim_{\mathrm{FS}}(\mathrm{CE}_{10}; 10) = 1$) by Copeland & Erdős (1946); normality in bases multiplicatively independent of $10$ (including **base $2$**) **`Open`** | *Fixed-roster identifier note:* In [`docs/benchmarks/classical-constants.toml`](../../../docs/benchmarks/classical-constants.toml), the Copeland–Erdős constant is **`BC-48`** (while **`BC-27`** is Euler's product $E_2 = \prod_{k \ge 1}(1 - 2^{-k}) \in K_2$, `GF-03`). Zero benchmark statuses change. |

---

## 5. Exact verification suite and remote Hail replay receipt (F2-83-6)

From the repository root (or inside an isolated temporary directory containing [`inputs.json`](inputs.json), [`check_prime_crt_dyadic_progression.py`](check_prime_crt_dyadic_progression.py), and [`expected_output.txt`](expected_output.txt)):

```sh
python3 -I -B notes/phase83/Primes/check_prime_crt_dyadic_progression.py
python3 -I -B -O notes/phase83/Primes/check_prime_crt_dyadic_progression.py
```

### Summary of finite certifications in Checks 1–6

- **Check 1 (CRT adversarial frequency obstruction):** Constructs the simultaneous odd coprime CRT integer $\xi_k^{(1)} \in [1, 2 D_k)$ ($\gcd(\xi_k^{(1)}, 2 D_k) = 1$) across all $18$ half-prefix pools ($16$ nonsingleton, including the $2$ Mersenne-prime pools $31 \in \mathcal{P}_{5, 3}$ and $127 \in \mathcal{P}_{7, 7}$) for $5 \le k \le 8$, certifying $\{\xi_k^{(1)} g_k(p)\} \in \{0, 1/p\}$ and separated `b_lo >= 1 - (pi_hi^2 / 2) * 4^(-(k - 1))` collapse of `GF-607`'s single-pair bound; runs the constructive $O(p)$ Dirichlet pigeonhole algorithm across all $373$ primes of $(k, r) \in \{(6, 2), (7, 2), (8, 3), (10, 3), (12, 4)\}$; and certifies full-pool odd-CRT witnesses $(6, 5)$ ($m = 3$, $|\Psi| \in [0.995433, 0.995434]$ vs. $|\Psi(1)| \le 0.35$), $(7, 4)$ ($m = 4$, $|\Psi| \in [0.948323, 0.948324]$ vs. $|\Psi(1)| \le 0.175$), and $(8, 14)$ ($m = 4$, $|\Psi| \in [0.980622, 0.980623]$ vs. $|\Psi(1)| \le 0.31$).
- **Check 2 (Abelian $(\mathbb{Z}/2\mathbb{Z})^{\lfloor m / 2 \rfloor}$-coset bound & Parseval rarity):** Certifies non-collision across $51$ disjoint $(\mathbb{Z}/2\mathbb{Z})^{\lfloor m / 2 \rfloor}$-cosets, exact two-sided Parseval brackets $\frac{1}{m!} \le \frac{1}{D_{k, u}}\sum_h |\Psi_{k, u}(h)|^2 \le 2^{-\lfloor m/2 \rfloor}$, separated `psi_hi <= coset_rhs_lo` $s$-pair cosine bounds across $12$ $(k, u, \xi)$ pairs, and multi-pool CRT Parseval products ($\frac{1}{12} \le \frac{1}{4}$ at $k = 6$; $\frac{1}{11520} \le \frac{1}{64}$ at $k = 7$).
- **Check 3 (Coupled partial-pool recurrence & global factorization):** Exhaustively certifies $5{,}328$ exact $\mathbb{Q}/\mathbb{Z}$ global coupled phase identities (2.3) (covering partial-pool cuts, mid-slot offsets, and class-straddling lags) and $6$ complex expectation factorizations (2.4) across all $48$ joint realizations of classes $2 \le k \le 5$ ($43$ bit positions); certifies $1{,}944$ exact active-pool $(\pi_{q_1 - 2}, \pi_{q_1 - 1})$ swap differences (2.6) on $(5, 2)$ and $(7, 6)$; and confirms decoupled Control A2 violates coupled pool-boundary transition on $48 / 48$ realizations.
- **Check 4 (Shift-averaged dyadic progression & $(2\kappa - 1)$-escape):** Certifies $294$ exact `Fraction` $(2\kappa - 1)$-shift binary-doubling escape windows across $5 \le \kappa \le 8$ under both $q = 1$ and simultaneous CRT $q_\kappa^{\mathrm{adv}}$; certifies per-pool defect sums $\ge 1 - \frac{1}{\sqrt{2}}$ and separated simplex-convexity upper bounds (2.12) across full and partial shift lengths ($\kappa = 5, L = 15$: $[0.201531, 0.201532] \le 0.970444$; $\kappa = 6, L = 18$: $[0.323212, 0.323213] \le 0.975370$); and certifies $\kappa = 8$ single-pair CRT persistence $> 9/10$ across $A = 0..7$ followed by escape $< 1/10$.
- **Check 5 (Observable bridges, Level I/II/III controls & three-way separation):** Certifies $90$ exact rational-shift $\le 2 Q$ block-tag congruences (3.3) across $r \in \{1/3, 2/5, 3/7\}$ and $L \in \{2, 3, 4\}$; certifies $3$ separated Fejér–Parseval Rényi-$2$ collision bounds (3.4) and root-of-unity alias orthogonality; certifies all arithmetic invariants of the Level I vs. Level III separation witness $x_{\mathrm{alt}}$ ($93 \times 11 = 2^{10} - 1$, $\mathrm{ord}_{11}(2) = 10$, $T_2$-invariance of $\nu_{\mathrm{mix}}$, modes $1..10 = 0$, mode $11 = 1$, $f_1 = 5/11 \ne 1/2$, $D = 1/11 < \sqrt{2}/3 < 1/2$, $\mathrm{Dim}_{\mathrm{FS}} = 0$); and verifies three-way prefix separation of $\mathbb{P}_{1/2}$ ($1/48$ on $k \le 5$), $U_2^{\mathrm{nat}}$, `BC-48` ($0.23571113171923293137$), and `BC-27` ($E_2$).
- **Check 6 (AST & LF purity self-audit):** Confirms `0` `ast.Assert` nodes, `0` `float` literals, `0` `float(...)` calls, `0` `ast.Div` `/` operators, and `0` CR bytes across `1313` lines and companion files.

### Remote Hail replay receipt

Replayed on `Hail` (`Linux 7.0.0-43-generic x86_64`, `Python 3.14.4`) via `ssh -o BatchMode=yes hail` on `2026-12-21` UTC inside an isolated `umask 077` temporary workspace (`mktemp -d /tmp/p83_F2.XXXXXX`, cleaned on `EXIT` via `trap` and confirmed absent on exit; zero WSL usage and `~/wave3b-timing` untouched):

| Command | Exit | stderr bytes | stdout bytes | `cmp -s` vs. `expected_output.txt` | Wall time | Output SHA-256 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `python3 -I -B check_prime_crt_dyadic_progression.py` | `0` | `0` | `1681` | `0` (exact match) | `7.491s` | `5fc10146fd67e292cd009c2213519ce352a9ee8eb69e1ad675d948bd40403844` |
| `python3 -I -B -O check_prime_crt_dyadic_progression.py` | `0` | `0` | `1681` | `0` (exact match) | `7.335s` | `5fc10146fd67e292cd009c2213519ce352a9ee8eb69e1ad675d948bd40403844` |

---

## 6. First missing lemma

To resolve any of the three unconditional targets at $\alpha = 1/2$ — strict upper discrepancy $D^+(U_2(\boldsymbol{\sigma}); 2) < 1$ (via $(\mathrm{SAD}_8)$), strict finite-state packing/Hausdorff dimension $> 1/2$ (via $(\mathrm{SAD}_{\mathrm{Ces}}(\beta))$), or $\mathbb{P}_{1/2}$-almost-sure base-$2$ normality (via $(\mathrm{SAD}_{\mathrm{all}})$) — the **exact first missing lemma** is:

> **First Missing Lemma (Short dyadic-orbit revisit bound across half-prefix prime-pool kernels):** *For fixed $h \in \mathbb{Z}_{\ge 1}$ (starting with $1 \le h \le 8$), lags $1 \le d < k^3$, and macroscopic intra-class shift windows $\lfloor 2^k / k^5 \rfloor \le L \le k m_k$ ($\kappa := k - 1$), improve the unconditional $(2\kappa - 1)$-block escape bound $\mathcal{A}_\kappa(h(2^d - 1); L) \le 1 - \frac{1 - o(1)}{2\kappa - 1}$ of Theorem 2.2(1) to quantitative decay $\mathcal{A}_\kappa(h(2^d - 1); L) = O_h(k^{-3})$ (or Cesàro $\ell^2$ decay $O(2^{-\beta L})$ across $1 \le h < 2^L$, $1 \le d < \lceil 2^{\beta L}\rceil$ for $(\mathrm{SAD}_{\mathrm{Ces}}(\beta))$).*

Two concrete routes lead directly into this lemma without invoking decoupled boundary models or CRT-obstructed single-pair assumptions:
1. **Multi-block dyadic revisit bound on the CRT torus $\mathbb{Z}/D^*\mathbb{Z}$:** Bridge Theorem 2.2(1)'s single-block $(2\kappa - 1)$-shift escape and Proposition 1.2(3)'s full-torus Parseval rarity $\frac{1}{D^*} \sum_{\xi = 0}^{D^* - 1} \prod_{i = 1}^R |\Psi_{\kappa, v_i}(\xi 2^{E_{v_i}})|^2 \le 2^{-\sum_{i = 1}^R \lfloor m_{\kappa, v_i}/2 \rfloor}$ by bounding how many $(2\kappa - 1)$-shift blocks inside a single dyadic progression $\{q \cdot 2^A \bmod D^* : 0 \le A < L\}$ ($L \asymp 2^k$, $q = h(2^d - 1)$) can revisit the super-exponentially sparse CRT near-alignment locus across $R \asymp 2^{\kappa / 2}$ disjoint large pools.
2. **Full-permanent $(\mathbb{Z}/2\mathbb{Z})^{\lfloor m / 2 \rfloor}$-coset anti-concentration on large pools:** Bound the $s$-pair cosine-product average (1.7) across $s = \lfloor m_{\kappa, v} / 2 \rfloor \asymp \frac{2^{\kappa / 2}}{\kappa} \asymp \frac{\sqrt{p}}{\log p}$ disjoint adjacent pairs on large pools $v \in \mathcal{L}_\kappa(\tau_\kappa^{(0)})$ without assuming short-interval multiplicative-order lower bounds on $\mathrm{ord}_p(2^{2\kappa})$.
