# Phase 81 · Package C: How much prime order can be prescribed?

*Research and proof note for Phase 81, Package C — Wave 3 repair against [`reviews/phase81/C-review.md`](../../../reviews/phase81/C-review.md) ([dispatch](../../../docs/phase81-dispatch.md#c--how-much-prime-order-can-be-prescribed), [Phase 80 baseline `GF-595`](../../phase80/Primes/README.md), [finite Lean core](../../../NormalityChecker/Phase80PrimeOrder.lean)). Cross-model review is internal and is not independent human peer review. Finite cylinder enumerations, method-of-types counts, and certified rational-interval Fourier enclosures below verify finite instances only and never serve as asymptotic evidence ([evidence rules](../../../docs/research-objectives.md#evidence-labels)). Zero benchmark statuses change.*

**Companion verification files in this folder:**
- [`.gitattributes`](.gitattributes) — LF enforcement for `expected_output.txt` (`32` bytes, LF, SHA-256 `10296465d922a5a04970af1da5773e3db791bd3185189b0561cbdd668ff32205`).
- [`inputs.json`](inputs.json) — deterministic finite verification parameters (`1816` bytes, LF, SHA-256 `0c37dd0b9c6486379c77be83f3a483e01c334e1931b150fe35ecd777404c66b3`).
- [`check_prime_prefix_pools.py`](check_prime_prefix_pools.py) — pure Python standard-library exact `int` and `fractions.Fraction` checker (zero `assert` statements, zero floating-point literals or `float(...)` calls, zero `ast.Div` `/` operations; executes byte-identically under `python3 -I -B` and `python3 -I -B -O`; `64719` bytes, `1406` lines, LF, SHA-256 `719afe3ad36b9d136e79876d8166ec8082936accf0977e9591f97ca2057ec0e2`).
- [`expected_output.txt`](expected_output.txt) — byte-for-byte reference output (`2689` bytes, LF, SHA-256 `56416c745d028353e0e707489d3c523ce042601c4353406c98e2f6037f874bf6`).

---

## Summary of definitions, quantifier order, prior comparison, verdicts, and evidence labels

Fix an integer construction radix $b \in \mathbb{Z}_{\ge 2}$. Throughout, $\log$ denotes the natural logarithm, $\{t\} := t - \lfloor t \rfloor \in [0, 1)$, $e(t) := \exp(2 \pi i t)$, $\mathbb{T} := \mathbb{R}/\mathbb{Z}$ with canonical projection $\pi : \mathbb{R} \to \mathbb{T}$ ($\pi(t) := t \bmod 1$) and normalized Haar/Lebesgue measure $\lambda_{\mathbb{T}}$, and $\Sigma_g := \{0, 1, \dots, g - 1\}$ for any integer radix $g \ge 2$. For each integer $n \ge 1$, write $k_b(n) := 1 + \lfloor \log_b n \rfloor$ ($b^{k_b(n) - 1} \le n < b^{k_b(n)}$), and partition the rational primes $\mathbb{P} = \{2, 3, 5, \dots\}$ into base-$b$ digit-length classes
$$
\mathcal{P}_k(b) := \bigl\{p \in \mathbb{P} : b^{k-1} \le p < b^k\bigr\}, \qquad m_k := \bigl|\mathcal{P}_k(b)\bigr|, \qquad M_K := \sum_{k = 1}^{K} m_k = \pi(b^K - 1) \quad (M_0 := 0).
$$

**Prescribed $\lfloor \alpha k \rfloor$-prefix pool model ($\alpha \in [0, 1]$ and general schedules $0 \le s_k \le k$):**
For each digit-length class $k \ge 1$ and integer prefix length $0 \le s \le k$, define the consecutive base-$b$ prefix-pool index set and prefix map $u_{k, s} : [b^{k-1}, b^k) \cap \mathbb{Z} \to \mathcal{U}_{k, s}(b)$ by
$$
u_{k, s}(n) := \bigl\lfloor n \, b^{-(k - s)} \bigr\rfloor, \qquad
\mathcal{U}_{k, s}(b) := \begin{cases}
\{0\}, & \text{if } s = 0, \\
\bigl[b^{s - 1},\, b^s\bigr) \cap \mathbb{Z}, & \text{if } 1 \le s \le k,
\end{cases} \qquad
Q_{k, s}(b) := \bigl|\mathcal{U}_{k, s}(b)\bigr| = \begin{cases}
1, & \text{if } s = 0, \\
(b - 1) b^{s - 1}, & \text{if } 1 \le s \le k,
\end{cases}
$$
so $1 \le Q_{k, s}(b) \le b^s$ for **all** $0 \le s \le k$ (with $Q_{k, 0}(b) = 1 = b^0$ and strict $Q_{k, s}(b) < b^s$ whenever $s \ge 1$). Partition $\mathcal{P}_k(b)$ into consecutive prefix pools
$$
\mathcal{P}_k(b) = \bigsqcup_{u \in \mathcal{U}_{k, s}(b)} \mathcal{P}_{k, s, u}(b), \qquad
\mathcal{P}_{k, s, u}(b) := \mathcal{P}_k(b) \cap \bigl[u \, b^{k - s},\; (u + 1) b^{k - s}\bigr), \qquad
m_{k, s, u} := \bigl|\mathcal{P}_{k, s, u}(b)\bigr|.
$$
For fixed $\alpha \in [0, 1]$, set $s_k := \lfloor \alpha k \rfloor \in \{0, 1, \dots, k\}$ (writing $\mathcal{U}_k^\alpha(b) := \mathcal{U}_{k, \lfloor \alpha k \rfloor}(b)$, $Q_k^\alpha := Q_{k, \lfloor \alpha k \rfloor}(b)$, $\mathcal{P}_{k, u}^\alpha(b) := \mathcal{P}_{k, \lfloor \alpha k \rfloor, u}(b)$, $m_{k, u}^\alpha := m_{k, \lfloor \alpha k \rfloor, u}$). Keep the pools $\mathcal{P}_{k, u}^\alpha(b)$ in **natural increasing numerical order** of $(k, u)$, and permute primes independently and uniformly **only within each pool** (empty pools $m_{k, u}^\alpha = 0$ contribute $0! = 1$ empty tuple; singleton pools $m_{k, u}^\alpha = 1$ contribute $1! = 1$ deterministic prime):
$$
\Omega_\alpha := \prod_{k = 1}^{\infty} \prod_{u \in \mathcal{U}_k^\alpha(b)} \mathfrak{S}\bigl(\mathcal{P}_{k, u}^\alpha(b)\bigr), \qquad
\mathbb{P}_\alpha := \bigotimes_{k = 1}^{\infty} \bigotimes_{u \in \mathcal{U}_k^\alpha(b)} \mathrm{Unif}\Bigl(\mathfrak{S}\bigl(\mathcal{P}_{k, u}^\alpha(b)\bigr)\Bigr).
$$
Because $\Omega_\alpha \subseteq \Omega_0 = \prod_{k \ge 1} \mathfrak{S}(\mathcal{P}_k(b))$ preserves digit-length classes, every $\boldsymbol{\sigma} \in \Omega_\alpha$ induces an enumeration $(p_j)_{j \ge 1}$ of $\mathbb{P}$ with **deterministic** slot lengths $k_j = k_b(p_j)$ and cumulative digit offsets $S_j := \sum_{i = 1}^{j} k_i$ ($S_0 := 0$), defining the continuing reciprocal-prime real
$$
U_b(\boldsymbol{\sigma}) := \sum_{j = 1}^{\infty} b^{-S_{j - 1}} \frac{b^{k_j - 1}}{p_j}, \qquad
\mu_\alpha := \mathrm{Law}_{\mathbb{P}_\alpha}\bigl(\{U_b\}\bigr) \text{ on } [0, 1).
$$

**Prior work entering Phase 81:**
1. **Phase 80 continuing-reciprocal random orders ([`GF-595`](../../../docs/results.md#gf-595), [`Phase80PrimeOrder.lean`](../../../NormalityChecker/Phase80PrimeOrder.lean)):** Established exact reduced denominators $D_J = \mathrm{den}\bigl(b^{S_J} \alpha_J\bigr) = \prod_{1 \le j \le J, p_j \nmid b} p_j$ for the **shifted** partial sums $b^{S_J} \alpha_J$ on `Nodup` prime lists (unlike the unshifted partial sum $\alpha_J$, e.g. at $b = 2, (p_1, p_2) = (3, 2)$ where $\alpha_2 = 11/12$ vs. $2^4 \alpha_2 = 44/3$), strict two-sided finite continuing-tail bounds $\frac{1}{b} b^{-S_j} < \mathrm{Tail}_j < \tau_j b^{-S_j}$ ($\tau_j \in \{1, 1 + b^{-2}\}$, requiring nonempty `Nodup` prime tails in the Lean core, with the infinite-tail pass, unique circle lift, and all-offset circle branching cap `Lemma 2.2` on paper), and almost-sure absolute normality of $U_b$ under full intra-class permutations ($\alpha = 0$, cylinder bound $b^{-n + O_b(n \log \log n / \log n)}$) and under $s_k = \lfloor \sqrt{k} \rfloor$ leading-digit permutations (cylinder bound $b^{-n + O_b(n / \sqrt{\log n})}$). For linear prefix schedules $s_k = \max(1, \lfloor \theta k \rfloor)$ ($\theta \in (0, 1]$), `GF-595` Theorem 3.3(3) noted that class-end entropy loss grows as $(\theta - o(1)) k m_k$, degrading the cylinder upper bound toward exponent $1 - \theta$, without proving two-sided all-cut sharpness across mid-pool/partial-class cuts, characterizing the exact measure/support/finite-state dimensions for $0 < \alpha < 1$, or reducing the Weyl sums of deterministic natural prime order ($\alpha = 1$) to tail-free coupled mixed Fourier averages.
2. **Truncated reciprocal-prime blocks ([`GF-590`](../../../docs/results.md#gf-590), [`Phase78PrimeBlocks.lean`](../../../NormalityChecker/Phase78PrimeBlocks.lean)):** Dropping continuing tails after $k_j$ digits gives $C_b^{\mathrm{rec}}(\boldsymbol{\sigma}) = \sum_{j \ge 1} B_b(p_j) b^{-S_j}$, which is deterministically base-$b$ normal for **every** intra-class permutation $\boldsymbol{\sigma} \in \Omega_0$ (including $\alpha = 1$ natural order) because incoming fractional carries vanish identically across blocks.
3. **Decoupled moving-offset obstruction ([`BA-316`](../../../docs/barriers.md#ba-316)):** Showed that in natural order $U_b^{\mathrm{nat}}$, allowing arbitrary slot-by-slot offsets $\tilde{\Phi}_{j-1} = \{-b^{k_j - 1}/p_j\}$ forces at least $k_j - 1$ leading zeros per slot while breaking the single-real orbit recurrence ($4 y_1 - y_2 = 2/3 \notin \mathbb{Z}$ at $b = 2$ for the tail-included artificial remainders).
4. **Finite-state dimension and aligned block-entropy characterizations ([`notes/phase32/literature.md`](../../phase32/literature.md), [`GF-197`](../../../docs/results.md#gf-197), [`BA-234`](../../../docs/barriers.md#ba-234)):** Bourke–Hitchcock–Vinodchandran (*Theoret. Comput. Sci.* **349**, 2005, 392–406, §5, Theorems 5.4 & 5.10 for binary sequences, with §5 Theorem 5.3 on compression and §6 Theorem 6.1 on normality) and Case–Lutz (`arXiv:2109.14574v1`, §4, Theorem 4.9 stating both single-sequence aligned block-entropy identities for arbitrary finite alphabets $\Sigma_g$ by attribution to BHV 2005) equate finite-state Hausdorff dimension $\dim_{\mathrm{FS}}$ and strong finite-state packing dimension $\mathrm{Dim}_{\mathrm{FS}}$ with outer-$L$ limits (shown inline in §2.2 to equal $\inf_{L \ge 1}$) of $\liminf$ and $\limsup$ normalized aligned block Shannon entropy rates.

### Separate verdicts across the four Package C regimes and objectives

| Target / regime | Verdict | Evidence label | Exact scope & first remaining gap |
| --- | --- | --- | --- |
| **1. Two-sided all-cut cylinder law for $\lfloor \alpha k \rfloor$-prefix pools** ($0 \le \alpha \le 1$, all cuts $n \ge 3$) | **Sharp two-sided exponent $1 - \alpha$ PROVED unconditionally across ALL cuts $n \ge 3$** (including mid-pool draws, unfinished blocks, carry/wraparound, and empty/singleton pools) | `Lean-supported paper proof` (reusing `Phase80PrimeOrder` finite core; Wave 3 candidate signatures in §4.1) | Upper bound $\sup_{|\mathcal{C}| \le b^{-n}} \mathbb{P}_\alpha(\pi(U_b) \in \mathcal{C}) \le b^{-(1 - \alpha) n + C_b \frac{n \log \log n}{\log n}}$ ($C_b$ uniform in $\alpha \in [0, 1]$) and matching lower bound $\max_{w \in \Sigma_b^n} \mathbb{P}_\alpha(\{U_b\} \in I_w^{(b)}) \ge \frac{1}{2 |\mathcal{H}_{J(n)}^\alpha|} \ge b^{-(1 - \alpha) n - O_b(n / \log n)}$ (sharpened via Brun–Titchmarsh at fixed $\alpha \in [0, 1)$, without uniformity as $\alpha \uparrow 1$, to $+c_{b, \alpha} \frac{n \log \log n}{\log n}$). Small-pool density fluctuations do **not** disrupt the global $1 - \alpha$ exponent; finite cuts and abstract pool profiles with front-loaded singletons force active-class tree survival factor $1$ and conditional aligned-cell mass $\ge 1/2$ (Control 1C). |
| **2. Four-regime comparison** ($\alpha = 0$; sublinear $s_k = o(k)$; fixed $0 < \alpha < 1$; $\alpha = 1$) | **Complete regime classification PROVED** | `Lean-supported paper proof` | $\alpha = 0$ and any $0 \le s_k \le k$ with $s_k = o(k)$ give exponent $1$ and $\mathbb{P}$-a.s. absolute normality (`GF-595` recovered, including $s_k = 0$ classes); fixed $0 < \alpha < 1$ gives exact cylinder/Frostman/support exponent $1 - \alpha \in (0, 1)$ (leaving normality `Open`); $\alpha = 1$ collapses $\mathbb{P}_1$ to the deterministic point mass on $U_b^{\mathrm{nat}}$ (exponent $0$). |
| **3. Exact law/support dimensions vs. multi-radix typical digit-string dimensions** ($0 \le \alpha \le 1$, all radices $g \ge 2$) | **Exact lower & upper measure and support dimensions $= 1 - \alpha$ ($\forall \alpha \in [0, 1]$) AND a.s. multi-radix lower block-entropy / finite-state dimension $\ge 1 - \alpha$ ($\forall \alpha \in [0, 1), \forall g \ge 2$) PROVED** | `Paper proof` (inline method-of-types proof for $\underline{h}_{\mathrm{blk}} \ge 1 - \alpha$; `External input` BHV 2005 / Case–Lutz 2021 Thm. 4.9 for $\dim_{\mathrm{FS}} = \underline{h}_{\mathrm{blk}}$) | $\underline{\dim}_H(\mu_\alpha) = \overline{\dim}_H(\mu_\alpha) = \underline{\dim}_P(\mu_\alpha) = \overline{\dim}_P(\mu_\alpha) = \dim_H(\mathrm{supp}\,\mu_\alpha) = \dim_P(\mathrm{supp}\,\mu_\alpha) = \underline{\dim}_B(\mathrm{supp}\,\mu_\alpha) = \overline{\dim}_B(\mathrm{supp}\,\mu_\alpha) = 1 - \alpha$. For each fixed $\alpha \in [0, 1)$, $\mathbb{P}_\alpha$-a.s. $U_b \notin \mathbb{Q}$ and $\forall g \ge 2$, $1 - \alpha \le \underline{h}_{\mathrm{blk}}(U_b; g) = \dim_{\mathrm{FS}}(U_b; g) \le \mathrm{Dim}_{\mathrm{FS}}(U_b; g) \le 1$. Truncated $C_b^{\mathrm{rec}}$ separates support dimension $1 - \alpha$ from individual $\dim_{\mathrm{FS}} = 1$. Positive dimension $< 1$ implies **no** normality conclusion. *First remaining gap for $0 < \alpha < 1$:* whether $\dim_{\mathrm{FS}}(U_b; g) > 1 - \alpha$ (or $= 1$) a.s. |
| **4. Deterministic natural order $U_b^{\mathrm{nat}}$ ($\alpha = 1$) mixed Fourier test** | **Exact $O_{b, h}(1/\log N)$ Weyl reduction to tail-free coupled sums, intra-class triangular residue law, & classwise Haar-marginal non-cancellation control PROVED**; normality of $U_b^{\mathrm{nat}}$ remains **`Open`** | `Paper proof` (Weyl reduction, $\mathcal{I}_b(1) \ne 0$, triangular law, & controls); `Open` (normality of $U_b^{\mathrm{nat}}$) | Future tails beyond slot $j$ perturb the length-$N$ Weyl sum by $O_{b, h}(1/\log N)$. Zero-offset control has $\mathcal{M}_{b, k}(1, 0; \mathbf{0}) \to \mathcal{I}_b(1) \ne 0$ ($\forall b \ge 2$); `BA-316` gives $\mathcal{M} = 1$; rational control $\Phi_{j-1}^{\mathrm{haar}}$ is Weyl-equidistributed **classwise** (and at class ends) but **fails** full-sequence Weyl equidistribution at intra-class cuts (binary midpoint fraction $\to 2/3 \ne 1/2$), while forcing $100\%$ binary slot-start leading zeros and $\lim \mathrm{Im}\,\mathcal{M}_{2, k}(1, 0; \boldsymbol{\Phi}^{\mathrm{haar}}) \ge 3/16 > 0$. *Decisive open test:* all-shift coupled Weyl cancellation $\widetilde{\mathcal{W}}_N(h; U_b^{\mathrm{nat}}) \to 0$ across complete and partial classes. |

### Claim-by-claim ledger

| ID | Claim | Evidence label | Exact domain & quantifier order | External inputs |
| --- | --- | --- | --- | --- |
| **C81-1** | Prefix-pool geometry ($0 \le s \le k$, $1 \le Q_{k, s}(b) \le b^s$, geometric fiber cap $m_{k, s, u} \le b^{k - s}$, binary $s = 1$ zero-loss and $s = k - 1$ parity singleton collapse for $k \ge 3$), mid-pool falling-factorial/multinomial bounds, and uniform all-cut upper bound $\sup_{|\mathcal{C}| \le b^{-n}} \mathbb{P}_\alpha(\pi(U_b) \in \mathcal{C}) \le b^{-(1 - \alpha) n + C_b \frac{n \log \log n}{\log n}}$ with $C_b$ independent of $\alpha \in [0, 1]$, plus general $0 \le s_k \le k$ dichotomy (Lemma 1.1, Theorem 1.2). | `Lean-supported paper proof` | $\forall b \in \mathbb{Z}_{\ge 2},\ \exists C_b > 0,\ \forall \alpha \in [0, 1],\ \forall n \in \mathbb{Z}_{\ge 3},\ \forall$ arc $\mathcal{C} \subset \mathbb{T}$ with $|\mathcal{C}| \le b^{-n}$ (finite cleared inequality holds $\forall K, R \ge 1,\ 1 \le \ell \le K$ with zero external inputs) | Chebyshev's 1852 prime lower bound / PNT ($m_k \asymp_b b^k / k$, Montgomery & Vaughan 2007, Thm. 6.9, p. 179) for asymptotic $E_b(n)$ only; finite core reuses `Phase80PrimeOrder` |
| **C81-2** | Matching all-cut pigeonhole lower bound $\max_{w \in \Sigma_b^n} \mathbb{P}_\alpha(\{U_b\} \in I_w^{(b)}) \ge \frac{1}{2 |\mathcal{H}_{J(n)}^\alpha|} \ge \frac{1}{2} b^{-(1 - \alpha) n - (1 - \alpha)(K - \ell) - J(n)} = b^{-(1 - \alpha) n - O_b(n / \log n)}$ ($\forall \alpha \in [0, 1]$), sharp Brun–Titchmarsh second-order refinement $\ge b^{-(1 - \alpha) n + c_{b, \alpha} \frac{n \log \log n}{\log n}}$ (fixed $\alpha \in [0, 1)$, non-uniform as $\alpha \uparrow 1$), and pool-fluctuation controls 1A–1C isolating global geometric capacity vs. finite/abstract front-loaded singleton tree survival $= 1$ (Theorem 1.3, Proposition 1.4). | `Lean-supported paper proof` | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall \alpha \in [0, 1],\ \forall n \in \mathbb{Z}_{\ge 1}$ (finite bound); $n \to \infty$ asymptotic for fixed $(b, \alpha)$ | PNT ($J(n) = O_b(n/\log n)$); Montgomery & Vaughan (1973, Thm. 2, eq. (1.12), p. 121; 2007, Thm. 3.9, p. 90 & Notes p. 102) used **only** for the fixed-$\alpha$ $+c_{b, \alpha} \frac{n \log \log n}{\log n}$ second-order lower refinement |
| **C81-3** | Continuity of $\boldsymbol{\sigma} \mapsto \{U_b(\boldsymbol{\sigma})\} \in (0, 1)$, compactness identity $\mathrm{supp}(\mu_\alpha) = \{U_b(\Omega_\alpha)\}$, exact-dimensionality $\underline{d}_{\mu_\alpha}(x) = \overline{d}_{\mu_\alpha}(x) = 1 - \alpha$ ($\mu_\alpha$-a.e., with $\underline{d}_{\mu_\alpha}(x) \ge 1 - \alpha$ $\forall x \in [0, 1)$), subcritical Riesz $s$-energy, and exact equality $\underline{\dim}_H(\mu_\alpha) = \overline{\dim}_H(\mu_\alpha) = \underline{\dim}_P(\mu_\alpha) = \overline{\dim}_P(\mu_\alpha) = \dim_H(\mathrm{supp}\,\mu_\alpha) = \dim_P(\mathrm{supp}\,\mu_\alpha) = \underline{\dim}_B(\mathrm{supp}\,\mu_\alpha) = \overline{\dim}_B(\mathrm{supp}\,\mu_\alpha) = 1 - \alpha$ for all $\alpha \in [0, 1]$ (Theorem 2.1). | `Paper proof` | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall \alpha \in [0, 1]$ | Chebyshev / PNT (via C81-1 & C81-2); closed-hull Mass Distribution Principle, packing dimension inequality, & First Borel–Cantelli proved inline |
| **C81-4** | Inline method-of-types proof ($q! \prod_w c_w^{c_w} \le q^q \prod_w c_w!$) that for each fixed $\alpha \in [0, 1)$, $\mathbb{P}_\alpha$-a.s. $U_b \notin \mathbb{Q}$ and simultaneously across **all** integer radices $g \ge 2$ both aligned and sliding lower block-entropy rates satisfy $\ge 1 - \alpha$ for every width $L \ge 1$, hence $\underline{h}_{\mathrm{blk}}(U_b; g) = \dim_{\mathrm{FS}}(U_b; g) \ge 1 - \alpha$ and $\mathrm{Dim}_{\mathrm{FS}}(U_b; g) \ge 1 - \alpha$; separation of support dimension $1 - \alpha$ from individual $\dim_{\mathrm{FS}} = 1$ via $C_b^{\mathrm{rec}}$, and fully proved high-dimension simply nonnormal witnesses (Theorem 2.2, Proposition 2.3). | `Paper proof` (+ `External input` for $\dim_{\mathrm{FS}}$ aligned block-entropy identification) | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall \alpha \in [0, 1),\ \mathbb{P}_\alpha\bigl(U_b \notin \mathbb{Q} \land \forall g \in \mathbb{Z}_{\ge 2},\ \underline{h}_{\mathrm{blk}}(U_b; g) \ge 1 - \alpha\bigr) = 1$ | Chebyshev / PNT (via C81-1); Bourke–Hitchcock–Vinodchandran (2005, §5, Thms. 5.4 & 5.10) & Case–Lutz (`arXiv:2109.14574v1`, §4, Thm. 4.9) **only** to rewrite aligned $\underline{h}_{\mathrm{blk}}, \overline{h}_{\mathrm{blk}}$ as $\dim_{\mathrm{FS}}, \mathrm{Dim}_{\mathrm{FS}}$ |
| **C81-5** | Exact $O_{b, h}(1/\log N)$ all-shift Weyl reduction of $U_b^{\mathrm{nat}}$ ($\alpha = 1$) to tail-free coupled averages $\widetilde{\mathcal{W}}_N(h; U_b^{\mathrm{nat}})$ and class correlations $\mathcal{M}_{b, k}^{\mathrm{nat}}(h; r)$, closed-form intra-class triangular residue formula and persistent off-base prime residues, proof that $\mathcal{I}_b(1) \ne 0$ for every $b \ge 2$ (zero-offset control), and proof that the rational control $\Phi_{j-1}^{\mathrm{haar}}$ satisfies **classwise** Weyl equidistribution (while failing full-sequence equidistribution along midpoint cuts, binary proportion $\to 2/3 \ne 1/2$) yet forces $100\%$ binary slot-start leading zeros and $\lim_{k \to \infty} \mathrm{Im}\,\mathcal{M}_{2, k}(1, 0; \boldsymbol{\Phi}^{\mathrm{haar}}) \ge 3/16 > 0$ (Theorem 3.1, Proposition 3.2, Theorem 3.3). | `Paper proof` (normality of $U_b^{\mathrm{nat}}$ remains `Open`) | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall h \in \mathbb{Z} \setminus \{0\},\ \forall N \in \mathbb{Z}_{\ge 1}$ (finite Weyl bound); $k \to \infty$ limits for fixed $(b, h)$ | Prime Number Theorem with partial summation on $[b^{k-1}, b^k)$ |
| **C81-6** | Nine uncompiled Wave 3 Lean 4 candidate declarations (`2` definitions and `7` theorem signatures in `6` target groups, outside `Kernel-verified`) reusing `Phase80PrimeOrder`, and `1406`-line zero-float, zero-assert, zero-`Div` Python verification suite [`check_prime_prefix_pools.py`](check_prime_prefix_pools.py) replayed byte-identically on Hail under `python3 -I -B` and `python3 -I -B -O`. | `Finite certificate` | Bounded finite configurations in Checks 1–6 (Check 5 Fourier brackets explicitly labeled finite diagnostic enclosures) | None |

**Explicit scope boundaries and non-duplication:**
1. **Strict separation from the Copeland–Erdős constant ([`BC-48`](../../../docs/constants/bc-48.md)):** `BC-48` ($0.235711131719\ldots_{10}$) concatenates the decimal digits of the primes $p_j$ themselves (without reciprocals and without continuing tails); it is proved normal in base $10$ (hence in every power $10^r$, $r \ge 1$) by Copeland & Erdős (1946), while its transcendence and its normality in integer bases $g \ge 2$ multiplicatively independent of $10$ remain `Open`. Nothing proved here for $U_b(\boldsymbol{\sigma})$ or $U_b^{\mathrm{nat}}$ transfers to `BC-48`, nor to $P_b = \sum_p \frac{1}{p b^p}$, $R_b$, or $\ln 2$ ([`BC-09`](../../../docs/constants/bc-09.md)).
2. **Non-duplication of Package G:** Per [Phase 81 dispatch](../../../docs/phase81-dispatch.md#g--effective-lambert-tests-and-external-prime-gaps), Package G owns the external binary-gap audit of `GF-596` / Ding–Li–Zhang (`arXiv:2612.11137v2`). All proofs in §§1–4 below are completely independent of short-interval prime-gap inputs.
3. **Positive dimension does not imply normality:** For every fixed $0 < \alpha < 1$, proving $\dim_H(\mu_\alpha) = 1 - \alpha > 0$ and $\dim_{\mathrm{FS}}(U_b(\boldsymbol{\sigma}); g) \ge 1 - \alpha > 0$ a.s. yields **no** normality or simple normality conclusion in any base $g \ge 2$ (Proposition 2.3).

---

## 1. Two-sided all-cut cylinder probability law for prescribed $\lfloor \alpha k \rfloor$-prefix pools (C81-1, C81-2)

### 1.1 Prefix-pool geometry, boundary regimes, and mid-pool falling-factorial inequalities

#### Lemma 1.1 (Exact prefix-pool partition, geometric fiber capacity, and mid-pool falling-factorial bounds)
*Evidence label: `Lean-supported paper proof` (pure finite combinatorics and integer arithmetic requiring zero external inputs; reuses `Phase80PrimeOrder.pow_mul_factorial_le_pow_mul_descFactorial` and `Phase80PrimeOrder.multinomial_entropy_loss_le_pow`; verified across $344$ partitions, $5{,}773$ distinct integer fibers, and $230$ all-cut mid-pool evaluations in Checks 1–2 of [`check_prime_prefix_pools.py`](check_prime_prefix_pools.py)).*

Fix an integer base $b \ge 2$, a digit length $k \ge 1$, and an integer prefix length $0 \le s \le k$.
1. **Unified pool partition and geometric capacity (including $s = 0$ and $s = k$):** Every integer $n \in [b^{k-1}, b^k)$ has $u_{k, s}(n) = \lfloor n \, b^{-(k - s)} \rfloor \in \mathcal{U}_{k, s}(b)$, with $1 \le Q_{k, s}(b) = |\mathcal{U}_{k, s}(b)| \le b^s$ (equality $Q_{k, 0}(b) = 1 = b^0$ at $s = 0$; strict $Q_{k, s}(b) = (b - 1) b^{s - 1} < b^s$ for $1 \le s \le k$). For **every** $u \in \mathbb{N}$, the integer fiber $[b^{k-1}, b^k) \cap u_{k, s}^{-1}(\{u\}) \subseteq [u b^{k - s}, (u + 1) b^{k - s}) \cap \mathbb{Z}$ has cardinality at most $b^{k - s}$, so every prime pool satisfies
   $$
   0 \;\le\; m_{k, s, u} \;\le\; b^{k - s}. \tag{1.1}
   $$
   In particular:
   - At $s = 0$: $\mathcal{U}_{k, 0}(b) = \{0\}$ consists of a single pool $\mathcal{P}_{k, 0, 0}(b) = \mathcal{P}_k(b)$.
   - At $b = 2$ and $s = 1$: $\mathcal{U}_{k, 1}(2) = \{1\}$ also has $Q_{k, 1}(2) = 1$ (every $k$-bit binary integer starts with bit `1`, losing zero permutations).
   - At $b = 2$, $k \ge 3$, and $s = k - 1$: every pool $[2 u, 2 u + 2)$ ($u \ge 2^{k - 2} \ge 2$) consists of one even composite $2 u \ge 4$ and one odd integer $2 u + 1$, so $m_{k, k - 1, u} \in \{0, 1\}$ (**binary parity singleton collapse** one bit before $s = k$, witnessed at $(b, k, \alpha) = (2, 6, 5/6)$ where $s_6 = 5, Q_6 = 16, m_6 = 7$ splits into $9$ empty pools and $7$ singletons; note that $\mathcal{P}_1(2) = \emptyset$, while $k \ge 3$ is sharp because at $k = 2, s = 1$ the pool $[2, 4)$ contains both primes $2$ and $3$).
   - At $s = k$: every pool $[u, u + 1) \cap \mathbb{P} = \{u\} \cap \mathbb{P}$ has $m_{k, k, u} \in \{0, 1\}$, and concatenating pools in natural increasing order $b^{k-1} < \cdots < b^k - 1$ induces the exact increasing enumeration of $\mathcal{P}_k(b)$.
2. **Two-sided class permutation entropy loss:** Define $\Delta H_b(k; s) := \log_b(m_k! / \prod_{u \in \mathcal{U}_{k, s}(b)} m_{k, s, u}!)$. For every $k \ge 1$ and $0 \le s \le k$,
   $$
   0 \;\le\; \Delta H_b(k; s) \;\le\; m_k \log_b Q_{k, s}(b) \;\le\; s \, m_k \qquad \bigl(\text{strict } < s \, m_k \text{ whenever } s \ge 1 \text{ and } m_k \ge 1\bigr), \tag{1.2}
   $$
   and $\sum_{u \in \mathcal{U}_{k, s}(b)} \log_b(m_{k, s, u}!) \le (k - s) m_k$.
3. **Two-sided mid-pool / partial-class falling-factorial inequalities:** Let $U$ be any finite index set (`Finset`), let $m, r : U \to \mathbb{N}$ satisfy $r(u) \le m(u)$ for all $u \in U$, and put $R := \sum_{u \in U} r(u)$ (with $0^0 := 1$ and $(m)_0 := 1$). Then:
   $$
   \left(\prod_{u \in U} m(u)^{r(u)}\right) R! \;\le\; |U|^R \left(\prod_{u \in U} r(u)^{r(u)}\right) \left(\prod_{u \in U} (m(u))_{r(u)}\right), \qquad
   R! \;\le\; |U|^R \prod_{u \in U} (m(u))_{r(u)}, \tag{1.3}
   $$
   and if $m(u) \le C$ for every $u \in U$ ($C \in \mathbb{N}$), then
   $$
   \prod_{u \in U} (m(u))_{r(u)} \;\le\; C^R. \tag{1.4}
   $$

*Proof.* (1) For $b^{k-1} \le n < b^k$: if $s = 0$, $0 < b^{-k} \le n b^{-k} < 1 \implies u_{k, 0}(n) = 0 \in \{0\}$; if $1 \le s \le k$, multiplying by $b^{-(k - s)}$ gives $b^{s - 1} \le n b^{-(k - s)} < b^s \implies u_{k, s}(n) \in [b^{s - 1}, b^s) \cap \mathbb{Z}$. For any $u \in \mathbb{N}$, $\lfloor n / b^{k - s} \rfloor = u \iff u b^{k - s} \le n < (u + 1) b^{k - s}$, an integer interval of exact cardinality $b^{k - s}$, giving (1.1) and all four boundary specializations.

(2) By `Phase80PrimeOrder.multinomial_entropy_loss_le_pow`, $m_k! \le Q_{k, s}(b)^{m_k} \prod_{u \in \mathcal{U}_{k, s}(b)} m_{k, s, u}!$; conversely $\prod_u m_{k, s, u}! \le m_k!$ because the multinomial coefficient is a positive integer. Since $Q_{k, 0}(b) = 1 = b^0$ and $Q_{k, s}(b) = (b - 1) b^{s - 1} < b^s$ for $s \ge 1$, taking $\log_b$ yields (1.2). By (1.1), $m_{k, s, u}! \le m_{k, s, u}^{m_{k, s, u}} \le b^{(k - s) m_{k, s, u}}$ (including $0! = 1 = b^0$), and multiplying over $u$ gives $\prod_u m_{k, s, u}! \le b^{(k - s) m_k}$.

(3) For each $u \in U$, `Phase80PrimeOrder.pow_mul_factorial_le_pow_mul_descFactorial` gives $m(u)^{r(u)} r(u)! \le r(u)^{r(u)} (m(u))_{r(u)}$, and `multinomial_entropy_loss_le_pow` gives $R! \le |U|^R \prod_{u \in U} r(u)!$. Multiplying the factorwise inequalities over $u \in U$ and substituting $R! \le |U|^R \prod_u r(u)!$ proves the first inequality in (1.3). Moreover, $r(u) \le m(u)$ implies $r(u)! = \prod_{i = 0}^{r(u) - 1} (r(u) - i) \le \prod_{i = 0}^{r(u) - 1} (m(u) - i) = (m(u))_{r(u)}$ directly for each $u \in U$, yielding $R! \le |U|^R \prod_u r(u)! \le |U|^R \prod_u (m(u))_{r(u)}$. Finally, if $m(u) \le C$, then $(m(u))_{r(u)} = \prod_{i = 0}^{r(u) - 1} (m(u) - i) \le C^{r(u)}$, and multiplying over $u \in U$ gives (1.4). $\square$

---

### 1.2 Uniform all-cut cylinder upper bound across mid-pool cuts, carries, and wraparound

Fix any cut resolution $n \in \mathbb{Z}_{\ge 1}$ and locate the unique active slot $J = J(n) \ge 1$ satisfying $S_{J - 1} < n \le S_J$. Write $K := k_J$ for the active digit-length class ($M_{K - 1} < J \le M_K$), $R := J - M_{K - 1} \in \{1, \dots, m_K\}$ for the number of primes drawn in class $K$ through slot $J$, and $\ell := n - S_{J - 1} \in \{1, \dots, K\}$ for the number of base-$b$ digits constrained in slot $J$, so
$$
n = \sum_{k = 1}^{K - 1} k \, m_k + (R - 1) K + \ell. \tag{1.5}
$$
Under $\mathbb{P}_\alpha$, slot $J$ falls in a deterministic active pool $u_* \in \mathcal{U}_K^\alpha(b)$ at intra-pool draw $R_* \in \{1, \dots, m_{K, u_*}^\alpha\}$. Setting
$$
r_{K, u}^\alpha := \begin{cases}
m_{K, u}^\alpha, & \text{if } u < u_* \text{ (exhausted earlier pool in class } K\text{)}, \\
R_*, & \text{if } u = u_* \text{ (active mid-pool or pool-end draw)}, \\
0, & \text{if } u > u_* \text{ (untouched later pool in class } K\text{)},
\end{cases} \tag{1.6}
$$
we have $0 \le r_{K, u}^\alpha \le m_{K, u}^\alpha$ for all $u \in \mathcal{U}_K^\alpha(b)$, $\sum_{u \in \mathcal{U}_K^\alpha(b)} r_{K, u}^\alpha = R$, and the set $\mathcal{H}_J^\alpha := \{\mathbf{p}_{\le J}(\boldsymbol{\sigma}) : \boldsymbol{\sigma} \in \Omega_\alpha\}$ of admissible length-$J$ prime prefixes has exact cardinality
$$
\bigl|\mathcal{H}_J^\alpha\bigr| = \left(\prod_{k = 1}^{K - 1} \prod_{u \in \mathcal{U}_k^\alpha(b)} m_{k, u}^\alpha!\right) \left(\prod_{u \in \mathcal{U}_K^\alpha(b)} \bigl(m_{K, u}^\alpha\bigr)_{r_{K, u}^\alpha}\right), \tag{1.7}
$$
with every $\mathbf{p}_{\le J} \in \mathcal{H}_J^\alpha$ carrying equal marginal probability $\mathbb{P}_\alpha(\mathbf{p}_{\le J}(\boldsymbol{\sigma}) = \mathbf{p}_{\le J}) = |\mathcal{H}_J^\alpha|^{-1}$.

#### Theorem 1.2 (Uniform all-cut cylinder probability upper bound for $\alpha \in [0, 1]$ and general schedules)
*Evidence label: `Lean-supported paper proof` (finite cleared-denominator inequality (1.8) uses zero external inputs and is checked at every cut in Check 2 of [`check_prime_prefix_pools.py`](check_prime_prefix_pools.py); asymptotic error $E_b(n)$ uses only Chebyshev's 1852 prime bounds / PNT $m_k \asymp_b b^k / k$ across full digit-length classes, with **zero** short-interval prime assumptions).*

1. **Exact finite all-cut cleared inequality (any schedule $0 \le s_k \le k$):** Fix $b \in \mathbb{Z}_{\ge 2}$, any deterministic prefix-length schedule $(s_k)_{k \ge 1}$ with $0 \le s_k \le k$, and any cut $n \ge 1$ decomposed as in (1.5)–(1.7) under the $(s_k)$-pool product law $\mathbb{P}_{(s_k)}$. Put $S_{\mathrm{pre}}(n) := \sum_{k = 1}^{K - 1} s_k m_k + s_K R$. For **every** arc $\mathcal{C} \subset \mathbb{T}$ of length $|\mathcal{C}| \le b^{-n}$ (accounting for arbitrary incoming phases, continuing future-tail carries $\tau_j \in \{1, 1 + b^{-2}\}$, binary $p_1 = 2$ wraparound past $1$, empty/singleton pools, mid-pool draws, and unfinished slot $J$),
   $$
   \mathbb{P}_{(s_k)}\bigl(\pi(U_b) \in \mathcal{C}\bigr)
   \;\le\; \min\!\left(1,\; \frac{\bigl(\prod_{k = 1}^{K - 1} b^{m_k}\bigr) b^{R - 1} b^{K - \ell + 1}}{|\mathcal{H}_J^{(s_k)}|}\right)
   \;\le\; \min\!\left(1,\; b^{-(n - S_{\mathrm{pre}}(n))} \left(\prod_{k = 1}^{K - 1} \frac{b^{(k + 1) m_k}}{m_k!}\right) \frac{b^{(K + 1) R}}{R!}\right). \tag{1.8}
   $$
2. **Uniform $1 - \alpha$ exponent across all $\alpha \in [0, 1]$ and all cuts $n \ge 3$:** There exists a constant $C_b > 0$ depending **only on $b$** (independent of $\alpha$ and $n$) such that for **every** $\alpha \in [0, 1]$, **every** cut $n \ge 3$, and **every** arc $\mathcal{C} \subset \mathbb{T}$ of length $|\mathcal{C}| \le b^{-n}$,
   $$
   \mathbb{P}_\alpha\bigl(\pi(U_b) \in \mathcal{C}\bigr) \;\le\; b^{-(1 - \alpha) n + E_b(n)}, \qquad
   E_b(n) \;\le\; C_b \, \frac{n \log \log n}{\log n} = o_b(n). \tag{1.9}
   $$
3. **Comparison across the four prefix-order regimes:**
   - **$\alpha = 0$ ($s_k = 0$ for all $k \ge 1$):** $\mathbb{P}_0 = \mathbb{P}$ is the full intra-class permutation measure; (1.9) yields $\sup_{|\mathcal{C}| \le b^{-n}} \mathbb{P}_0(\pi(U_b) \in \mathcal{C}) \le b^{-n + C_b \frac{n \log \log n}{\log n}}$, so $U_b$ is $\mathbb{P}_0$-almost surely **absolutely normal** (`GF-595` Theorem 3.2(2)).
   - **Any sublinear schedule $0 \le s_k \le k$ with $s_k = o(k)$ (recovering `GF-595`, including $s_k = \lfloor \sqrt{k} \rfloor$ and schedules with $s_k = 0$ on early classes):** Putting $\eta_K := \max_{\max(1, \lfloor K/2 \rfloor) \le k \le K} (s_k / k) \to 0$ (avoiding $k = 0$ when $K = 1$, e.g. at $b = 10, n = 3$), every cut $n \ge 3$ satisfies
     $$
     \sup_{|\mathcal{C}| \le b^{-n}} \mathbb{P}_{(s_k)}\bigl(\pi(U_b) \in \mathcal{C}\bigr)
     \;\le\; b^{-n + O_b\!\left(\eta_{k_{J(n)}} n + \frac{n \log \log n}{\log n}\right)} = b^{-n + o(n)}, \tag{1.10}
     $$
     and $U_b$ is $\mathbb{P}_{(s_k)}$-almost surely **absolutely normal** (normal in every integer base $g \ge 2$ simultaneously).
   - **Any fixed positive fraction $0 < \alpha < 1$ ($s_k = \lfloor \alpha k \rfloor$, with $s_k = 0$ for $1 \le k < 1/\alpha$):** (1.9) gives the non-trivial uniform all-cut cylinder decay $b^{-(1 - \alpha) n + O_b(n \log \log n / \log n)}$ with strictly positive exponent $1 - \alpha \in (0, 1)$, establishing the exact distributional and multi-radix dimension bounds of §2 while leaving simple and full normality of $U_b$ **`Open`**.
   - **$\alpha = 1$ ($s_k = k$ for all $k \ge 1$):** Every pool has $m_{k, u}^1 \in \{0, 1\}$, $|\Omega_1| = 1$, and $\mathbb{P}_1 = \delta_{\boldsymbol{\sigma}^{\mathrm{nat}}}$ is the deterministic point mass on **increasing natural prime order** $U_b^{\mathrm{nat}}$ ($1 - \alpha = 0$, where (1.9) reduces to the valid bound $\mathbb{P}_1 \le 1 \le b^{0 + E_b(n)}$ and `GF-595`'s counting mechanism supplies zero randomness; analyzed via mixed Fourier sums in §3).

*Proof.*
(1) Regard $\Omega_{(s_k)} \subseteq \Omega_0$ as a subset of intra-class permutations. At each slot $1 \le j \le J(n)$, lying in pool $(k_j, u_j)$ at intra-pool draw $r_{\mathrm{pool}}(j) \in \{1, \dots, m_{k_j, s_{k_j}, u_j}\}$, conditioning on $\mathbf{p}_{< j}$ under $\mathbb{P}_{(s_k)}$ makes $p_j$ uniform on the remaining intra-pool subset $\mathcal{R}_j := \mathcal{P}_{k_j, s_{k_j}, u_j}(b) \setminus \{p_i : i < j,\ (k_i, u_i) = (k_j, u_j)\} \subseteq \mathcal{P}_{k_j}(b)$ of size $m_{k_j, s_{k_j}, u_j} - r_{\mathrm{pool}}(j) + 1$. By `GF-595` Lemma 2.2(1), uniformly over all real incoming offsets, continuing-tail enclosures (`GF-595` Lemma 2.1), and wraparound on $\mathbb{T}$, the set of next primes $p_j \in \mathcal{R}_j$ admitting an $\Omega_0$-completion (and a fortiori an $\Omega_{(s_k)}$-completion) with $\pi(U_b) \in \mathcal{C}$ has cardinality at most $\min(|\mathcal{R}_j|, b^{k_j - m_j(n) + 1})$ — capping each completed class's conditional branching ratio individually by $1$ *before* relaxing $\min(|\mathcal{R}_j|, b^{k_j - m_j(n) + 1}) \le b$ for every completed slot $1 \le j \le J - 1$ ($m_j(n) = k_j$) and $\le b^{K - \ell + 1}$ at the final slot $j = J$ ($m_J(n) = \ell$). Induction over $j = 1, \dots, J$ bounds the number of compatible length-$J$ prefixes by $\bigl(\prod_{k = 1}^{K - 1} b^{m_k}\bigr) b^{R - 1} b^{K - \ell + 1}$ (and trivially by $|\mathcal{H}_J^{(s_k)}|$).

For the denominator $|\mathcal{H}_J^{(s_k)}|$, Lemma 1.1(1)–(3) gives $\prod_{u \in \mathcal{U}_{k, s_k}(b)} m_{k, s_k, u}! \ge m_k! / Q_{k, s_k}(b)^{m_k} \ge m_k! / b^{s_k m_k}$ for each $1 \le k \le K - 1$, and $\prod_{u \in \mathcal{U}_{K, s_K}(b)} (m_{K, s_K, u})_{r_{K, u}} \ge R! / Q_{K, s_K}(b)^R \ge R! / b^{s_K R}$ for the active class $K$. Substituting both into the first ratio in (1.8) and using the exact exponent cancellation
$$
\left(\sum_{k = 1}^{K - 1} m_k\right) + (R - 1) + (K - \ell + 1)
= \left(\sum_{k = 1}^{K - 1} (k + 1) m_k + (K + 1) R\right) - \left(\sum_{k = 1}^{K - 1} k m_k + (R - 1) K + \ell\right)
$$
(valid since $R \ge 1$ and $1 \le \ell \le K$) yields (1.8).

(2) By Chebyshev's prime bounds (or PNT, Montgomery & Vaughan 2007, Theorem 6.9, eq. (6.14), p. 179), there exist $K_0 = K_0(b) \ge 3$ and constants $A_b > 1, B_b > 0$ depending only on $b$ such that $\frac{b^{k + 1}}{A_b k} \le m_k \le \frac{B_b b^k}{k}$ for all $k \ge K_0$. If $K \le K_0$, then $n \le S_{M_{K_0}}$ takes only finitely many values $\ge 3$, where $\mathbb{P}_\alpha \le 1 \le b^{-(1 - \alpha) n + n}$ is absorbed by choosing $C_b \ge \max_{3 \le m \le S_{M_{K_0}}} \frac{\log m}{\log \log m}$. Assume $K \ge K_0 + 1$, so $n > S_{M_{K - 1}} \ge (K - 1) m_{K - 1} \ge \frac{(K - 1) b^K}{A_b (K - 1)} = \frac{b^K}{A_b}$ and $n \le S_{M_K} \ll_b b^K$, giving $b^K \asymp_b n$ and $K \asymp_b \log_b n$.
- Directly in the right-hand side of (1.8) (without deleting factors $> 1$ via the outer $\min$, or equivalently after capping each early class's conditional branching product by $1$ before discarding the per-slot minima), every early class $1 \le k < K_0$ satisfies $-(k - s_k) + (k + 1) = s_k + 1 \le -(1 - \alpha) k + (2 k + 1)$, so $b^{-(k - s_k) m_k} \frac{b^{(k + 1) m_k}}{m_k!} \le b^{-(1 - \alpha) k m_k + (2 k + 1) m_k}$ (bounded total excess $\le E_{b, 0} := \sum_{1 \le k < K_0} (2 k + 1) m_k = O_b(1)$).
- For each completed class $K_0 \le k \le K - 1$, $s_k = \lfloor \alpha k \rfloor \le \alpha k$ and $m_k! > (m_k / e)^{m_k}$ give
  $$
  b^{-(k - s_k) m_k} \frac{b^{(k + 1) m_k}}{m_k!}
  \;<\; b^{-(1 - \alpha) k m_k} \left(\frac{e \, b^{k + 1}}{m_k}\right)^{m_k}
  \;\le\; b^{-(1 - \alpha) k m_k} (e A_b k)^{m_k}.
  $$
- For the partial active class $K \ge K_0 + 1$, using $s_K = \lfloor \alpha K \rfloor \le \alpha K$, $R! > (R / e)^R$, and the exact algebraic identity $-(K - s_K) R + (K - \ell) + (K + 1) R \le -(1 - \alpha)((R - 1) K + \ell) + \alpha(K - \ell) + R(K + 1)$, the class-$K$ factor in (1.8) is strictly less than
  $$
  b^{-(1 - \alpha)((R - 1) K + \ell)} \cdot b^{\alpha(K - \ell) + R(K + 1 + \log_b e - \log_b R)}. \tag{1.11}
  $$
  Consider $f_K(x) := x(K + 1 + \log_b e - \log_b x)$ on $(0, b^K]$. Because $(\log_b x)' = \frac{1}{x \log b} = \frac{\log_b e}{x}$, its derivative is $f_K'(x) = K + 1 - \log_b x \ge 1 > 0$ across the **entire** interval $(0, b^K]$. Since $1 \le R \le m_K < b^K$, $f_K(R) \le f_K(m_K) = m_K(K + 1 + \log_b e - \log_b m_K) \le m_K \log_b(e A_b K)$ holds uniformly for **all** $1 \le R \le m_K$ without case-splitting on $R$.

Multiplying across $1 \le k \le K$ and using (1.5) gives $\mathbb{P}_\alpha(\pi(U_b) \in \mathcal{C}) \le b^{-(1 - \alpha) n + E_b(n)}$ with
$$
E_b(n) \;\le\; E_{b, 0} + K + \sum_{k = K_0}^{K} m_k \log_b(e A_b k)
\;\ll_b\; K + \sum_{k = K_0}^{K} \frac{b^k \log k}{k}
\;\ll_b\; \frac{b^K \log K}{K}
\;\ll_b\; \frac{n \log \log n}{\log n},
$$
where every implied constant depends only on $b$. This proves (1.9).

(3) For $\alpha = 0$ and $\alpha = 1$, Lemma 1.1(1) identifies $\mathbb{P}_0 = \mathbb{P}$ and $\mathbb{P}_1 = \delta_{\boldsymbol{\sigma}^{\mathrm{nat}}}$. For any general schedule $0 \le s_k \le k$ with $s_k = o(k)$, if $K < 2 K_0$ then $n \le S_{M_{2 K_0 - 1}} = O_b(1)$ is absorbed into the $O_b(1)$ constant in (1.10). For $K \ge 2 K_0$, put $k_1 := \lfloor K / 2 \rfloor \ge K_0 \ge 1$: in (1.8), early classes $1 \le k < k_1$ contribute excess at most $\sum_{1 \le k < K/2} (2 k + 1) m_k \le (2 K + 1) b^{K / 2} = O_b(\sqrt{n} \log n)$ over $-n$, while on $k_1 \le k \le K$ both $k \ge K_0$ and $s_k \le \eta_K k$ hold, so repeating the $K_0 \le k \le K$ bound of (2) with $\alpha$ replaced by $\eta_K$ yields (1.10); `GF-595` Theorem 3.2(1) then gives $\mathbb{P}_{(s_k)}$-almost-sure absolute normality. $\square$

---

### 1.3 Matching all-cut sharpness lower bound and small-pool fluctuation controls

We now test whether the exponent $1 - \alpha$ in Theorem 1.2(2) is sharp at **every** cut $n$, and whether prime density fluctuations across small pools can ever disrupt the uniform $1 - \alpha$ law.

#### Theorem 1.3 (Matching all-cut pigeonhole lower bound and second-order Brun–Titchmarsh sharpness)
*Evidence label: `Lean-supported paper proof` (finite lower bound (1.12) uses zero external inputs and is checked exhaustively in Check 2 of [`check_prime_prefix_pools.py`](check_prime_prefix_pools.py); (1.13) uses PNT for $J(n) = O_b(n / \log n)$; optional second-order refinement (1.14) uses Montgomery–Vaughan's sharp Brun–Titchmarsh inequality).*

Fix an integer base $b \ge 2$ and $\alpha \in [0, 1]$.
1. **Universal finite lower bound at every cut $n \ge 1$:** For every cut $n \ge 1$ (with active slot $J = J(n)$, class $K = k_J$, active draws $R = J - M_{K-1}$, and $\ell = n - S_{J-1}$),
   $$
   \sup_{|\mathcal{C}| \le b^{-n}} \mathbb{P}_\alpha\bigl(\pi(U_b) \in \mathcal{C}\bigr)
   \;\ge\; \frac{1}{|\mathcal{H}_{J(n)}^\alpha|}, \qquad
   \max_{w \in \Sigma_b^n} \mathbb{P}_\alpha\bigl(\{U_b\} \in I_w^{(b)}\bigr)
   \;\ge\; \frac{1}{2 \, |\mathcal{H}_{J(n)}^\alpha|}
   \;\ge\; \frac{1}{2} \, b^{-(1 - \alpha) n - (1 - \alpha)(K - \ell) - J(n)}. \tag{1.12}
   $$
2. **Exact asymptotic cylinder exponent $1 - \alpha$ across all cuts:** Uniformly in $\alpha \in [0, 1]$ as $n \to \infty$,
   $$
   b^{-(1 - \alpha) n - O_b(n / \log n)}
   \;\le\; \max_{w \in \Sigma_b^n} \mathbb{P}_\alpha\bigl(\{U_b\} \in I_w^{(b)}\bigr)
   \;\le\; \sup_{|\mathcal{C}| \le b^{-n}} \mathbb{P}_\alpha\bigl(\pi(U_b) \in \mathcal{C}\bigr)
   \;\le\; b^{-(1 - \alpha) n + O_b(n \log \log n / \log n)}, \tag{1.13}
   $$
   so for every fixed $\alpha \in [0, 1]$,
   $$
   \lim_{n \to \infty} \frac{-\log_b \max_{w \in \Sigma_b^n} \mathbb{P}_\alpha\bigl(\{U_b\} \in I_w^{(b)}\bigr)}{n}
   = \lim_{n \to \infty} \frac{-\log_b \sup_{|\mathcal{C}| \le b^{-n}} \mathbb{P}_\alpha\bigl(\pi(U_b) \in \mathcal{C}\bigr)}{n}
   = 1 - \alpha.
   $$
3. **Fixed-$\alpha$ second-order $+ \Theta_{b, \alpha}\!\left(\frac{n \log \log n}{\log n}\right)$ exponent matching for $0 \le \alpha < 1$:** For every fixed $\alpha \in [0, 1)$, there exist $c_{b, \alpha} > 0$ and $n_0(b, \alpha)$ (depending on $b$ and $\alpha$, without uniformity as $\alpha \uparrow 1$) such that for all $n \ge n_0(b, \alpha)$,
   $$
   \max_{w \in \Sigma_b^n} \mathbb{P}_\alpha\bigl(\{U_b\} \in I_w^{(b)}\bigr)
   \;\ge\; b^{-(1 - \alpha) n + c_{b, \alpha} \frac{n \log \log n}{\log n}}, \tag{1.14}
   $$
   matching **both** the leading slope $-(1 - \alpha) n$ **and** the positive sign and $\frac{n \log \log n}{\log n}$ order of the correction $E_b(n)$ in (1.9).

*Proof.*
(1) Fix any prefix history $\mathbf{p}_{\le J} \in \mathcal{H}_J^\alpha$. By `GF-595` Lemma 2.1(1) and $n \le S_J$, for every completion of $\mathbf{p}_{\le J}$ in $\Omega_0$ (hence in $\Omega_\alpha \subseteq \Omega_0$), $U_b(\boldsymbol{\sigma}) = \alpha_J(\mathbf{p}_{\le J}) + \mathrm{Tail}_J(\boldsymbol{\sigma})$ lies in the open real interval
$$
I(\mathbf{p}_{\le J}) := \left(\alpha_J(\mathbf{p}_{\le J}) + \frac{1}{b} b^{-S_J},\; \alpha_J(\mathbf{p}_{\le J}) + \tau_J(\mathbf{p}_{\le J}) b^{-S_J}\right),
$$
whose width is $\bigl(\tau_J(\mathbf{p}_{\le J}) - \frac{1}{b}\bigr) b^{-S_J} \le \bigl(1 + \frac{1}{b^2} - \frac{1}{b}\bigr) b^{-S_J} < b^{-S_J} \le b^{-n}$. Thus $\mathcal{C}(\mathbf{p}_{\le J}) := \pi(I(\mathbf{p}_{\le J})) \subset \mathbb{T}$ has arc length $< b^{-n}$ and satisfies $\mathbb{P}_\alpha(\pi(U_b) \in \mathcal{C}(\mathbf{p}_{\le J})) \ge \mathbb{P}_\alpha(\mathbf{p}_{\le J}(\boldsymbol{\sigma}) = \mathbf{p}_{\le J}) = |\mathcal{H}_J^\alpha|^{-1}$, proving the first inequality in (1.12). Moreover, because $|I(\mathbf{p}_{\le J})| < b^{-n}$, setting $c_0 := \lfloor b^n \inf I(\mathbf{p}_{\le J}) \rfloor$ places $I(\mathbf{p}_{\le J}) \subseteq [c_0 b^{-n}, (c_0 + 2) b^{-n})$, so $\{U_b(\boldsymbol{\sigma})\}$ for completions of $\mathbf{p}_{\le J}$ can hit **at most $2$** aligned base-$b$ length-$n$ cylinders $I_w^{(b)}$ (namely indices $c_0 \bmod b^n$ and $(c_0 + 1) \bmod b^n$). Taking the union over all $\mathbf{p}_{\le J} \in \mathcal{H}_J^\alpha$, a subset $\mathcal{W}_n \subseteq \Sigma_b^n$ of cardinality $|\mathcal{W}_n| \le 2 |\mathcal{H}_J^\alpha|$ carries total probability $\sum_{w \in \mathcal{W}_n} \mathbb{P}_\alpha(\{U_b\} \in I_w^{(b)}) = 1$, so $\max_{w \in \Sigma_b^n} \mathbb{P}_\alpha(\{U_b\} \in I_w^{(b)}) \ge (2 |\mathcal{H}_J^\alpha|)^{-1}$.

To upper-bound $|\mathcal{H}_J^\alpha|$, apply Lemma 1.1(1) & (1.4) with $C = b^{k - s_k}$ on each class $1 \le k \le K$: from (1.7),
$$
\bigl|\mathcal{H}_J^\alpha\bigr| \;\le\; \left(\prod_{k = 1}^{K - 1} b^{(k - s_k) m_k}\right) b^{(K - s_K) R}. \tag{1.15}
$$
Since $k - s_k = k - \lfloor \alpha k \rfloor = (1 - \alpha) k + \{\alpha k\} < (1 - \alpha) k + 1$ for every $k \ge 1$,
$$
\log_b \bigl|\mathcal{H}_J^\alpha\bigr|
\;\le\; (1 - \alpha) \left(\sum_{k = 1}^{K - 1} k m_k + R K\right) + \sum_{k = 1}^{K - 1} m_k + R
= (1 - \alpha) n + (1 - \alpha)(K - \ell) + J(n),
$$
giving (1.12).

(2) By PNT (`GF-595` Prop. 1.2(2)), $K = O_b(\log n)$ and $J(n) \le M_K = \pi(b^K - 1) = O_b(b^K / K) = O_b(n / \log n)$ uniformly over all cuts $n \ge 3$. Combining (1.12) and (1.9) yields (1.13).

(3) Fix $\alpha \in [0, 1)$, put $d := 1 - \alpha > 0$ and $c'_{b, \alpha} := \frac{d \log b}{2 b} > 0$, and choose $k_0(b, \alpha) := \max\bigl(\lceil \frac{4}{d \log b} \rceil + 2,\, \lceil \frac{2}{c'_{b, \alpha}} \rceil\bigr)$ so both $b^{d k} \ge e^4 > 1$ and $\log_b(c'_{b, \alpha} k) \ge \log_b 2 > 0$ hold for all $k \ge k_0(b, \alpha)$. For $k \ge k_0(b, \alpha)$ and **every** $u \in \mathcal{U}_k^\alpha(b)$ (including $u = 0$ when $s_k = 0$, which persists for all $k$ at $\alpha = 0$ and can occur above $k_0$ for small $\alpha > 0$), put $y_k := b^{k - s_k} \ge b^{d k} \ge e^4 > 1$ and $x_{k, u} := \max(1,\, u y_k - 1) \ge 1 > 0$. When $u \ge 1$, $x_{k, u} = u y_k - 1$ gives $(x_{k, u}, x_{k, u} + y_k] \cap \mathbb{Z} = [u y_k, (u + 1) y_k) \cap \mathbb{Z}$; when $u = 0$ ($s_k = 0$, $y_k = b^k$), $x_{k, 0} = 1$ gives $(1, 1 + b^k] \cap \mathbb{P} \supseteq [2, b^k) \cap \mathbb{P} \supseteq \mathcal{P}_{k, 0}^\alpha(b)$. Thus $\mathcal{P}_{k, u}^\alpha(b) \subseteq (x_{k, u}, x_{k, u} + y_k] \cap \mathbb{P}$ with $x_{k, u} > 0$ and $y_k > 1$ in **all** cases. By Montgomery & Vaughan's sharp Brun–Titchmarsh inequality $\pi(x + y) - \pi(x) < \frac{2 y}{\log y}$ for $x > 0, y > 1$ (Montgomery & Vaughan 1973, *Mathematika* **20**, 119–134, Theorem 2, eq. (1.12), p. 121; compare Montgomery & Vaughan 2007, Theorem 3.9, p. 90, which carries an error factor for $y \ge 2 q$, and §3.5 Notes, p. 102, paragraph "Section 3.3", on its removal), together with $b^{k - s_k} = b^{d k + \{\alpha k\}} < b \cdot b^{d k}$,
$$
m_{k, u}^\alpha \;<\; \frac{2 \, b^{k - s_k}}{(k - s_k) \log b} \;\le\; \frac{2}{d \log b} \cdot \frac{b^{k - s_k}}{k} \;<\; \frac{b^{d k}}{c'_{b, \alpha} k} \qquad (\forall k \ge k_0(b, \alpha),\ \forall u \in \mathcal{U}_k^\alpha(b)).
$$
Using $C_k := \bigl\lfloor \frac{2}{d \log b} \frac{b^{k - s_k}}{k} \bigr\rfloor \ge 1$ in (1.4) (so $\log_b C_k \le d k - \log_b(c'_{b, \alpha} k)$) bounds $\log_b(2 |\mathcal{H}_J^\alpha|) \le d n + d(K - \ell) + \log_b 2 + O_{b, \alpha}(1) - \sum_{k = k_0}^{K - 1} m_k \log_b(c'_{b, \alpha} k) - R \log_b(c'_{b, \alpha} K)$. Since $R \log_b(c'_{b, \alpha} K) > 0$ for $K \ge k_0$ and the completed $(K - 1)$ term alone saves $m_{K - 1} \log_b(c'_{b, \alpha}(K - 1)) \gg_{b, \alpha} \frac{b^K \log K}{K} \gg_b \frac{n \log \log n}{\log n}$, shrinking $c_{b, \alpha} > 0$ absorbs $d(K - \ell) = O_b(\log n)$, $\log_b 2$, and the bounded initial classes $k < k_0(b, \alpha)$ for all $n \ge n_0(b, \alpha)$, proving (1.14). $\square$

#### Proposition 1.4 (Pool-fluctuation controls: global geometric capacity vs. finite and abstract front-loaded singleton runs)
*Evidence label: `Paper proof` (finite instances of 1A, 1B, and synthetic 1C verified in Check 2 of [`check_prime_prefix_pools.py`](check_prime_prefix_pools.py)).*

1. **Why uneven / sparse / singleton prime pools cannot break the global $1 - \alpha$ bounds:**
   - *Upper-bound direction ($\mathbb{P}_\alpha \le b^{-(1-\alpha)n + o(n)}$):* For a completed class $k < K$ with fixed sum $\sum_{u \in \mathcal{U}_k^\alpha} m_{k, u}^\alpha = m_k$ across $Q_k^\alpha \le b^{\alpha k}$ pools, replacing $(a, c)$ by $(a - 1, c + 1)$ whenever $a \ge c + 2$ multiplies $a! c!$ by $\frac{c + 1}{a} < 1$. Thus $\prod_u m_{k, u}^\alpha!$ is minimized when pool sizes are integer-balanced ($|m_{k, u_1}^\alpha - m_{k, u_2}^\alpha| \le 1$, already attained by $[1, 1]$ at $(2, 4, 1/2)$ and by $9$ zeros plus $7$ ones at $(2, 6, 5/6)$), and increases strictly whenever $\max_u m_{k, u}^\alpha - \min_u m_{k, u}^\alpha \ge 2$. (A full-class factorial product governs completed classes $k < K$ and says little by itself about the initial draws of an unfinished class $K$.)
   - *Lower-bound direction ($\max_w \mathbb{P}_\alpha \ge b^{-(1-\alpha)n - o(n)}$ — Control 1A, necessity of geometric interval capacity):* If $\mathcal{P}_k(b)$ were partitioned into $Q_k^\alpha$ **unrestricted abstract pools** in **every** class $k \ge 1$ by clumping all $m_k$ primes into a single pool and leaving $Q_k^\alpha - 1$ pools empty, the model would recover $\alpha = 0$ and the asymptotic cylinder exponent would jump from $1 - \alpha$ to $1$ (whereas modifying only finitely many classes cannot change the asymptotic exponent; at single finite class $(b, k, \alpha) = (2, 12, 2/3)$, $s_{12} = 8, Q_{12} = 128, m_{12} = 255$ gives $255! > 16^{255} = (2^{12 - 8})^{m_{12}}$, violating the per-class geometric capacity bound (1.15)). For actual prefix intervals $[u b^{k - s_k}, (u + 1) b^{k - s_k})$, the hard integer cap $m_{k, u}^\alpha \le b^{k - s_k}$ forces at least $\lceil m_k / b^{k - s_k} \rceil \gg_b b^{\alpha k} / k$ pools to be occupied and prevents clumping unconditionally.
2. **Finite and abstract active-class front-loaded singleton obstruction (Control 1C):**
   Whenever the first $R$ occupied pools of an active class $K$ are singletons ($m_{K, u} = 1$), the initial $R$-draw class-$K$ segment is deterministic ($\prod_u (m_{K, u})_{r_{K, u}} = 1$) and the active-class tree survival factor in (1.8) equals $1$; conditional on any fixed earlier history $\mathbf{p}_{\le M_{K - 1}}$, the open tail interval at cut $n$ has width $< b^{-n}$ and meets at most two aligned length-$n$ cells, so the largest conditional aligned-cell mass is at least $1/2$ (and equals $1$ on an unaligned circle arc of width $b^{-n}$). This occurs finitely at $(b, K, \alpha) = (2, 4, 1/2)$ across $R \in \{1, 2\}$ ($\{11\}, \{13\}$) and can persist across arbitrarily long initial draw segments $R$ in abstract capacity-respecting pool families $(m_{K, u})$ (illustrated finitely by $[1, 1, 1, 1, 20, 20, 20, 20]$ at $R = 4$). *(A finite witness and a synthetic profile do not refute an asymptotic $o(\cdot)$ statement along unbounded actual prime classes at fixed $\alpha < 1$, where pools of size $\le b$ hold at most $b Q_K^\alpha \le b^{\alpha K + 1}$ primes, consuming at most $K b^{\alpha K + 1} = o_{b, \alpha}(b^K)$ digits; however, that small-pool digit count ceases to be $o(b^K)$ as $\alpha \uparrow 1$, which is why our $\alpha$-uniform global bound (1.9) relies instead on the falling-factorial lower bound $\prod_u (m_{K, u}^\alpha)_{r_{K, u}^\alpha} \ge R! / b^{s_K R}$ and monotonicity $f_K(R) \le f_K(m_K)$ in (1.11).)*
3. **Varying-$\alpha$ geometric-width collapse threshold (Control 1B):**
   If $\alpha$ approaches $1$ with $k$ along $s_k = k - \lfloor \log_b k \rfloor$ (so $1 - s_k / k \sim \frac{\log_b k}{k} \to 0$ and $Q_{k, s_k}(b) \asymp_b b^k / k \asymp_b m_k$), it is the **uniform geometric interval width** $b^{k - s_k} = b^{\lfloor \log_b k \rfloor} \le k$ capping *every* pool at $m_{k, s_k, u} \le k$ (not merely the $\Theta_b(1)$ mean pool size, which alone would not bound individual pools) that gives $\log_b |\mathcal{H}_{J(n)}^{(s_k)}| \le J(n) \log_b K = O_b(n \log \log n / \log n)$ via (1.15) and collapses the asymptotic cylinder exponent to $0$.

---

## 2. Exact law and support dimensions vs. multi-radix typical digit-string dimensions (C81-3, C81-4)

We now strictly separate two fundamentally different families of fractal/algorithmic dimensions:
- **(i) Ensemble / measure and support dimensions** of the probability distribution $\mu_\alpha = \mathrm{Law}_{\mathbb{P}_\alpha}(\{U_b\})$ on $[0, 1)$ and its compact topological support $K_\alpha := \mathrm{supp}(\mu_\alpha) \subset [0, 1)$;
- **(ii) Individual shift-orbit digit-string complexity** (aligned/sliding block-entropy dimensions $\underline{h}_{\mathrm{blk}}(x; g), \overline{h}_{\mathrm{blk}}(x; g)$ and finite-state Hausdorff / strong packing dimensions $\dim_{\mathrm{FS}}(x; g), \mathrm{Dim}_{\mathrm{FS}}(x; g)$) of $\mathbb{P}_\alpha$-typical realizations $x = U_b(\boldsymbol{\sigma})$ in base $b$ and in every other integer base $g \ge 2$.

### 2.1 Definitions of set and measure dimensions and exact $1 - \alpha$ collapse on $(\mu_\alpha, K_\alpha)$

For any bounded nonempty set $F \subset \mathbb{R}$, write $N_\delta(F)$ ($\delta > 0$) for the least number of closed intervals of length $\delta$ needed to cover $F$, $\mathcal{H}^s(F) := \lim_{\delta \downarrow 0} \inf\bigl\{\sum_{i = 1}^\infty (\mathrm{diam}\,U_i)^s : F \subseteq \bigcup_{i = 1}^\infty U_i,\ \mathrm{diam}\,U_i \le \delta\bigr\}$ ($s \ge 0$) for $s$-dimensional Hausdorff measure, $\dim_H(F) := \inf\{s \ge 0 : \mathcal{H}^s(F) = 0\}$ for **Hausdorff dimension**, $\underline{\dim}_B(F) := \liminf_{\delta \downarrow 0} \frac{\log N_\delta(F)}{-\log \delta}$ and $\overline{\dim}_B(F) := \limsup_{\delta \downarrow 0} \frac{\log N_\delta(F)}{-\log \delta}$ for **lower and upper box-counting dimensions**, and (following Tricot 1982, *Math. Proc. Cambridge Philos. Soc.* **91**, 57–74)
$$
\dim_P(F) := \inf\left\{\sup_{i \ge 1} \overline{\dim}_B(E_i) : F \subseteq \bigcup_{i = 1}^{\infty} E_i\right\} \tag{2.1}
$$
for **packing dimension**. Immediately from these definitions, every bounded nonempty $F \subset \mathbb{R}$ obeys
$$
\dim_H(F) \;\le\; \underline{\dim}_B(F) \;\le\; \overline{\dim}_B(F) \qquad \text{and} \qquad \dim_H(F) \;\le\; \dim_P(F) \;\le\; \overline{\dim}_B(F) \tag{2.2}
$$
(the trivial cover $E_1 = F$ gives $\dim_P(F) \le \overline{\dim}_B(F)$, while for any $F \subseteq \bigcup_{i \ge 1} E_i$, countable stability $\dim_H(F) \le \sup_{i \ge 1} \dim_H(E_i)$ and $\dim_H(E_i) \le \overline{\dim}_B(E_i)$ give $\dim_H(F) \le \dim_P(F)$). For a Borel probability measure $\mu$ on $[0, 1)$, define its **lower and upper pointwise local dimensions** at $x \in [0, 1)$ by
$$
\underline{d}_\mu(x) := \liminf_{r \downarrow 0} \frac{\log \mu(B(x, r))}{\log r}, \qquad
\overline{d}_\mu(x) := \limsup_{r \downarrow 0} \frac{\log \mu(B(x, r))}{\log r} \qquad \bigl(B(x, r) := (x - r, x + r) \cap [0, 1)\bigr),
$$
and its **lower and upper Hausdorff and packing dimensions** by
$$
\underline{\dim}_H(\mu) := \inf\bigl\{\dim_H(E) : E \subseteq [0, 1)\text{ Borel},\ \mu(E) > 0\bigr\}, \qquad
\overline{\dim}_H(\mu) := \inf\bigl\{\dim_H(E) : E \subseteq [0, 1)\text{ Borel},\ \mu(E) = 1\bigr\},
$$
$$
\underline{\dim}_P(\mu) := \inf\bigl\{\dim_P(E) : E \subseteq [0, 1)\text{ Borel},\ \mu(E) > 0\bigr\}, \qquad
\overline{\dim}_P(\mu) := \inf\bigl\{\dim_P(E) : E \subseteq [0, 1)\text{ Borel},\ \mu(E) = 1\bigr\} \tag{2.3}
$$
(clearly $\underline{\dim}_H(\mu) \le \overline{\dim}_H(\mu)$ and $\underline{\dim}_P(\mu) \le \overline{\dim}_P(\mu)$; when the lower and upper dimensions coincide, we also write $\dim_H(\mu)$ and $\dim_P(\mu)$ for their common value).

#### Theorem 2.1 (Exact-dimensionality of $\mu_\alpha$ and exact $1 - \alpha$ Hausdorff, packing, and box dimensions of $\mathrm{supp}(\mu_\alpha)$)
*Evidence label: `Paper proof` (relying only on Theorems 1.2–1.3; all measure-to-dimension implications proved inline).*

Fix any integer base $b \ge 2$ and **any** $\alpha \in [0, 1]$. Equip $\Omega_\alpha$ with the compact product topology of finite discrete permutation groups.
1. **Strict interior range, continuity, and compact support identity:** For every $\boldsymbol{\sigma} \in \Omega_\alpha$, $\{U_b(\boldsymbol{\sigma})\}$ lies strictly inside the compact interior subinterval $[1/6, 47/48] \subset (0, 1)$ when $b = 2$ and $[b^{-2}, 47/54] \subset (0, 1)$ when $b \ge 3$. The map $\boldsymbol{\sigma} \mapsto \{U_b(\boldsymbol{\sigma})\}$ is continuous on $\Omega_\alpha$, and the topological support $K_\alpha := \mathrm{supp}(\mu_\alpha)$ equals the exact compact image $\{U_b(\Omega_\alpha)\} \subset (0, 1)$.
2. **Uniform Frostman bound, finite $s$-energy, and exact local dimension $1 - \alpha$:** For every $\varepsilon > 0$ there exists $M_{b, \varepsilon} \ge 1$ such that $\mu_\alpha(B(x, r)) \le M_{b, \varepsilon} r^{\max(0, 1 - \alpha - \varepsilon)}$ for all $x \in [0, 1)$ and $0 < r \le 1$; hence $\underline{d}_{\mu_\alpha}(x) \ge 1 - \alpha$ for **every** $x \in [0, 1)$ (and for $\alpha < 1$, the Riesz $s$-energy $\iint_{[0, 1)^2} |x - y|^{-s} d\mu_\alpha(x) d\mu_\alpha(y) < \infty$ for every $0 < s < 1 - \alpha$). Moreover, for $\mu_\alpha$-almost every $x \in [0, 1)$,
   $$
   \underline{d}_{\mu_\alpha}(x) = \overline{d}_{\mu_\alpha}(x) = \lim_{r \downarrow 0} \frac{\log \mu_\alpha(B(x, r))}{\log r} = 1 - \alpha. \tag{2.4}
   $$
3. **Exact equality of all lower/upper measure and support dimensions:** For **every** $\alpha \in [0, 1]$ (including $\alpha = 0$ where all equal $1$, without claiming absolute continuity of $\mu_0$ with respect to Lebesgue measure, and $\alpha = 1$ where $K_1 = \{\{U_b^{\mathrm{nat}}\}\}$ is a single atom of dimension $0$),
   $$
   \underline{\dim}_H(\mu_\alpha) = \overline{\dim}_H(\mu_\alpha) = \underline{\dim}_P(\mu_\alpha) = \overline{\dim}_P(\mu_\alpha) = \dim_H(K_\alpha) = \dim_P(K_\alpha) = \underline{\dim}_B(K_\alpha) = \overline{\dim}_B(K_\alpha) = 1 - \alpha. \tag{2.5}
   $$
   *(The identical dimension equalities hold on $\mathbb{R}$ for $\tilde{\mu}_\alpha := \mathrm{Law}_{\mathbb{P}_\alpha}(U_b)$ and $\widetilde{K}_\alpha := U_b(\Omega_\alpha)$, since $U_b \in (0, 1)$ for $b \ge 3$ and $U_2 \in (7/6, 5/4) \sqcup (91/96, 47/48)$ maps onto $K_\alpha$ for $b = 2$ by piecewise translation by $-1$ and $0$ on two disjoint compact intervals.)*

*Proof.*
(1) By `GF-595` Lemma 2.1(2), for $b \ge 3$ every $\boldsymbol{\sigma} \in \Omega_0$ satisfies $b^{-2} < \mathrm{Tail}_0(\boldsymbol{\sigma}) = U_b(\boldsymbol{\sigma}) < 47/54 < 1$; for $b = 2$, $p_1 = 2$ gives $7/6 < U_2(\boldsymbol{\sigma}) < 5/4$ (so $\{U_2(\boldsymbol{\sigma})\} = U_2(\boldsymbol{\sigma}) - 1 \in (1/6, 1/4)$) and $p_1 = 3$ gives $91/96 < U_2(\boldsymbol{\sigma}) < 47/48$ (so $\{U_2(\boldsymbol{\sigma})\} = U_2(\boldsymbol{\sigma}) \in (91/96, 47/48)$). If $\boldsymbol{\sigma}, \boldsymbol{\sigma}' \in \Omega_\alpha$ agree on classes $1 \le k \le K$, they share $\mathbf{p}_{\le M_K}$ and differ in $U_b$ by $|\mathrm{Tail}_{M_K}(\boldsymbol{\sigma}) - \mathrm{Tail}_{M_K}(\boldsymbol{\sigma}')| < (1 + b^{-2}) b^{-S_{M_K}} \to 0$ as $K \to \infty$, proving continuity of $\boldsymbol{\sigma} \mapsto U_b(\boldsymbol{\sigma})$ (and hence of $\boldsymbol{\sigma} \mapsto \{U_b(\boldsymbol{\sigma})\}$ since $U_b(\Omega_\alpha)$ avoids $\mathbb{Z}$). Thus $K_\alpha' := \{U_b(\Omega_\alpha)\}$ is compact with $\mu_\alpha(K_\alpha') = 1$, giving $\mathrm{supp}(\mu_\alpha) \subseteq K_\alpha'$; conversely, every open neighborhood of $\{U_b(\boldsymbol{\sigma}_0)\}$ contains the image of a finite-prefix cylinder $\{\boldsymbol{\sigma} \in \Omega_\alpha : \mathbf{p}_{\le M_K}(\boldsymbol{\sigma}) = \mathbf{p}_{\le M_K}(\boldsymbol{\sigma}_0)\}$, which has positive $\mathbb{P}_\alpha$-measure $(|\mathcal{H}_{M_K}^\alpha|)^{-1} > 0$, proving $\mathrm{supp}(\mu_\alpha) = K_\alpha'$.

(2) At $\alpha = 1$, $\mu_1 = \delta_{\{U_b^{\mathrm{nat}}\}}$ has $\mu_1(B(x, r)) = 1$ at $x = \{U_b^{\mathrm{nat}}\}$ for all $r > 0$, giving $\underline{d}_{\mu_1}(x) = \overline{d}_{\mu_1}(x) = 0 = 1 - \alpha$ $\mu_1$-a.s., and $\mu_1(B(x, r)) = 0$ for small $r$ when $x \ne \{U_b^{\mathrm{nat}}\}$ (where $\log 0 = -\infty$ gives $\underline{d}_{\mu_1}(x) = +\infty \ge 0$). Assume $0 \le \alpha < 1$. If $\varepsilon \ge 1 - \alpha$, then $\max(0, 1 - \alpha - \varepsilon) = 0$ and $\mu_\alpha(B(x, r)) \le 1 = r^0$ holds trivially with $M_{b, \varepsilon} = 1$. Now fix strict $0 < \varepsilon < 1 - \alpha$. By Theorem 1.2(2), there exists $n_1 = n_1(b, \varepsilon) \ge 3$ such that $E_b(n) \le \varepsilon n$ for all $n \ge n_1$. For any $x \in [0, 1)$ and $0 < r \le \frac{1}{2} b^{-n_1}$, put $n := \lfloor -\log_b(2 r) \rfloor \ge n_1$ so $b^{-(n + 1)} < 2 r \le b^{-n}$; then $B(x, r)$ has length $\le 2 r \le b^{-n}$, so (1.9) and $1 - \alpha - \varepsilon > 0$ yield
$$
\mu_\alpha\bigl(B(x, r)\bigr) \;\le\; b^{-(1 - \alpha - \varepsilon) n} \;\le\; b^{1 - \alpha - \varepsilon} (2 r)^{1 - \alpha - \varepsilon}.
$$
Enlarging $M_{b, \varepsilon} \ge 1$ for $r > \frac{1}{2} b^{-n_1}$ gives the uniform Frostman bound across $(0, 1]$, whence $\underline{d}_{\mu_\alpha}(x) \ge 1 - \alpha - \varepsilon$ for all $x \in [0, 1)$ (and letting $\varepsilon \downarrow 0$ gives $\underline{d}_{\mu_\alpha}(x) \ge 1 - \alpha$ everywhere). For $0 < s < 1 - \alpha$, since $|x - y| < 1$ on $[0, 1)^2$ satisfies $|x - y|^{-s} = 1 + \int_{|x - y|}^{1} s r^{-s - 1} \, dr$ (for $x \ne y$, while $\mu_\alpha(\{x\}) = 0$), layer-cake integration with $\varepsilon := \frac{1 - \alpha - s}{2} \in (0, 1 - \alpha)$ yields $\int_{[0, 1)} |x - y|^{-s} d\mu_\alpha(y) = 1 + \int_0^1 s r^{-s - 1} \mu_\alpha(B(x, r)) \, dr \le 1 + s M_{b, \varepsilon} \int_0^1 r^{\varepsilon - 1} \, dr = 1 + \frac{s M_{b, \varepsilon}}{\varepsilon} < \infty$ uniformly in $x$ (with constant depending on $b, \alpha, s$ via $\varepsilon$).

For the matching $\mu_\alpha$-a.e. upper bound $\overline{d}_{\mu_\alpha}(x) \le 1 - \alpha$, recall from the proof of Theorem 1.3(1)–(2) that for every $n \ge 3$, $K_\alpha$ is covered by a collection $\mathcal{W}_n \subseteq \Sigma_b^n$ of aligned base-$b$ length-$n$ intervals $I_w^{(b)}$ of cardinality $|\mathcal{W}_n| \le 2 |\mathcal{H}_{J(n)}^\alpha| \le b^{(1 - \alpha) n + C_b' n / \log n}$. Fix $\varepsilon > 0$ and define the light union $L_n(\varepsilon) := \bigcup\bigl\{I_w^{(b)} : w \in \mathcal{W}_n,\ \mu_\alpha(I_w^{(b)}) < b^{-(1 - \alpha + \varepsilon) n}\bigr\}$. Then
$$
\mu_\alpha\bigl(L_n(\varepsilon)\bigr) \;\le\; |\mathcal{W}_n| \, b^{-(1 - \alpha + \varepsilon) n} \;\le\; b^{-\varepsilon n + C_b' n / \log n},
$$
which is summable over $n \ge 3$. By the First Borel–Cantelli Lemma, for $\mu_\alpha$-a.e. $x \in K_\alpha$ there exists $n_x$ such that for all $n \ge n_x$, the unique $w \in \mathcal{W}_n$ with $x \in I_w^{(b)}$ satisfies $I_w^{(b)} \subseteq B(x, b^{-n})$ and hence $\mu_\alpha(B(x, b^{-n})) \ge \mu_\alpha(I_w^{(b)}) \ge b^{-(1 - \alpha + \varepsilon) n}$. For every $0 < r \le b^{-n_x}$, picking $n = \lceil -\log_b r \rceil \ge n_x$ ($b^{-n} \le r < b^{-(n - 1)}$) gives $\mu_\alpha(B(x, r)) \ge \mu_\alpha(B(x, b^{-n})) \ge b^{-(1 - \alpha + \varepsilon)} r^{1 - \alpha + \varepsilon}$, so $\overline{d}_{\mu_\alpha}(x) \le 1 - \alpha + \varepsilon$. Intersecting over countable $\varepsilon = 1/q$ ($q \in \mathbb{Z}_{\ge 1}$) establishes (2.4).

(3) *Upper bound $\overline{\dim}_B(K_\alpha) \le 1 - \alpha$:* For any $0 < \delta \le b^{-3}$, pick $n = \lceil -\log_b \delta \rceil \ge 3$ ($b^{-n} \le \delta < b^{-(n - 1)}$). Covering $K_\alpha \subset [0, 1)$ by the $|\mathcal{W}_n| \le 2 |\mathcal{H}_{J(n)}^\alpha|$ closed aligned intervals $\overline{I_w^{(b)}} = [w b^{-n}, (w + 1) b^{-n}]$ ($w \in \mathcal{W}_n$) of length $b^{-n} \le \delta$ from (2) (so that binary $p_1 = 2$ branches above $1$ are already reduced modulo $1$ into $[0, 1)$) gives $N_\delta(K_\alpha) \le 2 |\mathcal{H}_{J(n)}^\alpha| \le b^{(1 - \alpha) n + C_b' n / \log n}$, whence $\overline{\dim}_B(K_\alpha) \le 1 - \alpha$.

*Lower bound $\underline{\dim}_H(\mu_\alpha) \ge 1 - \alpha$ (closed-hull Mass Distribution Principle):* At $\alpha = 1$, $1 - \alpha = 0 \le \underline{\dim}_H(\mu_1)$ holds trivially. For $0 \le \alpha < 1$, let $E \subseteq [0, 1)$ be **any** Borel set with $\mu_\alpha(E) > 0$, fix any $0 < s < 1 - \alpha$, and put $\varepsilon := 1 - \alpha - s \in (0, 1 - \alpha)$. Let $E \subseteq \bigcup_{i = 1}^\infty U_i$ be any countable cover (discarding empty sets without changing $\sum_i (\mathrm{diam}\,U_i)^s$). Replace each nonempty $U_i$ by its closed interval hull $J_i := [\inf U_i, \sup U_i]$: then $J_i$ is Borel, $U_i \subseteq J_i$, and $d_i := \mathrm{diam}(J_i) = \mathrm{diam}(U_i) \ge 0$. Pick $x_i \in J_i \cap [0, 1)$ (if $J_i \cap [0, 1) = \emptyset$, $\mu_\alpha(E \cap J_i) = 0$ directly); for every $\eta > 0$, $J_i \cap [0, 1) \subseteq B(x_i, d_i + \eta)$ (avoiding the open-ball endpoint miss $U = \{0, 1/2\} \not\subseteq B(0, 1/2)$). Since $M_{b, \varepsilon} \ge 1$ satisfies $\mu_\alpha(B(x_i, r)) \le M_{b, \varepsilon} r^s$ for $0 < r \le 1$ by (2) and trivially $\mu_\alpha(B(x_i, r)) \le 1 \le M_{b, \varepsilon} r^s$ for $r > 1$, we have $\mu_\alpha(E \cap J_i) \le \mu_\alpha(B(x_i, d_i + \eta)) \le M_{b, \varepsilon} (d_i + \eta)^s$ for all $\eta > 0$. Letting $\eta \downarrow 0$ yields $\mu_\alpha(E \cap J_i) \le M_{b, \varepsilon} d_i^s$ (including when $d_i = 0$). Summing over $i \ge 1$ gives $\sum_{i = 1}^\infty (\mathrm{diam}\,U_i)^s = \sum_{i = 1}^\infty d_i^s \ge M_{b, \varepsilon}^{-1} \sum_{i = 1}^\infty \mu_\alpha(E \cap J_i) \ge M_{b, \varepsilon}^{-1} \mu_\alpha(E) > 0$, whence $\mathcal{H}^s(E) \ge M_{b, \varepsilon}^{-1} \mu_\alpha(E) > 0$ and $\dim_H(E) \ge s$. Letting $s \uparrow 1 - \alpha$ gives $\dim_H(E) \ge 1 - \alpha$; taking the infimum over all Borel $E$ with $\mu_\alpha(E) > 0$ gives $\underline{\dim}_H(\mu_\alpha) \ge 1 - \alpha$. Combining with (2.2), $\underline{\dim}_H(\mu_\alpha) \le \underline{\dim}_P(\mu_\alpha)$, and $\mu_\alpha(K_\alpha) = 1$ yields
$$
1 - \alpha \;\le\; \underline{\dim}_H(\mu_\alpha) \;\le\; \begin{cases} \overline{\dim}_H(\mu_\alpha) \le \dim_H(K_\alpha) \le \underline{\dim}_B(K_\alpha) \\ \underline{\dim}_P(\mu_\alpha) \le \overline{\dim}_P(\mu_\alpha) \le \dim_P(K_\alpha) \end{cases} \;\le\; \overline{\dim}_B(K_\alpha) \;\le\; 1 - \alpha,
$$
proving (2.5). $\square$

---

### 2.2 Multi-radix lower block-entropy and finite-state dimension of typical digit strings

Now fix any integer evaluation radix $g \ge 2$ (allowing both $g = b$ and any $g \ne b$). For any real $x \in \mathbb{R}$, let $x \upharpoonright_m^{(g)} = d_1^{(g)}(x) \cdots d_m^{(g)}(x) \in \Sigma_g^m$ ($d_i^{(g)}(x) := \lfloor g \{g^{i - 1} x\} \rfloor$) denote the first $m$ greedy base-$g$ fractional digits of $\{x\}$, so $\{x\} \in I_{x \upharpoonright_m^{(g)}}^{(g)}$. For any finite string $v = v_1 \cdots v_m \in \Sigma_g^m$ and block length $L \ge 1$ with $m \ge L$:
- **Aligned empirical block entropy ($q := \lfloor m / L \rfloor \ge 1$):** Partition $v_1 \cdots v_{q L}$ into $q$ non-overlapping blocks $B_t := v_{(t - 1) L + 1} \cdots v_{t L} \in \Sigma_g^L$ ($1 \le t \le q$), set $c_w^{\mathrm{al}}(v) := \#\{1 \le t \le q : B_t = w\}$, and define
  $$
  h_{g, L}^{\mathrm{al}}(v) := \frac{1}{L} \sum_{\substack{w \in \Sigma_g^L \\ c_w^{\mathrm{al}}(v) > 0}} \frac{c_w^{\mathrm{al}}(v)}{q} \log_g\!\left(\frac{q}{c_w^{\mathrm{al}}(v)}\right) \in [0, 1]. \tag{2.6}
  $$
- **Sliding empirical block entropy ($M := m - L + 1 \ge 1$):** Set $c_w^{\mathrm{sl}}(v) := \#\{1 \le i \le M : v_i \cdots v_{i + L - 1} = w\}$ and define
  $$
  h_{g, L}^{\mathrm{sl}}(v) := \frac{1}{L} \sum_{\substack{w \in \Sigma_g^L \\ c_w^{\mathrm{sl}}(v) > 0}} \frac{c_w^{\mathrm{sl}}(v)}{M} \log_g\!\left(\frac{M}{c_w^{\mathrm{sl}}(v)}\right) \in [0, 1]. \tag{2.7}
  $$
Define the **lower and upper block-entropy dimensions** of $x$ in base $g$ by
$$
\underline{h}_{\mathrm{blk}}(x; g) := \inf_{L \ge 1} \liminf_{m \to \infty} h_{g, L}^{\mathrm{al}}\bigl(x \upharpoonright_m^{(g)}\bigr), \qquad
\overline{h}_{\mathrm{blk}}(x; g) := \inf_{L \ge 1} \limsup_{m \to \infty} h_{g, L}^{\mathrm{al}}\bigl(x \upharpoonright_m^{(g)}\bigr). \tag{2.8}
$$

#### Theorem 2.2 (Complete low-block-entropy counting bound and simultaneous multi-radix dimension $\ge 1 - \alpha$)
*Evidence label: `Paper proof` (inline method-of-types proof of (2.9)–(2.11) uses zero external dimension theorems, verified for both aligned and sliding windows in Check 3 of [`check_prime_prefix_pools.py`](check_prime_prefix_pools.py); clause (3) invokes Case–Lutz 2021 Theorem 4.9, attributing the finite-alphabet generalization to Bourke–Hitchcock–Vinodchandran 2005 Theorems 5.4 & 5.10, as checked `External input` solely to equate aligned block-entropy dimension with $\dim_{\mathrm{FS}}$ and $\mathrm{Dim}_{\mathrm{FS}}$).*

1. **Exact multinomial method-of-types inequality and low-entropy string count:** For every finite alphabet $S$, every count vector $(c_w)_{w \in S} \in \mathbb{N}^S$, and $q := \sum_{w \in S} c_w$ (with $0^0 := 1$),
   $$
   q! \prod_{w \in S} c_w^{c_w} \;\le\; q^q \prod_{w \in S} c_w! \qquad \Biggl(\text{hence for } q \ge 1,\ \frac{q!}{\prod_{w \in S} c_w!} \le \prod_{\substack{w \in S \\ c_w > 0}} \left(\frac{q}{c_w}\right)^{c_w}\Biggr). \tag{2.9}
   $$
   Consequently, for every radix $g \ge 2$, block length $L \ge 1$, string length $m \ge L$ ($q = \lfloor m / L \rfloor$), and threshold $\beta \in [0, 1]$:
   - The number of strings $v \in \Sigma_g^m$ with $h_{g, L}^{\mathrm{al}}(v) \le \beta$ satisfies
     $$
     \#\bigl\{v \in \Sigma_g^m : h_{g, L}^{\mathrm{al}}(v) \le \beta\bigr\}
     \;\le\; g^{m - q L} \binom{q + g^L - 1}{g^L - 1} g^{\beta q L}
     \;\le\; g^{L - 1} (m + 1)^{g^L} \, g^{\beta m}. \tag{2.10}
     $$
   - For $m \ge 2 L$, partitioning the $M = m - L + 1$ sliding windows into the $L$ offset alignments $r \in \{0, \dots, L - 1\}$ ($q_r := \lfloor (m - r)/L \rfloor \ge 1$, $\sum_{r = 0}^{L - 1} q_r = M$) gives $\#\{v \in \Sigma_g^m : h_{g, L}^{\mathrm{sl}}(v) \le \beta\} \le L \, g^{2 L - 2} (m + 1)^{g^L} g^{\beta m}$.
2. **Simultaneous multi-radix irrationality and lower block-entropy dimension $\ge 1 - \alpha$ (per fixed $\alpha \in [0, 1)$):** Fix any construction base $b \ge 2$ and any $\alpha \in [0, 1)$. There exists a **single** measurable event $\Omega_\alpha^{\mathrm{dim}} \subseteq \Omega_\alpha$ (constructed for that $\alpha$ by countable intersection over $(g, L, t)$, requiring no uniformity in $g$ or $L$) with $\mathbb{P}_\alpha(\Omega_\alpha^{\mathrm{dim}}) = 1$ such that for every $\boldsymbol{\sigma} \in \Omega_\alpha^{\mathrm{dim}}$:
   - **$U_b(\boldsymbol{\sigma}) \notin \mathbb{Q}$ is irrational** (so $\{U_b(\boldsymbol{\sigma})\}$ is not a $g$-adic rational in any base $g \ge 2$); and
   - **For every integer radix $g \ge 2$ and every block length $L \ge 1$ simultaneously,**
     $$
     \liminf_{m \to \infty} h_{g, L}^{\mathrm{al}}\bigl(U_b(\boldsymbol{\sigma}) \upharpoonright_m^{(g)}\bigr) \;\ge\; 1 - \alpha \qquad \text{and} \qquad
     \liminf_{m \to \infty} h_{g, L}^{\mathrm{sl}}\bigl(U_b(\boldsymbol{\sigma}) \upharpoonright_m^{(g)}\bigr) \;\ge\; 1 - \alpha,
     $$
     whence for every $g \ge 2$,
     $$
     1 - \alpha \;\le\; \underline{h}_{\mathrm{blk}}\bigl(U_b(\boldsymbol{\sigma}); g\bigr) \;\le\; \overline{h}_{\mathrm{blk}}\bigl(U_b(\boldsymbol{\sigma}); g\bigr) \;\le\; 1. \tag{2.11}
     $$
3. **Finite-state Hausdorff and strong packing dimensions (`External input` aligned identification):** By Case–Lutz (`arXiv:2109.14574v1`, §4, Theorem 4.9, stating both single-sequence aligned block-entropy identities for arbitrary finite alphabets $\Sigma_g$ of size $g \ge 2$ with Shannon bits divided by $L \log_2 g$ — identical to (2.6) — and attributing the finite-alphabet generalization to Bourke–Hitchcock–Vinodchandran, *Theoret. Comput. Sci.* **349**, 2005, 392–406, §5, Theorems 5.4 & 5.10 for binary sequences), together with the subadditivity/concavity bridge below identifying the outer $\lim_{L \to \infty}$ with $\inf_{L \ge 1}$, every sequence $(d_i^{(g)}(x))_{i \ge 1} \in \Sigma_g^\omega$ satisfies $\dim_{\mathrm{FS}}(x; g) = \underline{h}_{\mathrm{blk}}(x; g)$ and $\mathrm{Dim}_{\mathrm{FS}}(x; g) = \overline{h}_{\mathrm{blk}}(x; g)$. *(No universal sliding-window equality is claimed or needed here: at fixed width $L = 2$, the periodic sequence $0101\ldots$ has aligned pair entropy $0$ vs. sliding pair entropy $\to 1/2$, and Kozachinskiy & Shen 2019, Theorem 1 treats only the binary lower sliding case, whereas clause (2) bounds both aligned and sliding lower limits directly and (2.12) uses only the aligned identity.)* Hence on the same full-measure event $\Omega_\alpha^{\mathrm{dim}}$ (for each fixed $\alpha \in [0, 1)$),
   $$
   1 - \alpha \;\le\; \dim_{\mathrm{FS}}\bigl(U_b(\boldsymbol{\sigma}); g\bigr) \;\le\; \mathrm{Dim}_{\mathrm{FS}}\bigl(U_b(\boldsymbol{\sigma}); g\bigr) \;\le\; 1 \qquad (\forall g \in \mathbb{Z}_{\ge 2}). \tag{2.12}
   $$
   *(At $\alpha = 1$, $0 \le \dim_{\mathrm{FS}}(U_b^{\mathrm{nat}}; g) \le \mathrm{Dim}_{\mathrm{FS}}(U_b^{\mathrm{nat}}; g) \le 1$ is vacuous on the left, while irrationality and $\dim_{\mathrm{FS}}(U_b^{\mathrm{nat}}; g) > 0$ remain `Open`.)*

*Proof.*
(1) If $q = 0$, every $c_w = 0$ and both sides of (2.9) equal $1$ (including on an empty alphabet $S = \emptyset$). For $q \ge 1$, retaining the single diagonal term $(c_w)_{w \in S}$ in the multinomial expansion of $q^q = (\sum_{w \in S} c_w)^q$ gives $q^q \ge \frac{q!}{\prod_{w \in S} c_w!} \prod_{w \in S} c_w^{c_w}$; clearing $\prod_{w \in S} c_w!$ yields (2.9). Applying (2.9) to $S = \Sigma_g^L$ shows that each type vector $(c_w)_{w \in \Sigma_g^L}$ with $\sum_w c_w = q$ and normalized entropy $\frac{1}{L} \sum_{c_w > 0} \frac{c_w}{q} \log_g(q / c_w) \le \beta$ occurs for exactly $\frac{q!}{\prod_w c_w!} \le \prod_{c_w > 0} (q / c_w)^{c_w} = g^{q L \, h_{g, L}^{\mathrm{al}}} \le g^{\beta q L}$ length-$(q L)$ prefixes, while the remaining $m - q L \le L - 1$ trailing digits take $g^{m - q L} \le g^{L - 1}$ values and the number of weak compositions $\sum_{w \in \Sigma_g^L} c_w = q$ is $\binom{q + g^L - 1}{g^L - 1} \le (q + 1)^{g^L} \le (m + 1)^{g^L}$, proving (2.10).

For sliding windows ($m \ge 2 L$, $M = m - L + 1$), let $\hat{p}^{\mathrm{sl}}$ be the sliding empirical distribution on $\Sigma_g^L$, and for each offset $r \in \{0, \dots, L - 1\}$ let $\hat{p}^{\mathrm{al}, r}$ be the aligned empirical distribution of the $q_r = \lfloor (m - r) / L \rfloor$ consecutive blocks of $v_{r + 1} \cdots v_{r + q_r L}$. Since $\sum_{r = 0}^{L - 1} q_r = M$ and $\hat{p}^{\mathrm{sl}} = \sum_{r = 0}^{L - 1} \frac{q_r}{M} \hat{p}^{\mathrm{al}, r}$, concavity of Shannon entropy $P \mapsto -\frac{1}{L} \sum_w P(w) \log_g P(w)$ yields
$$
h_{g, L}^{\mathrm{sl}}(v) \;\ge\; \sum_{r = 0}^{L - 1} \frac{q_r}{M} \, h_{g, L}^{\mathrm{al}}\bigl(v_{r + 1} \cdots v_{r + q_r L}\bigr) \;\ge\; \min_{0 \le r < L} h_{g, L}^{\mathrm{al}}\bigl(v_{r + 1} \cdots v_{r + q_r L}\bigr).
$$
Thus $h_{g, L}^{\mathrm{sl}}(v) \le \beta$ forces $h_{g, L}^{\mathrm{al}}(v_{r + 1} \cdots v_{r + q_r L}) \le \beta$ for at least one $r \in \{0, \dots, L - 1\}$. For each fixed $r$, there are $r \le L - 1$ leading digits and $m - r - q_r L \le L - 1$ trailing digits, leaving at most $2 L - 2$ unconstrained boundary digits outside $v_{r + 1} \cdots v_{r + q_r L}$; applying (2.10) to the aligned core bounds the $r$-fiber by $g^{2 L - 2} (q_r + 1)^{g^L} g^{\beta q_r L} \le g^{2 L - 2} (m + 1)^{g^L} g^{\beta m}$, and summing over $0 \le r < L$ multiplies by $L$.

(2) Fix $\alpha \in [0, 1)$. For each fixed $x_0 \in \mathbb{Q}$, Theorem 1.2(2) gives $\mathbb{P}_\alpha(\{U_b\} = \{x_0\}) \le \inf_{n \ge 3} b^{-(1 - \alpha) n + E_b(n)} = 0$; since $\mathbb{Q}$ is countable, $\mathbb{P}_\alpha(U_b \in \mathbb{Q}) = 0$. Now fix any $(g, L, t) \in \mathbb{Z}_{\ge 2} \times \mathbb{Z}_{\ge 1} \times \mathbb{Z}_{\ge 1}$ with $\varepsilon := 1/t \le 1 - \alpha$, and put $\beta := 1 - \alpha - \varepsilon \in [0, 1)$. For any $m \ge \max(2 L, \lceil 3 \log_g b \rceil)$, set $n := \lfloor m \log_b g \rfloor \ge 3$ ($b^n \le g^m < b^{n + 1}$). By `GF-595` Lemma 3.1(1) (verified in Check 3) and Theorem 1.2(2), every base-$g$ length-$m$ cylinder $I_v^{(g)}$ ($v \in \Sigma_g^m$) is covered by at most $2$ aligned base-$b$ length-$n$ cylinders, so
$$
\mathbb{P}_\alpha\bigl(\{U_b\} \in I_v^{(g)}\bigr)
\;\le\; 2 \, b^{-(1 - \alpha) n + E_b(n)}
\;<\; 2 b^{1 - \alpha} g^{-(1 - \alpha) m} b^{E_b(\lfloor m \log_b g \rfloor)}
= g^{-(1 - \alpha) m + E_{b, g}(m)},
$$
where $E_{b, g}(m) := \log_g(2 b^{1 - \alpha}) + (\log_g b) E_b(\lfloor m \log_b g \rfloor) = O_{b, g}\!\left(\frac{m \log \log m}{\log m}\right) = o_{b, g}(m)$. Union-bounding over all $v \in \Sigma_g^m$ with $\min\bigl(h_{g, L}^{\mathrm{al}}(v), h_{g, L}^{\mathrm{sl}}(v)\bigr) \le 1 - \alpha - \varepsilon$ via (1) gives, for all sufficiently large $m \ge m_0(b, g, L, \alpha, t)$ where $E_{b, g}(m) + \log_g\bigl((L + 1) g^{2 L - 1} (m + 1)^{g^L}\bigr) \le \frac{\varepsilon}{2} m$,
$$
\mathbb{P}_\alpha\Bigl(\min\bigl(h_{g, L}^{\mathrm{al}}(U_b \upharpoonright_m^{(g)}),\, h_{g, L}^{\mathrm{sl}}(U_b \upharpoonright_m^{(g)})\bigr) \le 1 - \alpha - \frac{1}{t}\Bigr)
\;\le\; (L + 1) g^{2 L - 1} (m + 1)^{g^L} g^{(1 - \alpha - \varepsilon) m} \cdot g^{-(1 - \alpha) m + E_{b, g}(m)}
\;\le\; g^{-\frac{1}{2 t} m}.
$$
Because $\sum_{m = 1}^\infty g^{-m / (2 t)} < \infty$, the First Borel–Cantelli Lemma gives $\liminf_{m \to \infty} h_{g, L}^{\mathrm{al}}(U_b \upharpoonright_m^{(g)}) \ge 1 - \alpha - 1/t$ and $\liminf_{m \to \infty} h_{g, L}^{\mathrm{sl}}(U_b \upharpoonright_m^{(g)}) \ge 1 - \alpha - 1/t$ on an event of $\mathbb{P}_\alpha$-measure $1$. Intersecting over the **countable** set of all $(g, L, t) \in \mathbb{Z}_{\ge 2} \times \mathbb{Z}_{\ge 1} \times \mathbb{Z}_{\ge \lceil 1/(1 - \alpha) \rceil}$ together with $\{U_b \notin \mathbb{Q}\}$ produces $\Omega_\alpha^{\mathrm{dim}}$ with $\mathbb{P}_\alpha(\Omega_\alpha^{\mathrm{dim}}) = 1$ satisfying all claims of (2).

(3) In Case–Lutz (`arXiv:2109.14574v1`, Theorem 4.9), the inner limit runs over aligned block counts $q \to \infty$ (identical to $m \to \infty$ since $h_{g, L}^{\mathrm{al}}(x \upharpoonright_m^{(g)})$ depends only on $q = \lfloor m / L \rfloor$) and the outer operation is $\lim_{L \to \infty}$. To verify $\lim_{L \to \infty} = \inf_{L \ge 1}$ in (2.8), fix any $L, t \ge 1$: for $m \ge t L$, put $q' := \lfloor m / (t L) \rfloor$ and $q := \lfloor m / L \rfloor \in [t q', t q' + t - 1]$. The empirical distribution $\hat{P}_{t L}$ of the $q'$ aligned $(t L)$-blocks on $\Sigma_g^{t L}$ has $L$-block component marginals $\hat{P}_{L, 1}, \dots, \hat{P}_{L, t}$ satisfying $\frac{1}{t L} H_g(\hat{P}_{t L}) \le \frac{1}{t} \sum_{j = 1}^t \frac{1}{L} H_g(\hat{P}_{L, j}) \le \frac{1}{L} H_g\bigl(\frac{1}{t} \sum_{j = 1}^t \hat{P}_{L, j}\bigr)$ by subadditivity and concavity of Shannon entropy. Dropping the $q - t q' < t$ trailing $L$-blocks shifts the empirical $L$-block distribution in total variation by $< t / q \to 0$ as $m \to \infty$, so uniform continuity of $H_g$ on the finite simplex $\Delta(\Sigma_g^L)$ yields $\liminf_{m \to \infty} h_{g, t L}^{\mathrm{al}}(x \upharpoonright_m^{(g)}) \le \liminf_{m \to \infty} h_{g, L}^{\mathrm{al}}(x \upharpoonright_m^{(g)})$ and $\limsup_{m \to \infty} h_{g, t L}^{\mathrm{al}}(x \upharpoonright_m^{(g)}) \le \limsup_{m \to \infty} h_{g, L}^{\mathrm{al}}(x \upharpoonright_m^{(g)})$. Passing to $t \to \infty$ along multiples $t L$ shows the outer limit in Theorem 4.9 is at most the value at every $L \ge 1$, hence equals $\inf_{L \ge 1}$. Substituting (2.11) proves (2.12). $\square$

---

### 2.3 Separating ensemble support dimension from individual shift-orbit dimension, and non-implication of normality

#### Proposition 2.3 (Why $\overline{\dim}_B(\mathrm{supp}\,\mu_\alpha) = 1 - \alpha$ does not upper-bound $\dim_{\mathrm{FS}}$, and why positive dimension gives no normality conclusion)
*Evidence label: `Paper proof` (concrete arithmetic witnesses verified in Check 3 of [`check_prime_prefix_pools.py`](check_prime_prefix_pools.py)).*

1. **Ensemble support dimension vs. individual finite-state dimension (truncated reciprocal-prime separator):** Consider `GF-590`'s truncated reciprocal-prime series $C_b^{\mathrm{rec}}(\boldsymbol{\sigma}) := \sum_{j = 1}^\infty B_b(p_j) b^{-S_j}$ under the **same** $\alpha$-prefix pool law $\mathbb{P}_\alpha$ ($\alpha \in [0, 1]$), with law $\nu_\alpha^{\mathrm{rec}} := \mathrm{Law}_{\mathbb{P}_\alpha}(C_b^{\mathrm{rec}})$.
   - At any cut $n$ ($S_{J-1} < n \le S_J$, $\ell = n - S_{J-1}$), fixing $\mathbf{p}_{\le J} \in \mathcal{H}_J^\alpha$ fixes the exact first $S_J \ge n$ base-$b$ digits of $C_b^{\mathrm{rec}}(\boldsymbol{\sigma})$ (zero carry across blocks), so $\mathrm{supp}(\nu_\alpha^{\mathrm{rec}})$ is covered by $|\mathcal{H}_{J(n)}^\alpha| \le b^{(1 - \alpha) n + O_b(n/\log n)}$ intervals of length $b^{-n}$. Conversely, `Phase78PrimeBlocks.card_blockVal_preimage_le_base` bounds the preimages in $\mathcal{P}_{k_j}(b)$ of each complete block word by $\le b$ (including the exceptional zero block at $p = b$), while the $\ell$ observed digits of the final block $B_b(p_J)$ admit $b^{K - \ell}$ completions to a $K$-digit word and hence at most $b \cdot b^{K - \ell} = b^{K - \ell + 1}$ prime preimages in $\mathcal{P}_K(b)$ — giving the exact same branching upper bound as (1.8), $\nu_\alpha^{\mathrm{rec}}(I_w^{(b)}) \le b^{-(1 - \alpha) n + O_b(n \log \log n / \log n)}$, and **$\underline{\dim}_H(\nu_\alpha^{\mathrm{rec}}) = \overline{\dim}_B(\mathrm{supp}\,\nu_\alpha^{\mathrm{rec}}) = 1 - \alpha$** (at $\alpha = 1$, $\mathrm{supp}\,\nu_1^{\mathrm{rec}} = \{C_b^{\mathrm{rec, nat}}\}$ has box dimension $0$).
   - **Yet** `GF-590` ([Phase 78 Theorem 2.4](../../phase78/Primes/README.md)) uses only full-class prime counts $m_k$ and the bounded preimage multiplicity ($\le b$), both invariant under arbitrary intra-class reorderings. Hence **every** realization $C_b^{\mathrm{rec}}(\boldsymbol{\sigma})$ ($\forall \boldsymbol{\sigma} \in \Omega_\alpha$, $\forall \alpha \in [0, 1]$, including $\alpha = 1$ of zero support dimension) is **deterministically normal in base $b$**, and therefore satisfies
     $$
     \dim_{\mathrm{FS}}\bigl(C_b^{\mathrm{rec}}(\boldsymbol{\sigma}); b\bigr) = \mathrm{Dim}_{\mathrm{FS}}\bigl(C_b^{\mathrm{rec}}(\boldsymbol{\sigma}); b\bigr) = 1 \;>\; 1 - \alpha \qquad (\forall \alpha \in (0, 1]).
     $$
   *Structural reason:* $\overline{\dim}_B(\mathrm{supp}\,\mu_\alpha)$ measures **inter-realization** variation across $\Omega_\alpha$ at shift $0$, whereas $\dim_{\mathrm{FS}}(x; g)$ measures **intra-realization shift-orbit** complexity along $\{g^t x\}_{t \ge 0}$. (Empty pool indices $u \in \mathcal{U}_k^\alpha(b)$ contribute zero digits, so deterministic pool ordering does not yield an automatic additive $\alpha + (1 - \alpha)$ orbit-entropy split; in $C_b^{\mathrm{rec}}$ full orbit entropy $1$ follows from prime-block equidistribution across $\mathcal{P}_k(b)$ without carries, whereas in $U_b(\boldsymbol{\sigma})$ continuing carries couple slots and leave $\dim_{\mathrm{FS}}(U_b; g) > 1 - \alpha$ `Open` for $0 < \alpha \le 1$.)
2. **Positive dimension ($< 1$) implies neither normality nor simple normality:** For **every** radix $g \ge 2$ and **every** $\alpha \in (0, 1)$, there exist Borel probability measures $\nu$ on $[0, 1)$ satisfying $\underline{\dim}_H(\nu) = \overline{\dim}_H(\nu) \ge 1 - \alpha$ and $\dim_{\mathrm{FS}}(x; g) = \mathrm{Dim}_{\mathrm{FS}}(x; g) \ge 1 - \alpha$ for $\nu$-a.e. $x$, while $\nu$-a.e. $x$ **fails both base-$g$ normality and base-$g$ simple normality**:
   - *Uniform allowed $L$-blocks in every radix $g \ge 2$ (including $g = 2$, with $L = 1$ recovering single-digit omission $\log_g(g - 1)$ for $g \ge 3$):* Choose $L \ge 1$ so $A := g^L - 1 > g^{(1 - \alpha) L}$ (e.g. $g = 2, L = 4$: $15^4 = 50{,}625 > 32{,}768 = 2^{15} \implies \frac{1}{4} \log_2 15 > \frac{15}{16}$; or $g = 10, L = 1$: $9^{20} > 10^{19} \implies \log_{10} 9 > \frac{19}{20}$, noting single-digit omission $L = 1$ alone only attains $\log_g(g - 1)$), and let $\nu$ be the law of $x = \sum_{t = 1}^\infty W_t g^{-t L}$ with i.i.d. uniform blocks $W_t \in \Sigma_g^L \setminus \{0^L\}$ (viewed as $L$ base-$g$ digits). Then $\underline{\dim}_H(\nu) = \overline{\dim}_H(\nu) = \overline{\dim}_B(\mathrm{supp}\,\nu) = \frac{\log_g A}{L} > 1 - \alpha$, and $\nu$-a.s. $\dim_{\mathrm{FS}}(x; g) = \mathrm{Dim}_{\mathrm{FS}}(x; g) = \frac{\log_g A}{L} > 1 - \alpha$, while $x$ omits the sliding word $0^{2 L - 1}$ everywhere **and** has limiting digit-$0$ frequency $\frac{g^{L - 1} - 1}{g^L - 1} < \frac{1}{g}$ (failing simple normality in base $g$).
   - *Binary simple nonnormality at exact dimension $1 - \alpha \in (0, 1)$:* Choosing $p \in (0, 1/2)$ with $h_2(p) := -p \log_2 p - (1 - p) \log_2(1 - p) = 1 - \alpha$, the law $\nu$ of i.i.d. $\mathrm{Bernoulli}(p)$ binary digits satisfies $\underline{\dim}_H(\nu) = \overline{\dim}_H(\nu) = \underline{\dim}_P(\nu) = \overline{\dim}_P(\nu) = 1 - \alpha$ and $\dim_{\mathrm{FS}}(x; 2) = \mathrm{Dim}_{\mathrm{FS}}(x; 2) = 1 - \alpha$ for $\nu$-a.e. $x$, while $\frac{1}{N} \sum_{i = 1}^N d_i^{(2)}(x) \to p \ne 1/2$ fails binary simple normality $\nu$-a.s.

*Proof of Proposition 2.3(2).* Under both non-atomic product laws, the set of sequences eventually equal to digit $g - 1$ has measure $0$, so outside a $\nu$-null set the generated digit sequence coincides with the greedy base-$g$ expansion $x \upharpoonright^{(g)}$.
- *Uniform allowed $L$-blocks ($A = g^L - 1$):* Every prefix $v \in \Sigma_g^m$ constrains the first $\lfloor m / L \rfloor$ independent aligned $L$-blocks, so $\nu(I_v^{(g)}) \le A^{-\lfloor m / L \rfloor} \le A \cdot g^{-m \frac{\log_g A}{L}}$, while at lengths $m = q L$ exactly $A^q$ prefixes have positive mass ($A^{-q}$ each). Covering any ball $B(x, r)$ ($g^{-(m + 1)} < 2 r \le g^{-m}$) by at most two length-$m$ base-$g$ cylinders gives $\nu(B(x, r)) \ll_{g, L} r^{\frac{\log_g A}{L}}$ and $\underline{\dim}_H(\nu) \ge \frac{\log_g A}{L}$ via the closed-hull Mass Distribution Principle, while the $A^q$ closed cylinders at scale $g^{-q L}$ give $\overline{\dim}_B(\mathrm{supp}\,\nu) \le \frac{\log_g A}{L}$. Applying the method-of-types union bound (2.10) against $\nu(I_v^{(g)}) \le A^{-\lfloor m / L \rfloor}$ gives $\underline{h}_{\mathrm{blk}}(x; g) = \dim_{\mathrm{FS}}(x; g) \ge \frac{\log_g A}{L}$ $\nu$-a.s.; conversely, at width $L$ every prefix uses at most $A$ distinct aligned $L$-blocks, so $h_{g, L}^{\mathrm{al}}(x \upharpoonright_m^{(g)}) \le \frac{\log_g A}{L}$ identically and $\mathrm{Dim}_{\mathrm{FS}}(x; g) = \overline{h}_{\mathrm{blk}}(x; g) \le \frac{\log_g A}{L}$. Every window of $2 L - 1$ consecutive digits contains a complete aligned $L$-block $\ne 0^L$, omitting $0^{2 L - 1}$. Across all $g^L$ words in $\Sigma_g^L$ there are $L g^{L - 1}$ zeros; deleting $0^L$ leaves $L(g^{L - 1} - 1)$ zeros across $A = g^L - 1$ equally likely blocks, so by the Strong Law of Large Numbers (SLLN) the digit-$0$ frequency converges $\nu$-a.s. to $\frac{g^{L - 1} - 1}{g^L - 1} < \frac{1}{g}$ (since $g^L - g < g^L - 1$).
- *Biased binary $\mathrm{Bernoulli}(p)$ digits ($p \in (0, 1/2)$, $h_2(p) = 1 - \alpha$):* Discarding the countable dyadic rationals, SLLN gives a Borel set $E \subset [0, 1)$ with $\nu(E) = 1$ on which $\frac{1}{m} \sum_{i = 1}^m d_i^{(2)}(x) \to p \ne 1/2$ and $-\frac{1}{m} \log_2 \nu(I_{x \upharpoonright_m^{(2)}}^{(2)}) \to h_2(p)$. For any rational $\eta \in (0, h_2(p))$, decompose $E = \bigcup_{M = 1}^\infty E_{M, \eta}$ where $E_{M, \eta} := \bigl\{x \in E : \forall m \ge M,\ 2^{-(h_2(p) + \eta) m} \le \nu(I_{x \upharpoonright_m^{(2)}}^{(2)}) \le 2^{-(h_2(p) - \eta) m}\bigr\}$. For fixed $M$ and every $m \ge M$, the pairwise disjoint binary length-$m$ cylinders meeting $E_{M, \eta}$ each have $\nu$-mass $\ge 2^{-(h_2(p) + \eta) m}$, so there are at most $2^{(h_2(p) + \eta) m}$ of them, giving $\overline{\dim}_B(E_{M, \eta}) \le h_2(p) + \eta$; countable stability (and (2.1)) over $M \ge 1$ then gives $\overline{\dim}_H(\nu) \le \overline{\dim}_P(\nu) \le \dim_P(E) \le \sup_{M \ge 1} \overline{\dim}_B(E_{M, \eta}) \le h_2(p) + \eta$. Conversely, for any Borel $F \subseteq [0, 1)$ with $\nu(F) > 0$, choose $M \ge 1$ with $\nu(F \cap E_{M, \eta}) > 0$; every closed interval $J \subseteq [0, 1)$ of diameter $d \in (0, 2^{-M}]$ ($2^{-(m + 1)} < d \le 2^{-m}$, $m \ge M$) meets at most two binary length-$m$ cylinders, each having $\nu(\cdot \cap E_{M, \eta}) \le 2^{-(h_2(p) - \eta) m} \le 2^{h_2(p) - \eta} d^{h_2(p) - \eta}$, so the closed-hull Mass Distribution Principle gives $\dim_H(F) \ge \dim_H(F \cap E_{M, \eta}) \ge h_2(p) - \eta$. Letting $\eta \downarrow 0$ yields $\underline{\dim}_H(\nu) = \overline{\dim}_H(\nu) = \underline{\dim}_P(\nu) = \overline{\dim}_P(\nu) = h_2(p) = 1 - \alpha$. Finally, for each aligned width $L \ge 1$, SLLN on $\Sigma_2^L$ implies that the aligned empirical $L$-block distribution converges $\nu$-a.s. to the product law $\mathrm{Bernoulli}(p)^{\otimes L}$ of normalized entropy $\frac{1}{L}(L h_2(p)) = h_2(p)$, so $\lim_{m \to \infty} h_{2, L}^{\mathrm{al}}(x \upharpoonright_m^{(2)}) = h_2(p)$ for all $L \ge 1$ and $\dim_{\mathrm{FS}}(x; 2) = \mathrm{Dim}_{\mathrm{FS}}(x; 2) = 1 - \alpha$ $\nu$-a.s. $\square$

---

## 3. Deterministic natural prime order $U_b^{\mathrm{nat}}$ ($\alpha = 1$): all-shift Weyl reduction and classwise mixed Fourier controls (C81-5)

At $\alpha = 1$, $\Omega_1 = \{\boldsymbol{\sigma}^{\mathrm{nat}}\}$ reduces to deterministic increasing prime order $2 = p_1 < p_2 < p_3 < \cdots$, with $U_b^{\mathrm{nat}} = \sum_{j = 1}^\infty b^{-S_{j - 1}} \frac{b^{k_j - 1}}{p_j}$. Recall from `GF-595` Proposition 3.4 that at slot start $S_{j - 1}$ ($j \ge 1$),
$$
\bigl\{b^{S_{j - 1}} U_b^{\mathrm{nat}}\bigr\} = \left\{\Phi_{j - 1} + \frac{b^{k_j - 1}}{p_j} + \eta_j\right\}, \qquad
\Phi_{j - 1} := \bigl\{b^{S_{j - 1}} \alpha_{j - 1}^{\mathrm{nat}}\bigr\} = \left\{\sum_{i = 1}^{j - 1} \frac{b^{S_{j - 1} - S_{i - 1} + k_i - 1} \bmod p_i}{p_i}\right\} \in [0, 1), \tag{3.1}
$$
where $\eta_j := b^{S_{j - 1}} \mathrm{Tail}_j^{\mathrm{nat}} \in \bigl(b^{-(k_j + 1)}, \tau_j^{\mathrm{nat}} b^{-k_j}\bigr)$ ($\tau_j^{\mathrm{nat}} = 1$ for all $j > \pi(b)$, and $\tau_j^{\mathrm{nat}} \le 1 + b^{-2} \le 5/4$ universally).

### 3.1 Exact $O_{b, h}(1 / \log N)$ Weyl reduction to tail-free mixed Fourier correlations and intra-class triangular law

#### Theorem 3.1 (Reduction of base-$b$ Weyl sums of $U_b^{\mathrm{nat}}$ to tail-free mixed Fourier correlations, and exact intra-class triangular expansion)
*Evidence label: `Paper proof` (finite bounds and recurrences verified across $280$ append steps, $469$ intra-class triangular slots, $9{,}250$ off-base lag residues, and $3$ full Weyl prefix comparisons in Checks 4–5 of [`check_prime_prefix_pools.py`](check_prime_prefix_pools.py)).*

Fix an integer base $b \ge 2$.
1. **Coupled offset recurrence, intra-class triangular identity, and non-decaying all-history memory:** The deterministic incoming offsets $(\Phi_{j - 1})_{j \ge 1}$ obey
   $$
   \Phi_0 = 0, \qquad \Phi_j = \left\{b^{k_j} \left(\Phi_{j - 1} + \frac{b^{k_j - 1}}{p_j}\right)\right\} \quad (j \ge 1). \tag{3.2}
   $$
   Within any digit-length class $\mathcal{P}_k(b) = \{p_{M_{k - 1} + 1} < \cdots < p_{M_k}\}$ ($1 \le m \le m_k$), iterating (3.2) across constant block length $k$ yields the closed triangular formula
   $$
   \Phi_{M_{k - 1} + m - 1} = \left\{b^{(m - 1) k} \Phi_{M_{k - 1}} + \sum_{t = 1}^{m - 1} \frac{b^{(m - t) k + k - 1} \bmod p_{M_{k - 1} + t}}{p_{M_{k - 1} + t}}\right\}. \tag{3.3}
   $$
   Furthermore, for **every** earlier off-base prime $p_i \nmid b$ ($1 \le i < j$), the exponent $e_{j - 1, i} := S_{j - 1} - S_{i - 1} + k_i - 1 \ge 1$ satisfies $1 \le (b^{e_{j - 1, i}} \bmod p_i) \le p_i - 1$, so $p_i$ contributes a **non-vanishing** rational phase $\in [1/p_i, 1 - 1/p_i]$ to $\Phi_{j - 1}$ at arbitrarily large lag $j - i$ (e.g. at $b = 2$, $p_2 = 3$ contributes $\frac{2^{S_{j - 1} - 1} \bmod 3}{3} \in \{\frac{1}{3}, \frac{2}{3}\}$ for every $j \ge 3$; multiplication by $h$ in $h b^r \Phi_{j - 1}$ can kill finitely many primes $p_i \mid h$ modulo $1$ while leaving every prime $p_i \nmid b h$ nonzero).
2. **All-prefix Weyl tail-elimination inequality:** For every prefix $N \ge 1$, write each shift $0 \le t < N$ uniquely as $t = S_{j(t) - 1} + r(t)$ with $1 \le j(t) \le J(N)$ and $0 \le r(t) < k_{j(t)}$. For every nonzero integer frequency $h \in \mathbb{Z} \setminus \{0\}$, compare the true base-$b$ Weyl average $\mathcal{W}_N(h; U_b^{\mathrm{nat}}) := \frac{1}{N} \sum_{t = 0}^{N - 1} e(h b^t U_b^{\mathrm{nat}})$ with the **tail-free coupled mixed Fourier average**
   $$
   \widetilde{\mathcal{W}}_N(h; U_b^{\mathrm{nat}}) := \frac{1}{N} \sum_{t = 0}^{N - 1} e\!\left(h \, b^{r(t)} \left(\Phi_{j(t) - 1} + \frac{b^{k_{j(t)} - 1}}{p_{j(t)}}\right)\right). \tag{3.4}
   $$
   Then for **every** $N \ge 1$ and $h \in \mathbb{Z} \setminus \{0\}$,
   $$
   \Bigl|\mathcal{W}_N\bigl(h; U_b^{\mathrm{nat}}\bigr) - \widetilde{\mathcal{W}}_N\bigl(h; U_b^{\mathrm{nat}}\bigr)\Bigr|
   \;<\; \frac{J(N)}{N} \left(2 \log_b\!\left(\frac{5 \pi |h|}{4}\right) + \frac{2 b}{b - 1}\right)
   = O_{b, h}\!\left(\frac{1}{\log N}\right) \;\longrightarrow\; 0 \quad (N \to \infty). \tag{3.5}
   $$
   In particular, $U_b^{\mathrm{nat}}$ is base-$b$ normal **if and only if** $\widetilde{\mathcal{W}}_N(h; U_b^{\mathrm{nat}}) \to 0$ as $N \to \infty$ for every $h \in \mathbb{Z} \setminus \{0\}$. Similarly, on each class $k \ge 3$ ($0 \le r < k$), the slot-shifted mixed Fourier correlation
   $$
   \mathcal{M}_{b, k}^{\mathrm{nat}}(h; r) := \frac{1}{m_k} \sum_{j = M_{k - 1} + 1}^{M_k} e\!\left(h \, b^r \left(\Phi_{j - 1} + \frac{b^{k - 1}}{p_j}\right)\right)
   = \frac{1}{m_k} \sum_{j = M_{k - 1} + 1}^{M_k} e\bigl(h \, b^r \Phi_{j - 1}\bigr) \, e\!\left(\frac{h \, b^{k - 1 + r}}{p_j}\right) \tag{3.6}
   $$
   differs from the true orbit average $\frac{1}{m_k} \sum_{j = M_{k - 1} + 1}^{M_k} e(h b^{S_{j - 1} + r} U_b^{\mathrm{nat}})$ by strictly less than $2 \pi |h| b^{-(k - r)}$ (exponentially small $< 2 \pi |h| b^{-k}$ at slot start $r = 0$).

*Proof.*
(1) Scaling $\alpha_j^{\mathrm{nat}} = \alpha_{j - 1}^{\mathrm{nat}} + b^{-S_{j - 1}} \frac{b^{k_j - 1}}{p_j}$ by $b^{S_j} = b^{k_j} b^{S_{j - 1}}$ gives $b^{S_j} \alpha_j^{\mathrm{nat}} = b^{k_j}(b^{S_{j - 1}} \alpha_{j - 1}^{\mathrm{nat}} + \frac{b^{k_j - 1}}{p_j})$; since $b^{k_j} \in \mathbb{Z}$ implies $\{b^{k_j} x\} = \{b^{k_j} \{x\}\}$ for all $x \in \mathbb{R}$, (3.2) holds. Induction on $m = 1, \dots, m_k$ using $k_j \equiv k$ inside $\mathcal{P}_k(b)$ and dropping integer quotients modulo $1$ gives (3.3). For $p_i \nmid b$, Euclid's lemma gives $p_i \nmid b^{e_{j - 1, i}}$, so $b^{e_{j - 1, i}} \bmod p_i \in \{1, \dots, p_i - 1\}$.

(2) For $t = S_{j - 1} + r$ ($0 \le r < k_j$), (3.1) and $b^r \in \mathbb{Z}$ give $b^t U_b^{\mathrm{nat}} \equiv b^r(\Phi_{j - 1} + \frac{b^{k_j - 1}}{p_j}) + b^r \eta_j \pmod 1$ with $0 < b^r \eta_j < \frac{5}{4} b^{-(k_j - r)}$ (and $< b^{-(k_j - r)}$ when $k_j \ge 3$). Using $|e(u) - 1| = 2 |\sin(\pi u)| \le \min(2, 2 \pi |u|)$ and putting $s := k_j - r \in \{1, \dots, k_j\}$ and $s_0 := \bigl\lfloor \log_b(\frac{5 \pi |h|}{4}) \bigr\rfloor \ge 0$ (since $\frac{5 \pi |h|}{4} \ge \frac{5 \pi}{4} > 3 > 1$, so $b^{s_0} \le \frac{5 \pi |h|}{4} < b^{s_0 + 1}$), summing over all shifts inside slot $j$ yields
$$
\sum_{r = 0}^{k_j - 1} \bigl|e(h b^r \eta_j) - 1\bigr|
\;\le\; \sum_{s = 1}^{k_j} \min\!\left(2,\; \frac{5 \pi |h|}{2} b^{-s}\right)
\;\le\; 2 s_0 + \sum_{s = s_0 + 1}^{\infty} \frac{5 \pi |h|}{2} b^{-s}
\;<\; 2 \log_b\!\left(\frac{5 \pi |h|}{4}\right) + \frac{2 b}{b - 1},
$$
because $\frac{5 \pi |h|}{2} b^{-(s_0 + 1)} < 2$. Bounding a partial final slot $j = J(N)$ by its full-slot sum via nonnegativity, summing over $1 \le j \le J(N)$, dividing by $N$, and applying $J(N) / N = O_b(1 / \log N)$ proves (3.5) and the equivalence via Weyl's criterion (across **all** shifts, including partial classes). The class-$k$ bound follows from $|e(h b^r \eta_j) - 1| \le 2 \pi |h| b^r \eta_j < 2 \pi |h| b^{-(k - r)}$ for $k \ge 3$. $\square$

---

### 3.2 Testing the classwise mixed Fourier mode $(h, r) = (1, 0)$ across three offset controls vs. $U_b^{\mathrm{nat}}$

To compare the coupled slot-start test average $\mathcal{M}_{b, k}(1, 0; \boldsymbol{\Phi}) := \frac{1}{m_k} \sum_{j = M_{k - 1} + 1}^{M_k} e(\Phi_{j - 1}) e(b^{k - 1}/p_j)$ against artificial incoming-offset models, we record the PNT class-average lemma and test three explicit offset sequences alongside `BA-316`.

#### Proposition 3.2 (PNT partial-summation limit and non-vanishing of the zero-offset slot-start mode $\mathcal{I}_b(1)$ for all $b \ge 2$)
*Evidence label: `Paper proof` (certified outward rational brackets at finite classes verified in Check 5 of [`check_prime_prefix_pools.py`](check_prime_prefix_pools.py)).*

1. **Smooth class-average limit:** Fix $b \ge 2$ and any $C^1([1/b, 1], \mathbb{C})$ function $F$. As $k \to \infty$,
   $$
   \lim_{k \to \infty} \frac{1}{m_k} \sum_{p \in \mathcal{P}_k(b)} F\!\left(\frac{p}{b^k}\right)
   = \frac{b}{b - 1} \int_{1/b}^{1} F(t) \, dt. \tag{3.7}
   $$
2. **Non-vanishing zero-offset slot-start limit ($\Phi_{j - 1}^{(0)} \equiv 0$, approximating $C_b^{\mathrm{rec, nat}}$ slot starts up to $O(b^{-k_j})$ block-scale truncation error):** For every integer base $b \ge 2$,
   $$
   \lim_{k \to \infty} \mathcal{M}_{b, k}(1, 0; \mathbf{0})
   = \lim_{k \to \infty} \frac{1}{m_k} \sum_{p \in \mathcal{P}_k(b)} e\!\left(\frac{b^{k - 1}}{p}\right)
   = \mathcal{I}_b(1) := \frac{b}{b - 1} \int_{1/b}^{1} e\!\left(\frac{1}{b t}\right) dt
   = \frac{1}{b - 1} \int_{1/b}^{1} \frac{e(v)}{v^2} \, dv \;\ne\; 0, \tag{3.8}
   $$
   with explicit non-vanishing bounds: $\mathrm{Im}\,\mathcal{I}_2(1) < -\frac{1}{6} < 0$; $\mathrm{Re}\,\mathcal{I}_3(1) < -\frac{49}{216} < 0$; and $\mathrm{Im}\,\mathcal{I}_b(1) > \frac{7}{160(b - 1)} > 0$ for every $b \ge 4$.

*Proof.*
(1) Take $k \ge 2$ (so $b^k$ is composite and $\pi(b^k) = \pi(b^k - 1)$, avoiding a prime right endpoint $b$ at $k = 1$) and put $\pi_k(t) := \#\{p \in \mathcal{P}_k(b) : p \le t b^k\} = \pi(t b^k) - \pi(b^{k - 1} - 1)$ for $t \in [1/b, 1]$. By PNT ($\pi(x) = \frac{x}{\log x}(1 + o(1))$), uniformly on $t \in [1/b, 1]$ we have $\pi(t b^k) = \frac{t b^k}{k \log b}(1 + o_b(1))$ and $m_k = \frac{(1 - 1/b) b^k}{k \log b}(1 + o_b(1))$, so $\sup_{t \in [1/b, 1]} \bigl|\frac{\pi_k(t)}{m_k} - \frac{t - 1/b}{1 - 1/b}\bigr| \to 0$. Stieltjes integration by parts gives $\frac{1}{m_k} \sum_{p \in \mathcal{P}_k(b)} F(p / b^k) = F(1) - \int_{1/b}^{1} \frac{\pi_k(t)}{m_k} F'(t) \, dt + O(|F(1/b)|/m_k) \to F(1) - \int_{1/b}^{1} \frac{t - 1/b}{1 - 1/b} F'(t) \, dt = \frac{b}{b - 1} \int_{1/b}^{1} F(t) \, dt$.

(2) Apply (3.7) to $F(t) = e(\frac{1}{b t})$ and substitute $v = \frac{1}{b t} \in [1/b, 1]$ ($dt = -\frac{dv}{b v^2}$) to get (3.8).
- *At $b = 2$:* $\sin(2 \pi v) \le 0$ on $[1/2, 1]$, and on $[5/8, 7/8]$ we have $\sin(2 \pi v) \le -\frac{1}{\sqrt{2}} < -\frac{7}{10}$ (since $98 < 100$) and $v^2 < 1$, giving $\mathrm{Im}\,\mathcal{I}_2(1) < -\frac{1}{4} \cdot \frac{7}{10} = -\frac{7}{40} < -\frac{1}{6} < 0$.
- *At $b = 3$:* $\cos(2 \pi v) \le -\frac{1}{2}$ on $[1/3, 2/3]$, $\cos(2 \pi v) \le 0$ on $[2/3, 3/4]$, and $\frac{\cos(2 \pi v)}{v^2} \le \frac{16}{9} \cos(2 \pi v)$ on $[3/4, 1]$; using $\pi > 3$, $\int_{1/3}^{1} \frac{\cos(2 \pi v)}{v^2} dv \le -\frac{1}{2} \int_{1/3}^{2/3} \frac{dv}{v^2} + \frac{16}{9} \int_{3/4}^{1} \cos(2 \pi v) \, dv = -\frac{3}{4} + \frac{8}{9 \pi} < -\frac{3}{4} + \frac{8}{27} = -\frac{49}{108}$, so $\mathrm{Re}\,\mathcal{I}_3(1) < -\frac{49}{216} < 0$.
- *For $b \ge 4$:* Pairing $v \in [1/b, 1/2]$ with $1 - v \in [1/2, 1 - 1/b]$ gives $\int_{1/b}^{1 - 1/b} \frac{\sin(2 \pi v)}{v^2} dv = \int_{1/b}^{1/2} \sin(2 \pi v)\bigl(\frac{1}{v^2} - \frac{1}{(1 - v)^2}\bigr) dv \ge \int_{1/4}^{3/8} \sin(2 \pi v)\bigl(\frac{1}{v^2} - \frac{1}{(1 - v)^2}\bigr) dv > \frac{1}{8} \cdot \frac{7}{10} \cdot \bigl(\frac{64}{9} - \frac{64}{25}\bigr) = \frac{448}{1125} > \frac{63}{160}$ (as $\frac{1024}{225} > \frac{9}{2}$). On $[1 - 1/b, 1]$, $|\sin(2 \pi v)| = \sin(2 \pi(1 - v)) \le 2 \pi (1 - v)$ and $v \ge \frac{b - 1}{b}$ give $\bigl|\int_{1 - 1/b}^{1} \frac{\sin(2 \pi v)}{v^2} dv\bigr| \le \frac{2 \pi b^2}{(b - 1)^2} \cdot \frac{1}{2 b^2} = \frac{\pi}{(b - 1)^2} \le \frac{\pi}{9} < \frac{7}{20}$ (as $\pi < \frac{63}{20}$). Subtracting yields $\mathrm{Im}\,\mathcal{I}_b(1) > \frac{1}{b - 1}\bigl(\frac{63}{160} - \frac{7}{20}\bigr) = \frac{7}{160(b - 1)} > 0$. $\square$

#### Theorem 3.3 (Classwise Haar-marginal offset control, failure of full-sequence equidistribution at midpoint cuts, and coupled mixed Fourier expansion)
*Evidence label: `Paper proof` (finite diagnostic comparisons certified in Check 5 of [`check_prime_prefix_pools.py`](check_prime_prefix_pools.py); normality of $U_b^{\mathrm{nat}}$ remains `Open`).*

1. **`BA-316` full-shift cancellation control ($\tilde{\Phi}_{j - 1} := \{-b^{k_j - 1} / p_j\}$):** Satisfies $\tilde{\Phi}_{j - 1} + \frac{b^{k_j - 1}}{p_j} \in \{0, 1\} \subset \mathbb{Z}$ ($= 1$ whenever $p_j \nmid b$), forcing $\mathcal{M}_{b, k}(h, r; \tilde{\boldsymbol{\Phi}}) = 1$ for every $h \in \mathbb{Z} \setminus \{0\}$ and $0 \le r < k$ (and $\widetilde{\mathcal{W}}_N(h; \tilde{\boldsymbol{\Phi}}) = 1$), while violating the orbit recurrence (3.2) ($4 y_1 - y_2 = 2/3 \notin \mathbb{Z}$ at $b = 2$ for the tail-included artificial remainders) and having a non-uniform **classwise** limiting density $\frac{1}{(b - 1)(1 - \phi)^2} \mathbf{1}_{(0, 1 - 1/b)}(\phi)$ over complete classes $\mathcal{P}_k(b)$.
2. **Classwise Haar-marginal rational offset control ($\Phi_{j - 1}^{\mathrm{haar}} := \frac{p_j - b^{k_j - 1}}{(b - 1) b^{k_j - 1}} \in [0, 1) \cap \mathbb{Q}$):** Like $\tilde{\Phi}$, $\Phi^{\mathrm{haar}}$ violates the orbit recurrence (3.2) (at $b = 2$, $p_1 = 2, p_2 = 3$ give $\Phi_0^{\mathrm{haar}} = 0, \Phi_1^{\mathrm{haar}} = 1/2$, whereas (3.2) requires $\Phi_0 = 0, \Phi_1 = 0$), and its marginal behavior separates **complete classes** from **intra-class prefix cuts**:
   - *Classwise (and class-end) Weyl equidistribution:* Over one complete class $\mathcal{P}_k(b)$, applying (3.7) to $F(t) = e\bigl(h \frac{b t - 1}{b - 1}\bigr)$ gives, for every $b \ge 2$ and $h \in \mathbb{Z} \setminus \{0\}$,
     $$
     \lim_{k \to \infty} \frac{1}{m_k} \sum_{j = M_{k - 1} + 1}^{M_k} e\bigl(h \, \Phi_{j - 1}^{\mathrm{haar}}\bigr) = \int_0^1 e(h u) \, du = 0 \tag{3.9}
     $$
     (and summing complete classes likewise gives $\frac{1}{M_k} \sum_{j = 1}^{M_k} e(h \Phi_{j - 1}^{\mathrm{haar}}) \to 0$ along class-end prefixes $J = M_k$).
   - *Decisive failure of ordinary full-sequence Weyl equidistribution along intra-class cuts:* Truncate the full prime sequence inside class $k$ at $x_k(t) := a_k\bigl(1 + (b - 1) t\bigr)$ ($a_k := b^{k - 1}$, $0 < t < 1$, prefix length $J_k(t) := \pi(x_k(t))$). Completed earlier classes $1 \le r \le k - 1$ contain $M_{k - 1} = \frac{a_k}{\log a_k}(1 + o_b(1))$ primes with limiting fraction $t$ satisfying $\Phi_{j - 1}^{\mathrm{haar}} < t$ by summing the complete-class estimates, whereas the partial class $[a_k, x_k(t)] \cap \mathbb{P}$ adds $\frac{(b - 1) t \, a_k}{\log a_k}(1 + o_{b, t}(1))$ primes, **every one** of which (up to at most one endpoint prime) satisfies $\Phi_{j - 1}^{\mathrm{haar}} < t$. Thus the prefix proportion below $t$ converges to
     $$
     \lim_{k \to \infty} \frac{\#\bigl\{1 \le j \le J_k(t) : \Phi_{j - 1}^{\mathrm{haar}} < t\bigr\}}{J_k(t)}
     = \frac{t + (b - 1) t}{1 + (b - 1) t}
     = \frac{b \, t}{1 + (b - 1) t} \;>\; t \qquad (\forall t \in (0, 1)).
     $$
     In particular, in binary ($b = 2$) at the midpoint cut $t = 1/2$ ($x_k(1/2) = 3 \cdot 2^{k - 2}$), the limiting proportion of offsets in $[0, 1/2)$ is **$\frac{2}{3} \ne \frac{1}{2}$** (versus $\frac{1}{2}$ at class ends $J = M_k$, witnessed finitely at $k = 16$ by $3330 / 5051 \approx 0.6593$ vs. $3330 / 6542 \approx 0.5090$ in Check 5). Hence $(\Phi_{j - 1}^{\mathrm{haar}})_{j \ge 1}$ **fails** ordinary full-sequence Weyl equidistribution on $\mathbb{T}$.
   - *Classwise coherent failure of binary mixed Fourier cancellation ($b = 2$):* Even on complete binary classes $\mathcal{P}_k(2)$ ($k \ge 3$, $a_k = 2^{k - 1} < p_j < 2^k$), where classwise marginal Weyl equidistribution (3.9) **does** hold, setting $u_j := \Phi_{j - 1}^{\mathrm{haar}} = \frac{p_j - a_k}{a_k} \in [1/a_k, 1 - 1/a_k]$ gives
     $$
     \Phi_{j - 1}^{\mathrm{haar}} + \frac{2^{k - 1}}{p_j} = u_j + \frac{1}{1 + u_j} = 1 + \frac{u_j^2}{1 + u_j} \in \left(1,\, \frac{3}{2}\right),
     $$
     with strict margin $\frac{1}{2} - \frac{u_j^2}{1 + u_j} = \frac{(1 - u_j)(1 + 2 u_j)}{2(1 + u_j)} > \frac{1 - u_j}{2} \ge \frac{1}{2 a_k} = 2^{-k} > \eta_j$. Thus **every** slot $j$ in $\mathcal{P}_k(2)$ ($k \ge 3$) has leading slot-start binary digit $0$ (even after adding the natural future tail $\eta_j$), and by (3.7),
     $$
     \lim_{k \to \infty} \mathrm{Im}\,\mathcal{M}_{2, k}\bigl(1, 0; \boldsymbol{\Phi}^{\mathrm{haar}}\bigr)
     = \int_0^1 \sin\!\left(2 \pi \frac{u^2}{1 + u}\right) du
     \;\ge\; \int_{1/2}^{7/8} \sin\!\left(\frac{\pi}{6}\right) du
     = \frac{3}{16} > 0 \tag{3.10}
     $$
     (since $\sin\bigl(2 \pi \frac{u^2}{1 + u}\bigr) \ge 0$ on $[0, 1]$, and on $[1/2, 7/8]$ the doubled phase $\frac{2 u^2}{1 + u}$ increases from $\frac{1}{3}$ to $\frac{49}{60} < \frac{5}{6}$, where $\sin \ge \frac{1}{2}$).
3. **Exact coupled mixed Fourier expansion and exact logical scope for $U_b^{\mathrm{nat}}$:** Substituting (3.1) and (3.3) into (3.6) expands the deterministic class correlation as
   $$
   \mathcal{M}_{b, k}^{\mathrm{nat}}(h; r)
   = \frac{1}{m_k} \sum_{m = 1}^{m_k} e\!\left(h \, b^{(m - 1) k + r} \Phi_{M_{k - 1}} + \sum_{t = 1}^{m - 1} \frac{h \, b^{(m - t) k + k - 1 + r} \bmod p_{M_{k - 1} + t}}{p_{M_{k - 1} + t}}\right) e\!\left(\frac{h \, b^{k - 1 + r}}{p_{M_{k - 1} + m}}\right). \tag{3.11}
   $$
   Three scope distinctions govern (3.4) and (3.11):
   - *Coupled product cancellation vs. vanishing covariance:* Vanishing of a unit-phase product expectation $\mathbb{E}[X Y] = 0$ does **not** require vanishing covariance or zero marginal mean $\mathbb{E}[Y] = 0$: for any unit phase $X$ with $I := \mathbb{E}[X] \ne 0$ and $|I| < 1$ (such as the limiting $e(1/(b t))$ phase with mean $\mathcal{I}_b(1)$), choosing a conditional antipodal mixture $Y$ on $\{|z| = 1\}$ with $\mathbb{E}[Y \mid X] = \frac{1 - I \overline{X}}{2}$ achieves $\mathbb{E}[X Y] = 0$ while $\mathbb{E}[Y] = \frac{1 - |I|^2}{2} \ne 0$. Thus cancellation must be tested directly on the **coupled product sums** (3.4) and (3.11), not reduced to covariance vanishing alone.
   - *All-shift necessity vs. sparse slot starts:* Because slot starts have index density $J(N) / N = O_b(1 / \log N) \to 0$, slot-start cancellation $\mathcal{M}_{b, k}^{\mathrm{nat}}(h; 0) \to 0$ is a clean coupled test average rather than a necessary consequence of full base-$b$ normality; by Theorem 3.1(2), full base-$b$ normality of $U_b^{\mathrm{nat}}$ is equivalent to vanishing of the **all-shift** coupled sum $\widetilde{\mathcal{W}}_N(h; U_b^{\mathrm{nat}}) \to 0$ ($\forall h \in \mathbb{Z} \setminus \{0\}$, including partial final classes).
   - *Persistent coprime residues:* Every earlier off-base prime $p_i \nmid b$ persists in the exact fractional sum $\Phi_{j - 1}$ with residue $\in [1/p_i, 1 - 1/p_i]$, ruling out exact algebraic carry deletion by coprimality (in contrast to $C_b^{\mathrm{rec}}$), without by itself ruling out oscillation, cancellation, or approximation in exponential averages. Normality, simple normality, and irrationality of $U_b^{\mathrm{nat}}$ in every integer base $g \ge 2$ remain **`Open`**.

*Proof.* Clause (1) is direct arithmetic (`BA-316`); clause (2) combines (3.7), PNT prefix counting at $x_k(t) = a_k(1 + (b - 1)t)$, and the algebraic identities $u + \frac{1}{1 + u} = 1 + \frac{u^2}{1 + u}$ and $\frac{1}{2} - \frac{u^2}{1 + u} = \frac{(1 - u)(1 + 2 u)}{2(1 + u)}$ on $(0, 1)$, noting $\frac{d}{du}(\frac{u^2}{1 + u}) = \frac{u(u + 2)}{(1 + u)^2} > 0$; clause (3) combines Theorem 3.1(1)–(2) with direct evaluation of $\mathbb{E}[X \cdot \frac{1 - I \overline{X}}{2}] = \frac{I - I}{2} = 0$ (attainable since $|\frac{1 - I \overline{X}}{2}| \le \frac{1 + |I|}{2} < 1$ is a convex combination of two antipodal unit phases). $\square$

**Four-regime slot-start Fourier comparison table (finite diagnostic values certified in Check 5 of [`check_prime_prefix_pools.py`](check_prime_prefix_pools.py) — strictly non-asymptotic for $U_b^{\mathrm{nat}}$):**

| Offset sequence in $\mathcal{M}_{b, k}(1, 0; \boldsymbol{\Phi})$ | Orbit consistent with (3.2)? | Classwise marginal $\frac{1}{m_k}\sum e(h \Phi_{j-1}) \to 0$? | Full-sequence marginal Weyl equidistributed? | Proved classwise limit of $\mathcal{M}_{b, k}(1, 0; \boldsymbol{\Phi})$ as $k \to \infty$ | Certified finite diagnostic enclosure (Check 5) |
| --- | --- | --- | --- | --- | --- |
| **Zero offset** $\Phi_{j-1}^{(0)} \equiv 0$ (`GF-590` $C_b^{\mathrm{rec, nat}}$ up to $O(b^{-k})$) | Truncated model only | No ($\equiv 1$) | No ($\equiv 1$) | $\mathcal{I}_b(1) \ne 0$ ($\forall b \ge 2$, Prop. 3.2(2)) | $b=2, k=12$: $\mathrm{Im} \in [-0.603322, -0.603321]$; $b=3, k=7$: $\mathrm{Re} \in [-0.515356, -0.515355]$; $b=10, k=4$: $\mathrm{Im} \in [0.603689, 0.603690]$ |
| **`BA-316` cancellation** $\tilde{\Phi}_{j-1} = \{-b^{k_j-1}/p_j\}$ | **No** ($4 y_1 - y_2 = 2/3$ at $b = 2$) | No ($\to \overline{\mathcal{I}_b(h)} \ne 0$ at $h = 1$) | **No** (non-uniform classwise density) | $1 \ne 0$ (for **all** $h \ne 0$ and $0 \le r < k$) | Exact $1$ across all tested $(b, k, h, r)$ |
| **Classwise Haar control** $\Phi_{j-1}^{\mathrm{haar}} = \frac{p_j - b^{k_j-1}}{(b-1)b^{k_j-1}}$ | **No** ($0, 1/2$ vs. $0, 0$ at $b = 2$) | **Yes** ($\forall h \ne 0$, eq. (3.9), & at class ends) | **No** (cut $x_k(t)$ gives $\frac{b t}{1 + (b-1)t} > t$; $2/3$ at $b=2, t=1/2$) | At $b = 2$: $\mathrm{Im} \ge \frac{3}{16} > 0$ ($100\%$ slot-start bit $0$, eq. (3.10)) | $b=2, k=12$: $|\text{class\_marg}| \in [0.016048, 0.016049]$, $\mathrm{Im}(\text{mixed}) \in [0.537409, 0.537410]$; $k=16$ mid-cut $<1/2$: $3330/5051$ vs. end $3330/6542$ |
| **Actual natural order** $\Phi_{j-1}$ of $U_b^{\mathrm{nat}}$ (eq. (3.2)) | **Yes** (exact $U_b^{\mathrm{nat}}$ orbit) | **`Open`** | **`Open`** | **`Open`** (decisive normality test is all-shift $\widetilde{\mathcal{W}}_N \to 0$) | $b=2, k=10$ ($m=75, S=1497$): $|\mathcal{M}^{\mathrm{nat}}| \in [0.079813, 0.079814]$; $b=3, k=6$ ($m=76, S=685$): $[0.077279, 0.077280]$; $b=10, k=3$ ($m=143, S=475$): $[0.039163, 0.039164]$ *(finite measurements only)* |

---

## 4. Wave 3 Lean 4 candidate specification and Hail verification receipt (C81-6)

### 4.1 Exact Wave 3 Lean 4 candidate signatures reusing `Phase80PrimeOrder`

The **nine** finite candidate declarations below (**two** definitions and **seven** theorem signatures grouped into **six** numbered targets `1`, `2a`, `2b`, `3`, `4`, `5`, `6`) are uncompiled, unproved candidate specifications (`sorry` placeholders, **not** `Kernel-verified`) for a future Lean 4 module `NormalityChecker/Phase81PrimeOrder.lean` (`leanprover/lean4:v4.36.0`), importing `NormalityChecker.Phase80PrimeOrder` (`blockLen`, `cumLen`, `shiftedContinuingSum`, `pow_mul_factorial_le_pow_mul_descFactorial`, `multinomial_entropy_loss_le_pow`) with zero reals/floats. Target 1 encodes `Finset` membership, $1 \le |\mathcal{U}_{k, s}(b)| \le b^s$, and fiber cardinality $\le b^{k - s}$ for arbitrary $u : \mathbb{N}$ (increasing traversal, the converse interval equivalence, and binary parity singleton collapse remain paper corollaries); Target 4 clears the **second** combinatorial inequality in (1.8) without encoding the orbit measure or first circle-branching bound; Target 6 states the exact $\mathbb{Q}$ append identity for `shiftedContinuingSum` (without primality or `Nodup` hypotheses; the fractional-part recurrence (3.2) is a paper corollary). Finite instances and explicit boundary witnesses ($s \in \{0, k\}$, $k = 1$, out-of-range $u$, $U = \emptyset$, $r(u) = m(u) = 0$, $C = 0$, $K = R = \ell = 1$ with exact $4 \le 4$, $\ell = K$, $S = \emptyset$, $p = []$, repeated entries, and composite $q$) are tested in Checks 1–4 and Check 6 of [`check_prime_prefix_pools.py`](check_prime_prefix_pools.py).

```lean
module

public import NormalityChecker.Phase80PrimeOrder

@[expose] public section

set_option autoImplicit false

open Finset

namespace NormalityChecker.Phase81PrimeOrder

open Phase78PrimeBlocks Phase80PrimeOrder

/-- Prefix-pool index `⌊n / b^(k - s)⌋` for `k`-digit base-`b` integers sharing `s` leading digits. -/
def prefixPoolIndex (b k s n : ℕ) : ℕ := n / b ^ (k - s)

/-- Ordered finite set of prefix-pool indices (`{0}` when `s = 0`, `[b^(s-1), b^s)` when `1 ≤ s`). -/
def prefixPoolSet (b s : ℕ) : Finset ℕ :=
  if s = 0 then {0} else Finset.Ico (b ^ (s - 1)) (b ^ s)

/-- 1. (C81-1) Exact pool membership, pool-count bound `1 ≤ |U| ≤ b^s`, and geometric fiber capacity
    `≤ b^(k - s)` across all `0 ≤ s ≤ k` (Lemma 1.1(1)). -/
theorem prefixPool_geometry_and_fiber_cap (b k s u : ℕ) (hb : 2 ≤ b) (hk : 1 ≤ k) (hs : s ≤ k) :
    (∀ n ∈ Finset.Ico (b ^ (k - 1)) (b ^ k), prefixPoolIndex b k s n ∈ prefixPoolSet b s) ∧
      1 ≤ (prefixPoolSet b s).card ∧
      (prefixPoolSet b s).card ≤ b ^ s ∧
      ((Finset.Ico (b ^ (k - 1)) (b ^ k)).filter (fun n => prefixPoolIndex b k s n = u)).card ≤
        b ^ (k - s) := by
  sorry

/-- 2a. (C81-1) Order-free mid-pool / partial-class falling-factorial lower bound (Lemma 1.1(3)),
    handling empty `U`, empty/singleton pools, and arbitrary mid-pool draw counts `r u ≤ m u`
    via `Phase80PrimeOrder.multinomial_entropy_loss_le_pow`. -/
theorem partial_pool_descFactorial_lower {α : Type*} [DecidableEq α]
    (U : Finset α) (m r : α → ℕ) (hr : ∀ u ∈ U, r u ≤ m u) :
    Nat.factorial (∑ u ∈ U, r u) ≤
      U.card ^ (∑ u ∈ U, r u) * ∏ u ∈ U, Nat.descFactorial (m u) (r u) := by
  sorry

/-- 2b. (C81-1) Sharpened mid-pool falling-factorial lower bound retaining `(m u / r u)^(r u)`
    by combining `Phase80PrimeOrder.pow_mul_factorial_le_pow_mul_descFactorial` and
    `Phase80PrimeOrder.multinomial_entropy_loss_le_pow`. -/
theorem partial_pool_descFactorial_mul_pow_lower {α : Type*} [DecidableEq α]
    (U : Finset α) (m r : α → ℕ) (hr : ∀ u ∈ U, r u ≤ m u) :
    (∏ u ∈ U, m u ^ r u) * Nat.factorial (∑ u ∈ U, r u) ≤
      U.card ^ (∑ u ∈ U, r u) * (∏ u ∈ U, r u ^ r u) *
        ∏ u ∈ U, Nat.descFactorial (m u) (r u) := by
  sorry

/-- 3. (C81-2) Matching geometric-capacity upper bound on partial-class history counts
    (Lemma 1.1(3) eq. (1.4)), driving the all-cut pigeonhole lower bound and `dim̄_B(supp μ_α) ≤ 1 - α`. -/
theorem partial_pool_descFactorial_upper_of_cap {α : Type*} [DecidableEq α]
    (U : Finset α) (m r : α → ℕ) (C : ℕ)
    (hr : ∀ u ∈ U, r u ≤ m u) (hcap : ∀ u ∈ U, m u ≤ C) :
    ∏ u ∈ U, Nat.descFactorial (m u) (r u) ≤ C ^ (∑ u ∈ U, r u) := by
  sorry

/-- 4. (C81-1) All-cut cleared-denominator multi-class pool cylinder-loss inequality (Theorem 1.2(1)
    eq. (1.8)) across `K - 1` completed classes and an unfinished active class `K` (`1 ≤ R`, `1 ≤ ℓ ≤ K`),
    with exact `(K - ℓ)` exponent cancellation in `ℕ`. -/
theorem all_cut_pool_cylinder_loss_cleared (b K R ℓ : ℕ)
    (hb : 2 ≤ b) (hK : 1 ≤ K) (hR : 1 ≤ R) (hℓ1 : 1 ≤ ℓ) (hℓK : ℓ ≤ K)
    (s : ℕ → ℕ) (hs : ∀ k ∈ Finset.Icc 1 K, s k ≤ k)
    (m : ℕ → ℕ → ℕ) (rK : ℕ → ℕ)
    (hrK : ∀ u ∈ prefixPoolSet b (s K), rK u ≤ m K u)
    (hR_eq : ∑ u ∈ prefixPoolSet b (s K), rK u = R) :
    let M : ℕ → ℕ := fun k => ∑ u ∈ prefixPoolSet b (s k), m k u
    let n : ℕ := (∑ k ∈ Finset.Ico 1 K, k * M k) + (R - 1) * K + ℓ
    let S_pre : ℕ := (∑ k ∈ Finset.Ico 1 K, s k * M k) + s K * R
    let Num : ℕ := (∏ k ∈ Finset.Ico 1 K, b ^ M k) * (b ^ (R - 1) * b ^ (K - ℓ + 1))
    let Den : ℕ :=
      (∏ k ∈ Finset.Ico 1 K, ∏ u ∈ prefixPoolSet b (s k), Nat.factorial (m k u)) *
        (∏ u ∈ prefixPoolSet b (s K), Nat.descFactorial (m K u) (rK u))
    Num * b ^ n * (∏ k ∈ Finset.Ico 1 K, Nat.factorial (M k)) * Nat.factorial R ≤
      Den * b ^ S_pre *
        (∏ k ∈ Finset.Ico 1 K, (b ^ (k + 1)) ^ M k) * ((b ^ (K + 1)) ^ R) := by
  sorry

/-- 5. (C81-4) Exact `ℕ` method-of-types Shannon entropy bound `q! * ∏ c_w^(c_w) ≤ q^q * ∏ c_w!`
    (Theorem 2.2(1) eq. (2.9), including `q = 0` and `c_w = 0` via `0^0 = 1`). -/
theorem multinomial_mul_self_pow_le_sum_pow {W : Type*} [DecidableEq W]
    (S : Finset W) (c : W → ℕ) :
    Nat.factorial (∑ w ∈ S, c w) * (∏ w ∈ S, (c w) ^ (c w)) ≤
      (∑ w ∈ S, c w) ^ (∑ w ∈ S, c w) * (∏ w ∈ S, Nat.factorial (c w)) := by
  sorry

/-- 6. (C81-5) Exact append recurrence for `Phase80PrimeOrder.shiftedContinuingSum` and the
    coupled deterministic incoming-offset recurrence `Φ_j = {b^(k_j) (Φ_{j-1} + b^(k_j - 1) / p_j)}`
    (Theorem 3.1(1) eq. (3.2)). -/
theorem shiftedContinuingSum_append_singleton (b q : ℕ) (p : List ℕ) :
    shiftedContinuingSum b (p ++ [q]) =
      (b : ℚ) ^ (blockLen b q) *
        (shiftedContinuingSum b p + (b : ℚ) ^ (blockLen b q - 1) / q) := by
  sorry

end NormalityChecker.Phase81PrimeOrder
```

---

### 4.2 Exact checker suite and remote Hail replay receipt

From the repository root (or inside an isolated `/tmp/` workspace containing [`inputs.json`](inputs.json), [`check_prime_prefix_pools.py`](check_prime_prefix_pools.py), and [`expected_output.txt`](expected_output.txt)):

```sh
python3 -I -B notes/phase81/Primes/check_prime_prefix_pools.py
python3 -I -B -O notes/phase81/Primes/check_prime_prefix_pools.py
```

Both plain and `-O` runs exit with status `0` and produce `2689`-byte LF output matching [`expected_output.txt`](expected_output.txt) byte for byte (`SHA-256: 56416c745d028353e0e707489d3c523ce042601c4353406c98e2f6037f874bf6`), replayed on `Hail` (`Linux 7.0.0-43-generic x86_64`, `Python 3.14.4`) over `ssh -o BatchMode=yes hail` inside a private `/tmp/p81C-...` workspace cleaned on `EXIT` without touching `~/wave3b-timing`:
- **Check 1:** $344$ $(b, k, \alpha)$ prefix-pool partitions across $b \in \{2, 3, 5, 7, 10\}$ ($43$ classes) and $8$ rational $\alpha \in [0, 1]$ ($300{,}485$ empty prime pools and $50{,}364$ singleton prime pools across the $344$ partitions), $5{,}773$ deduplicated exact integer fiber caps (`Lean Target 1`, including out-of-range $u \in \{0, b^s, b^s + 1\}$), two-sided cleared class entropy bounds, boundary identities ($\alpha = 0$ full class, binary $s = 1 \implies Q = 1$, $\alpha = 1$ exact natural prime order), and witnesses $(2, 4, 1/2)$ and $(2, 6, 5/6)$.
- **Check 2:** Exhaustive enumeration of $\Omega_{\alpha, \le K}$ across $\alpha \in \{0, 1/3, 1/2, 2/3, 1\}$ for binary ($S_{11} = 43$, $1 \le n \le 30$, $|\Omega| \in \{960, 960, 48, 8, 1\}$) and ternary ($S_9 = 22$, $1 \le n \le 16$, $|\Omega| \in \{720, 72, 24, 2, 1\}$), verifying $230$ aligned-cell enclosure upper bounds (without arbitrary-offset circle arc search), open-tail width $< b^{-n}$ and $\le 2$-cell union covers $|\mathcal{W}_n| \le 2 |\mathcal{H}_J^\alpha|$ sufficient for pigeonholing $\ge (2 |\mathcal{H}_J^\alpha|)^{-1}$, `Lean Targets 2a, 2b, 3, 4`, Control 1A ($255! > 16^{255}$ single-class capacity violation), Control 1B ($b = 2, 1 \le k \le 16$: geometric width $\le k$ capping every pool), and synthetic Control 1C (front-loaded singleton active-class tree factor $= 1$).
- **Check 3:** $1{,}000$ weak compositions ($|\Sigma| \in \{1, 2, 3, 4\}, 0 \le q \le 9$) verifying `Lean Target 5` ($q! \prod c_w^{c_w} \le q^q \prod c_w!$), exact aligned and sliding low-block-entropy string enumerations (`26/26` of $4096$, `184/30` of $1024$, `765/765` of $6561$) vs. both bounds of Theorem 2.2(1), $2{,}260$ two-cell radix covers across $6$ radix pairs (all indices for $g^m \le 256$ and $7$ boundary/interior probes for $g^m > 256$), and exact integer inequalities for high-dimension simply nonnormal witnesses ($15^4 > 2^{15}$ for aligned `0000`-block avoidance omitting sliding $0^7$, and $9^{20} > 10^{19}$).
- **Check 4:** $280$ append steps ($4 \times 70$ natural prime slots) across $b \in \{2, 3, 6, 10\}$ verifying `Lean Target 6` and (3.2), $469$ intra-class triangular evaluations verifying (3.3), and $9{,}250$ non-vanishing off-base lag residues.
- **Check 5:** Certified Machin rational $\pi$ enclosure (Gaussian-integer identity $(5 + i)^4 (239 - i) = 114244(1 + i)$) and octant-reduced alternating Taylor enclosures (self-tested at $x \in \{0, 1/6, 1/4, 1/3, 1/2, 5/6, 11/12\}$) bounding finite-class zero-offset averages $\mathcal{M}_{b, k}(1, 0; \mathbf{0})$ (illustrating Proposition 3.2(2) at finite $k$), `BA-316` all-shift $\mathcal{M} = 1$, the **classwise** Haar binary control (verifying $(0, 1/2) \ne (0, 0)$ recurrence failure, $100\%$ slot-start bit $0$ with $2^{-k}$ future-tail margin, $|\text{class\_marg}| \in [0.016048, 0.016049]$, $\mathrm{Im}(\text{mixed}) \in [0.537409, 0.537410]$ at $k = 12$, and full-sequence midpoint skew $3330/5051$ vs. class-end $3330/6542$ at $k = 16$), finite natural-order diagnostic enclosures $|\mathcal{M}_{b, k}^{\mathrm{nat}}(1; 0)|$ (with $45$-slot exact recurrence cross-check), and $3$ full Weyl tail-perturbation comparisons certified strictly below the smaller sufficient per-slot constant $\frac{2 b}{b - 1}$ for (3.5).
- **Check 6:** Embedded `ast` audit confirming `0` `ast.Assert` nodes, `0` `float` literals, `0` `float(...)` calls, and `0` `ast.Div` `/` operators across `1406` lines, plus explicit boundary witnesses across all $7$ candidate theorem signatures in the $6$ target groups (including empty `Finset` tests for `2a, 2b, 3, 5` and the exact `4 <= 4` substitution at $K = R = \ell = 1$ for `4`).

---

## 5. Strongest adversarial objection and next decisive test

- **Strongest objection (and scope limitation):** For fixed $0 < \alpha < 1$, Theorems 1.2–1.3 and 2.1–2.2 establish the **exact** cylinder exponent $1 - \alpha$, **exact** lower and upper measure and support dimensions $\underline{\dim}_H(\mu_\alpha) = \overline{\dim}_B(\mathrm{supp}\,\mu_\alpha) = 1 - \alpha$, and $\mathbb{P}_\alpha$-almost-sure multi-radix lower finite-state dimension $\dim_{\mathrm{FS}}(U_b(\boldsymbol{\sigma}); g) \ge 1 - \alpha$ across all $g \ge 2$, while Proposition 2.3(1) shows on $C_b^{\mathrm{rec}}$ that $\overline{\dim}_B(\mathrm{supp}) = 1 - \alpha$ is compatible with $\dim_{\mathrm{FS}} = 1$ and full normality. Whether $\dim_{\mathrm{FS}}(U_b(\boldsymbol{\sigma}); g) > 1 - \alpha$ (or $= 1$) for $0 < \alpha < 1$, and whether $U_b^{\mathrm{nat}}$ ($\alpha = 1$) is normal, simply normal, or even irrational, remain **`Open`**.
- **Next decisive tests ($\alpha \in (0, 1)$ bounded-frequency cross-pool mixing and $\alpha = 1$ all-shift coupled Weyl sums):**
  1. *For fixed $\alpha \in (0, 1)$ (starting at $\alpha = 1/2, b = 2$):* Because each finite post-pool law of $\Phi_{\mathrm{end}(u)} \bmod 1$ under $\mathbb{P}_\alpha$ has finite rational support, every multiple of a common denominator has Fourier coefficient $1$, making literal $\ell^1(\mathbb{Z} \setminus \{0\})$ Fourier convergence impossible. Instead, without presuming a short-interval prime asymptotic in every individual pool, use the positive proportion of pools in $\mathcal{U}_k^\alpha(b)$ of size $\gg_{b, \alpha} b^{(1 - \alpha) k} / k$ — guaranteed by combining full-class PNT (mean pool size $\ge c y_k / k$) with the Brun–Titchmarsh per-pool upper bound $\le C y_k / k$ established in Theorem 1.3(3) (giving fraction $\ge c / (2 C - c)$ of pools with size $\ge c y_k / (2 k)$; geometric capacity alone would allow clumping into $O(Q / k + 1)$ pools) — to test whether conditional post-pool Fourier coefficients $\mathbb{E}_{\mathbb{P}_\alpha}[e(h \Phi_{\mathrm{end}(u)}) \mid \Phi_{\mathrm{start}(u)}]$ decay uniformly across a **bounded or slowly growing frequency range** $0 < |h| \le H_k$ (for instance, controlling Fejér-smoothed discrepancies of bandwidth $2 H_k$, whose Fourier multipliers $1 - |h|/(2 H_k) \ge 1/2$ stay uniformly positive through $|h| \le H_k$, rather than asserting an unqualified norm equivalence) fast enough to lift $\dim_{\mathrm{FS}}(U_b; b)$ strictly above $1 - \alpha$.
  2. *For deterministic natural order $\alpha = 1$:* Attack cancellation of the **all-shift** tail-free coupled Weyl average $\widetilde{\mathcal{W}}_N(h; U_b^{\mathrm{nat}})$ in (3.4) across both complete and partial digit-length classes.

---

## 6. Wave 3 repair log (against [`reviews/phase81/C-review.md`](../../../reviews/phase81/C-review.md))

- **C81-1 (`ACCEPT WITH MINOR REVISIONS` $\to$ resolved):**
  - *Prior denominator scope (line 50):* Explicitly restricted `Phase80PrimeOrder.shiftedContinuingSum_den_eq_prod_coprime` to the **shifted** partial sum $b^{S_J} \alpha_J$ on `Nodup` prime lists (contrasting $b = 2, (p_1, p_2) = (3, 2)$ where $\alpha_2 = 11/12$ vs. $2^4 \alpha_2 = 44/3$), noted nonempty/`Nodup` hypotheses on `finite_continuing_tail_bounds`, and noted $\mathcal{P}_1(2) = \emptyset$ and $[2, 4) \cap \mathbb{P} = \{2, 3\}$ at $k = 2, s = 1$ in Lemma 1.1(1).
  - *Sublinear $\eta_K$ index & split (lines 158, 178, 200):* Changed $\eta_K$ to $\max_{\max(1, \lfloor K/2 \rfloor) \le k \le K} (s_k / k)$ (preventing $s_0 / 0$ at $K = 1$, e.g. $b = 10, n = 3$); bounded early classes $1 \le k < K_0$ directly in (1.8) via $-(k - s_k) + (k + 1) \le -(1 - \alpha) k + (2 k + 1)$ (while noting the per-class cap by $1$ holds before discarding per-slot minima); and handled $K < 2 K_0$ separately before taking $K \ge 2 K_0$ ($k_1 = \lfloor K/2 \rfloor \ge K_0$) in Theorem 1.2(3).
- **C81-2 (`REVISE` $\to$ resolved):**
  - *Brun–Titchmarsh endpoint & citations (Theorem 1.3(3)):* Replaced $u y_k - 1$ (which equals $-1$ at $s_k = 0, u = 0$) with $x_{k, u} := \max(1, u y_k - 1) > 0$ and $y_k = b^{k - s_k} > 1$, so $(x_{k, u}, x_{k, u} + y_k]$ contains $\mathcal{P}_{k, u}^\alpha(b)$ including at $u = 0$; corrected primary citations to Montgomery & Vaughan (1973, Theorem 2, eq. (1.12), p. 121; 2007, Theorem 3.9, p. 90, and §3.5 Notes, p. 102, paragraph "Section 3.3"); made $b^{k - s_k} < b \cdot b^{(1 - \alpha) k}$ and absorption of $(1 - \alpha)(K - \ell)$, $\log_b 2$, and initial classes explicit; and stated non-uniformity as $\alpha \uparrow 1$.
  - *Controls 1A–1C (Proposition 1.4):* Removed the universal strict factorial-increase claim (noting integer-balanced $[1, 1]$ at $(2, 4, 1/2)$ and $9$ zeros $+ 7$ ones at $(2, 6, 5/6)$ already achieve the minimum, while strict increase requires $a \ge c + 2$); clarified in 1A that clumping in *every* class recovers $\alpha = 0$ whereas single-class $255! > 16^{255}$ violates the finite per-class cap; clarified in 1B that uniform geometric interval width $b^{\lfloor \log_b k \rfloor} \le k$ (not bounded mean size) caps every pool; and restricted 1C to finite cuts and abstract profiles with front-loaded singletons (active-class tree factor $1$, conditional aligned-cell mass $\ge 1/2$), noting $K b^{\alpha K + 1} = o(b^K)$ holds only at fixed $\alpha < 1$ whereas uniform (1.9) uses $f_K(R) \le f_K(m_K)$.
- **C81-3 (`ACCEPT WITH MINOR REVISIONS` $\to$ resolved):**
  - Defined both lower ($\mu(E) > 0$) and upper ($\mu(E) = 1$) Hausdorff and packing dimensions in (2.3) and proved all four equal $1 - \alpha$ in (2.5); fixed typo $K_2 \to K_\alpha$ for $b = 2$; took strict $0 < \varepsilon < 1 - \alpha$ with $\le$ (and trivial bound for $\varepsilon \ge 1 - \alpha$) and wrote the exact layer-cake Riesz $s$-energy $1 + \int_0^1 s r^{-s - 1} \mu_\alpha(B(x, r)) \, dr \ll_{b, \alpha, s} 1$; covered $K_\alpha \subset [0, 1)$ in $\overline{\dim}_B(K_\alpha)$ by the $\le 2 |\mathcal{H}_{J(n)}^\alpha|$ closed aligned cells $\overline{I_w^{(b)}}$ (avoiding binary $p_1 = 2$ intervals above $1$); and proved $\underline{\dim}_H(\mu_\alpha) \ge 1 - \alpha$ via closed interval hulls $J_i = [\inf U_i, \sup U_i]$ and open balls $B(x_i, d_i + \eta)$ as $\eta \downarrow 0$.
- **C81-4 (`REVISE` $\to$ resolved):**
  - *Primary citations & sliding equalities (line 53, Theorem 2.2(3)):* Corrected BHV 2005 citations to *Theoret. Comput. Sci.* **349**, 392–406, §5, Theorems 5.4 & 5.10 (binary aligned rates) and Case–Lutz (`arXiv:2109.14574v1`, §4, Theorem 4.9, arbitrary finite alphabets $\Sigma_g$ by attribution to BHV, dropping Theorem 4.11 and unverified internal pages); proved inline via subadditivity and concavity that outer $\lim_{L \to \infty}$ equals $\inf_{L \ge 1}$ in (2.8); and deleted the unproved universal sliding-entropy equalities (noting `0101...` at $L = 2$ and Kozachinskiy–Shen 2019 Theorem 1).
  - *Separators & nonnormal witnesses (Proposition 2.3):* Added the unfinished-block preimage bound $\le b \cdot b^{K - \ell} = b^{K - \ell + 1}$ and reordering invariance of `GF-590` Theorem 2.4; removed the heuristic additive pattern-sweep claim (empty pools contribute zero digits); and supplied complete proofs for the uniform allowed $L$-block witness ($A = g^L - 1$, including SLLN digit-$0$ frequency $(g^{L - 1} - 1)/(g^L - 1) < 1/g$ failing simple normality in every radix $g \ge 2$) and the biased binary $\mathrm{Bernoulli}(p)$ witness ($E = \bigcup_{M \ge 1} E_{M, \eta}$ two-sided cylinder decomposition as $\eta \downarrow 0$).
- **C81-5 (`REVISE` $\to$ resolved):**
  - *Classwise vs. full-sequence Haar control (Theorem 3.3(2)):* Explicitly proved that $\Phi_{j - 1}^{\mathrm{haar}}$ is Weyl-equidistributed **classwise** (and at class ends $J = M_k$) while **failing** full-sequence Weyl equidistribution along intra-class prefix cuts $x_k(t) = b^{k - 1}(1 + (b - 1)t)$ with limiting fraction $\frac{b t}{1 + (b - 1)t} > t$ below $t$ ($2/3 \ne 1/2$ at binary midpoint $t = 1/2$, checked finitely at $k = 16$), noted $(0, 1/2) \ne (0, 0)$ orbit-recurrence failure and classwise scope of `BA-316`'s density, and proved the $2^{-k} > \eta_j$ future-tail margin preserving the single leading slot-start bit $0$ and $\lim_{k \to \infty} \mathrm{Im}\,\mathcal{M}_{2, k}(1, 0; \boldsymbol{\Phi}^{\mathrm{haar}}) \ge 3/16 > 0$.
  - *Coupled test scope & minor fixes (Theorem 3.1, Prop. 3.2, Theorem 3.3(3), §5):* Noted $p_i \mid h$ residue annihilation and partial-slot nonnegativity in Theorem 3.1, took $k \ge 2$ at $t = 1$ and noted $O(b^{-k_j})$ truncation error for $C_b^{\mathrm{rec, nat}}$ in Proposition 3.2, gave the antipodal-mixture counterexample showing $\mathbb{E}[X Y] = 0$ does not require vanishing covariance, distinguished sparse slot-start averages ($J(N)/N \to 0$) from necessary all-shift coupled cancellation $\widetilde{\mathcal{W}}_N \to 0$, restricted persistent coprime residues to ruling out exact algebraic carry deletion, and replaced the impossible $\ell^1(\mathbb{Z} \setminus \{0\})$ Fourier formulation in §5 with bounded/slowly growing frequency ranges $0 < |h| \le H_k$ across pools of size $\gg_{b, \alpha} b^{(1 - \alpha) k}/k$.
- **C81-6 (`REVISE` $\to$ resolved):**
  - Corrected §4.1 declaration count to **nine** uncompiled candidate declarations (**two** definitions and **seven** theorem signatures in **six** target groups, explicitly outside `Kernel-verified`) with exact per-target scope descriptions; updated [`check_prime_prefix_pools.py`](check_prime_prefix_pools.py) (`1406` lines, `0` `assert`, `0` `float`, `0` `ast.Div`) to deduplicate Check 1 fiber probes (`5,773`), add Control 1B in Check 2, enumerate exact sliding low-entropy counts (`26`, `30`, `765`) and fix the aligned `0000` comment in Check 3, fix the $x = 5/6$ comment, verify classwise Haar midpoint skew and tail margin, and certify Check 5 Weyl tail reductions against the smaller sufficient per-slot constant $\frac{2 b}{b - 1}$ for (3.5), and test explicit boundary witnesses (including empty sets for `2a, 2b, 3, 5` and exact `4 <= 4` at $K = R = \ell = 1$ for `4`) across all $7$ theorem signatures in Check 6.
- **Post-recheck-1 cleanup (against [`reviews/phase81/C-recheck-1.md`](../../../reviews/phase81/C-recheck-1.md)):** Updated Montgomery & Vaughan book Notes locator to §3.5 Notes (p. 102, paragraph "Section 3.3"), and updated §5(1) to cite the Brun–Titchmarsh per-pool upper bound of Theorem 1.3(3) (giving fraction $\ge c/(2C-c)$ of large pools) and bandwidth-$2H_k$ Fejér multipliers $\ge 1/2$ instead of an unqualified smoothing equivalence.
