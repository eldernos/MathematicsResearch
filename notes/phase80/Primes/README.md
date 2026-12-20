# Phase 80 · Package C: Prime order, continuing reciprocals, and the full binary gap

*Research and proof note for Phase 80, Package C ([dispatch](../../../docs/phase80-dispatch.md#c--prime-order-and-the-full-binary-gap), [design](../../../docs/prime-representations.md#change-only-the-order)). Cross-model review is internal and is not independent human peer review. Finite digit, rational-enclosure, and prime-gap computations below are strictly finite certificates or diagnostic measurements and never serve as asymptotic evidence ([evidence rules](../../../docs/research-objectives.md#evidence-labels)).*

**Companion verification files in this folder:**
- [`inputs.json`](inputs.json) — deterministic finite verification parameters (`1556` bytes, LF, SHA-256 `2caa60bcde8f1f9d9de2bdf1821863837e8132fbde484d16d62746f496c8ee5c`).
- [`check_prime_order.py`](check_prime_order.py) — pure Python standard-library exact integer and `fractions.Fraction` checker (zero floating-point literals or calls, zero `assert` statements; executes byte-identically under `python3 -I -B` and `python3 -I -B -O`; `46275` bytes, LF, SHA-256 `7e39043bcacda91e81d25bb1390ba9cf80c8b31d903614cd5a587a46f5be2dc0`).
- [`expected_output.txt`](expected_output.txt) — byte-for-byte reference output (`2539` bytes, LF, SHA-256 `54ad9e9a1c2739895dc0902ea403f466951954f5d496d49945c8c9cc85938f08`).

---

## Summary of claims, separate verdicts, quantifiers, prior work, and evidence labels

Fix an integer construction base $b \in \mathbb{Z}_{\ge 2}$. Throughout, $\log$ denotes the natural logarithm, $\{t\} := t - \lfloor t \rfloor \in [0, 1)$, $(x)_+ := \max(0, x)$, $\mathbb{T} := \mathbb{R}/\mathbb{Z}$ with canonical projection $\pi : \mathbb{R} \to \mathbb{T}$ ($\pi(t) := t \bmod 1$) and normalized Haar/Lebesgue measure $\lambda_{\mathbb{T}}$, and $\Sigma_g := \{0, 1, \dots, g - 1\}$ for any integer radix $g \ge 2$. For each integer $n \ge 1$, write $k_b(n) := 1 + \lfloor \log_b n \rfloor$ ($b^{k_b(n)-1} \le n < b^{k_b(n)}$), and partition the rational primes $\mathbb{P} = \{2, 3, 5, \dots\}$ into base-$b$ digit-length classes
$$
\mathcal{P}_k(b) := \bigl\{p \in \mathbb{P} : b^{k-1} \le p < b^k\bigr\}, \qquad m_k := \bigl|\mathcal{P}_k(b)\bigr|, \qquad M_K := \sum_{k = 1}^{K} m_k = \pi(b^K - 1) \quad (M_0 := 0).
$$
Concatenate the nonempty classes $\mathcal{P}_k(b)$ in increasing order of $k = 1, 2, \dots$, choosing an ordering $\sigma_k \in \mathfrak{S}(\mathcal{P}_k(b))$ within each length class $k$. This produces an enumeration $(p_j)_{j \ge 1}$ of $\mathbb{P}$ in which **both** the slot length $k_j := k_b(p_j)$ and the cumulative digit offset $S_j := \sum_{i = 1}^{j} k_i$ ($S_0 := 0$) are **deterministic invariants of $(b, j)$** (independent of $\boldsymbol{\sigma} = (\sigma_k)_{k \ge 1}$: for $M_{K-1} < j \le M_K$, $k_j = K$ and $S_j = \sum_{k=1}^{K-1} k m_k + K(j - M_{K-1})$). Retaining **all** infinite reciprocal tails at consecutive block offsets defines
$$
U_b = U_b(\boldsymbol{\sigma}) := \sum_{j = 1}^{\infty} b^{-S_{j-1}} \frac{b^{k_j - 1}}{p_j}.
$$

**Prior work entering Phase 80:**
1. **Consecutive finite blocks without tails ([`GF-590`](../../../docs/results.md#gf-590), [Phase 78](../../phase78/Primes/README.md)):** Truncating each reciprocal after its $k_j$-digit block $B_b(p) := \lfloor b^{2 k_b(p) - 1} / p \rfloor \bmod b^{k_b(p)}$ gives $C_b^{\mathrm{rec}}(\boldsymbol{\sigma}) := \sum_{j \ge 1} B_b(p_j) b^{-S_j}$, which is deterministically normal in base $b$ for *every* intra-class permutation $\boldsymbol{\sigma}$ (cf. Copeland–Erdős 1946; Pollack–Vandehey 2015, Theorem 1), because each block has preimage multiplicity $\le b$ and zero incoming fractional carry from earlier blocks ($b^{S_J} C_{b, \le J}^{\mathrm{rec}} \in \mathbb{Z}$). Deterministic base-$b$ block counting yields **no** normality conclusion for $C_b^{\mathrm{rec}}$ in multiplicatively independent bases $g \not\sim b$, and **breaks down** for $U_b^{\mathrm{nat}}$ even in base $b$ once continuing tails accumulate a moving fractional offset across slots.
2. **All-prime protected-pole and regrouped series ([`GF-10`](../../../docs/results.md#gf-10), [`GF-33`](../../../docs/results.md#gf-33)):** Earlier constructions in which every prime coprime to $b$ persists in shifted prefix denominators achieve base-$b$ polynomial normality by keeping the shifted denominator sub-exponential in the shift $N$: `GF-10` places terms at $n_k = 2^{k^3}$ with $\log_b q_N = \Theta_{b, p}((\log N)^{2/3})$ ($\mu = \infty$), and `GF-33` places distinguished poles on $2^k$ (with integer fillers on $n_j \asymp j\sqrt{\log j}$ in $V$) so $\log_b D_k = O_{b, p}(\log N) = o(N)$ ($\mu = 2$). Neither mechanism applies to $U_b$, where $\log_b D_J \sim S_J$ grows linearly with the shift.
3. **Logarithm-position prime sums and tail transfer ([`GF-591`](../../../docs/results.md#gf-591), [`GF-593`](../../../docs/results.md#gf-593), [Phase 79](../../phase79/Tails/README.md)):** Placing the finite blocks at their Taylor shifts in $P_b = \sum_p \frac{1}{p b^p} = T_b + R_b$ yields uncovered-zero density $\underline{\delta}_b^{\mathrm{uncov}} \ge \delta_b = \max(0, 1 - 1/\log b)$, settling nonnormality of $T_b$ and symmetric conditional transfer on $(P_b, R_b)$ for all $b \ge 3$, while $\delta_2 = 0$ is vacuous on full-length binary $(P_2, R_2)$ (forcing Phase 79 to pass to shortened blocks $(T_{2, \alpha}, R_{2, \alpha})$ for $0 < \alpha < \log 2$, with $R_{2, \alpha} - R_2 \ge 1/512 > 0$).
4. **Exchangeable pool conditioning ([`LS-20`](../../../docs/results.md#ls-20), [`Phase77Exchange.lean`](../../../NormalityChecker/Phase77Exchange.lean)):** Conditions ordered draws without replacement on the remaining intra-shell menu; here we combine remaining-pool conditioning with uniform real-arc preimage bounds across carry and tail perturbations.

### Separate verdicts across the four Package C regimes

| Regime / target | Verdict | Evidence label | Exact scope & first remaining gap |
| --- | --- | --- | --- |
| **1. Full intra-class permutations** ($\mathbb{P} = \bigotimes_{k \ge 1} \mathrm{Unif}(\mathfrak{S}(\mathcal{P}_k(b)))$) | **Almost-sure absolute normality PROVED** ($U_b(\boldsymbol{\sigma})$ is normal in **every** integer base $g \ge 2$ for $\mathbb{P}$-a.e. $\boldsymbol{\sigma}$) | `Paper proof` | All-cut cylinder bound $\le b^{-n + O_b(n \log \log n / \log n)}$, $\le 2$-cell radix covering to every $g \ge 2$, Hoeffding atypical-word union bound, Borel–Cantelli, and countable intersection over $(g, L, q)$. No effective discrepancy rate on individual realizations is claimed beyond Borel–Cantelli summability. |
| **2. Restricted $\lfloor \sqrt{k} \rfloor$-prefix permutations** ($\mathbb{P}_{\mathrm{rest}}$ within buckets sharing leading $\lfloor \sqrt{k} \rfloor$ base-$b$ digits, fixed bucket order) | **Two-sided entropy loss $\Delta H_b(k) \sim m_k \sqrt{k}$ AND almost-sure absolute normality PROVED** | `Paper proof` | Exact multinomial convexity handles empty, singleton, and sparse buckets unconditionally without short-interval prime assumptions, giving cylinder bound $\le b^{-n + O_b(n / \sqrt{\log n})}$ (generalizing to any $s_k = o(k)$ and identifying linear-prefix failure at $s_k = \lfloor \theta k \rfloor$, $\theta \in (0, 1]$). |
| **3. Increasing (natural) prime order** ($U_b^{\mathrm{nat}}$ with $p_1 < p_2 < \cdots$) | **Remains `Open` in every integer base $g \ge 2$ (including $g = b$)**; exact incoming offset formula & moving-offset collapse control proved | `Open` (normality of $U_b^{\mathrm{nat}}$); `Paper proof` (offset identity & control) | *First remaining gap:* $\Phi_{j-1} = \bigl\{\sum_{i=1}^{j-1} \frac{b^{S_{j-1} - S_{i-1} + k_i - 1} \bmod p_i}{p_i}\bigr\}$ varies deterministically with $j$; ruling out destructive correlation between $\Phi_{j-1}$ and $b^{k_j - 1}/p_j \bmod 1$ requires an unproved exponential-sum / discrepancy estimate across consecutive prime reciprocals. |
| **4. Full-length binary uncovered proportion** ($\underline{\delta}_2^{\mathrm{uncov}}$ for $T_2$ and $(P_2, R_2)$) | **Exact all-$N$ gap-excess identity, threshold $\lambda_{\mathrm{bin}} = 1/\log 2$, and record-gap zero-density barrier PROVED**; positivity $\underline{\delta}_2^{\mathrm{uncov}} > 0$ remains **`Open`** | `Paper proof` (identities & record-gap barrier); `Open` ($\underline{\delta}_2^{\mathrm{uncov}} > 0$) | *First remaining gap:* Unconditional empty-interval theorems (`arXiv:0809.2967v1`, Theorem 3) reach $\lambda \approx 1.1453587 < 1/\log 2 \approx 1.4426950$ (shortfall $> 0.297336294$), while primorial record-gap / limit-point clusters have zero density ($j(P(y))/P(y) \to 0$). Absent unconditional estimate at $\lambda > 1/\log 2$, **not** a proven obstruction. |

### Claim-by-claim ledger

| ID | Claim | Evidence label | Exact domain & quantifier order | External inputs |
| --- | --- | --- | --- | --- |
| **C-1** | Exact reduced denominator $\mathrm{den}(W_J) = \prod_{1 \le j \le J,\, p_j \nmid b} p_j$ for any distinct primes $(p_1, \dots, p_J)$ (including $p = b$ and $p \mid b$ integer terms and duplicate-prime cancellation control), two-sided all-cut inequality $S_J - J - 1 \le \log_b D_J < S_J$, linear denominator density $\log_b D_J = S_J - O_b(S_J/\log S_J) \sim S_J$, and separation from `GF-10`, `GF-33`, $C_b^{\mathrm{rec}}$, $P_b$, and $R_b$ (Theorem 1.1, Proposition 1.2, Proposition 1.3). | `Paper proof` | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall J \in \mathbb{N},\ \forall$ distinct primes $(p_1, \dots, p_J)$ (finite core uses no external input); $J \to \infty$ asymptotic uniform over $\boldsymbol{\sigma} \in \Omega$ | Prime Number Theorem ($\pi(x) \sim x/\log x$, $\vartheta(x) \sim x$) for $\log_b D_J \sim S_J$ only |
| **C-2** | Sharp telescoping future-tail enclosure $\frac{1}{b} b^{-S_j} < \mathrm{Tail}_j(\boldsymbol{\sigma}) < \tau_j b^{-S_j}$ (with binary wrap/exceedance witnesses and $0 < U_b < 47/54 < 1$ for all $b \ge 3$), all-offset circle compatible-prime bound $\le \min(|\mathcal{R}_j|, b^{k_j - m_j(n) + 1})$ (and completed-slot cap $B_{\mathrm{comp}}(b, k_j) \le b$, equal to $1$ for $b = 2, k_j \ge 3$), and tree-induction / falling-factorial cylinder bound $\sup_{|\mathcal{C}| \le b^{-n}} \mathbb{P}(\pi(U_b) \in \mathcal{C}) \le b^{-n + O_b(n \log \log n / \log n)}$ across every cut $n \ge 3$ (Lemma 2.1, Lemma 2.2, Theorem 2.3). | `Paper proof` | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall n \in \mathbb{Z}_{\ge 1},\ \forall$ arc $\mathcal{C} \subset \mathbb{T}$ with $|\mathcal{C}| \le b^{-n},\ \forall 1 \le j \le J(n),\ \forall \mathbf{p}_{< j} \in \mathcal{H}_{j-1}$ | Chebyshev's 1852 prime lower bound (or PNT) for $m_k \gg_b b^k / k$ in the asymptotic exponent $E_b(n)$ |
| **C-3** | Comparable-resolution $\le 2$-cell interval transfer to every radix $g \ge 2$, almost-sure absolute normality of $U_b$ under $\mathbb{P}$ (Theorem 3.2), unconditional two-sided entropy loss $m_k(\lfloor \sqrt{k} \rfloor - \log_b k - O_b(1)) \le \Delta H_b(k) < m_k \lfloor \sqrt{k} \rfloor$ and preserved almost-sure absolute normality under restricted $\lfloor \sqrt{k} \rfloor$-prefix permutations $\mathbb{P}_{\mathrm{rest}}$ including empty/singleton/sparse buckets (Theorem 3.3), plus deterministic incoming-offset formula and moving-offset zero-collapse control for natural order $U_b^{\mathrm{nat}}$ (Proposition 3.4; normality of $U_b^{\mathrm{nat}}$ itself remains `Open`). | `Paper proof` (Theorems 3.2–3.3 & Prop. 3.4); `Open` (normality of $U_b^{\mathrm{nat}}$) | $\forall b \in \mathbb{Z}_{\ge 2},\ \mathbb{P}\bigl(\forall g \in \mathbb{Z}_{\ge 2},\ D_M(U_b; g) \to 0\bigr) = 1$ and $\mathbb{P}_{\mathrm{rest}}\bigl(\forall g \in \mathbb{Z}_{\ge 2},\ D_M(U_b; g) \to 0\bigr) = 1$ (one full-measure event simultaneously across all integer radices $g \ge 2$) | Chebyshev's 1852 prime lower bound (or PNT); Hoeffding (1963) & First Borel–Cantelli Lemma (proved inline) |
| **C-4** | Exact all-$N$ uncovered site identity $|G_N(b)| = k_b(2) + \sum_{m=1}^{M_b(N)-1} ((p_{m+1}-p_m) - (k_m+1) + (k_{m+1}-k_m))_+ + (N - e_{M_b(N)})_+$ with telescoping length-jump error $0 \le \Delta_b^{\mathrm{len}} \le \lfloor \log_b N \rfloor$, equivalence of $\underline{\delta}_2^{\mathrm{uncov}} > 0$ with empty logarithmic integer intervals $\mathcal{B}_1(\lambda \log X)$ at $\lambda_{\mathrm{bin}} = 1/\log 2$, primary audit against Cheer–Goldston (1987) and Bazzanella–Languasco–Zaccagnini (`arXiv:0809.2967v1`, Theorem 3 & Theorem 5), and zero-density proof for record gaps and Erdős–Rankin / Maynard / FGKT / FGKMT / Merikoski primorial clusters (Theorem 4.1, Proposition 4.2, Proposition 4.3; positivity $\underline{\delta}_2^{\mathrm{uncov}} > 0$ itself remains `Open`). | `Paper proof` (identities, threshold equivalence, & zero-density barrier); `Open` ($\underline{\delta}_2^{\mathrm{uncov}} > 0$) | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall N \in \mathbb{Z}_{\ge k_b(2)+1}$ (exact finite identity); asymptotic threshold comparison as $X \to \infty$ | PNT ($p_{\pi(X)+1} - p_{\pi(X)} = o(X)$); Iwaniec (1978) Jacobsthal bound $j(P(y)) \ll y^2$ for primorial translation density; `arXiv:0809.2967v1` cited for comparison |
| **C-5** | Exact Python integer and `Fraction` verification suite ([`inputs.json`](inputs.json), [`check_prime_order.py`](check_prime_order.py), [`expected_output.txt`](expected_output.txt)) covering Checks 1–6 and replayed byte-identically on Hail under `python3 -I -B` and `python3 -I -B -O`. | `Finite certificate` | Bounded finite ranges in Checks 1–6 (Check 6 prime-gap figures up to $X = 10^5$ explicitly labeled finite diagnostic measurements) | None |

**Explicit non-implications and benchmark separation:**
1. **Strict separation from the Copeland–Erdős constant ([`BC-48`](../../../docs/constants/bc-48.md)):** The original Copeland–Erdős decimal $0.235711131719\ldots_{10}$ concatenates the decimal digits of the primes $p_j$ themselves (without reciprocals and without continuing tails); its base-$10$ normality (Copeland & Erdős 1946) and first-order discrepancy profile ([`CC-70`](../../phase76/Results.md#5-the-prime-decimal-first-order-profile)) remain distinct from $U_b$, and its transcendence and base-$g$ ($g \ne 10$) normality remain `Open`.
2. **Almost-sure results do not promote deterministic constants:** Almost-sure absolute normality of $U_b(\boldsymbol{\sigma})$ under $\mathbb{P}$ and $\mathbb{P}_{\mathrm{rest}}$ implies **nothing** about the specific deterministic realization $U_b^{\mathrm{nat}}$ (natural order), nor about $P_b = \sum_p \frac{1}{p b^p}$, $R_b$, or $\log(\frac{b}{b-1})$ (in particular $\ln 2$, [`BC-09`](../../../docs/constants/bc-09.md)). Zero benchmark statuses change in this package.

---

## 1. Exact reduced denominators of shifted partial sums and denominator-density comparison (C1)

### 1.1 Exact reduced denominator and treatment of primes dividing $b$

#### Theorem 1.1 (Exact reduced denominator of shifted continuing-reciprocal partial sums)
*Evidence label: `Paper proof` (pure elementary arithmetic over $\mathbb{Z}$ and $\mathbb{Q}$, requiring zero external inputs; verified across $864$ cuts and $13{,}849$ prime-residue checks in Check 1 of [`check_prime_order.py`](check_prime_order.py)).*

Fix an integer base $b \ge 2$, an integer $J \ge 0$, and **any** sequence of pairwise distinct primes $(p_1, \dots, p_J)$ (not necessarily ordered by size or length class). Put $k_j := k_b(p_j) = 1 + \lfloor \log_b p_j \rfloor \ge 1$, $S_0 := 0$, $S_j := \sum_{i = 1}^{j} k_i$, and consider the shifted partial sum
$$
W_J := b^{S_J} \sum_{j = 1}^{J} b^{-S_{j-1}} \frac{b^{k_j - 1}}{p_j} \in \mathbb{Q}. \tag{1.1}
$$
1. **Exact exponent positivity and integrality of radix-dividing prime terms ($p_j \mid b$, including $p_j = b$):** For every $1 \le j \le J$, the exponent of $b$ in the $j$-th summand of $W_J$ is
   $$
   e_{J, j} := S_J - S_{j-1} + k_j - 1 = (S_J - S_j) + 2 k_j - 1 \ge 1. \tag{1.2}
   $$
   Consequently, whenever $p_j \mid b$:
   - If $b$ is composite and $p_j \mid b$, then $2 \le p_j \le b/2 < b$, so $k_j = 1$, $e_{J, j} = (S_J - S_j) + 1 \ge 1$, and $\frac{b^{e_{J, j}}}{p_j} = \frac{b}{p_j} b^{S_J - S_j} \in \mathbb{Z}_{\ge 1}$.
   - If $b$ is prime and $p_j = b$, then $k_j = 2$, $e_{J, j} = (S_J - S_j) + 3 \ge 3$, and $\frac{b^{e_{J, j}}}{b} = b^{S_J - S_j + 2} = b^{S_J - S_{j-1}} \in \mathbb{Z}_{\ge b^2}$.

   In **both** cases, every prime $p_j \mid b$ contributes an exact positive integer to $W_J$ and factor $1$ to its reduced denominator.
2. **Exact reduced denominator and numerator residue modulo each $p_r \nmid b$:** Let $\mathcal{Q}_J := \{1 \le j \le J : p_j \nmid b\}$ and $D_J := \prod_{j \in \mathcal{Q}_J} p_j \in \mathbb{Z}_{\ge 1}$ (with empty product $D_J = 1$ when $\mathcal{Q}_J = \emptyset$). Writing $W_J = N_J / D_J$ with
   $$
   N_J := D_J \sum_{\substack{1 \le j \le J \\ p_j \mid b}} \frac{b^{e_{J, j}}}{p_j} + \sum_{j \in \mathcal{Q}_J} b^{e_{J, j}} \prod_{\substack{i \in \mathcal{Q}_J \\ i \ne j}} p_i \in \mathbb{Z}, \tag{1.3}
   $$
   every index $r \in \mathcal{Q}_J$ satisfies
   $$
   N_J \equiv b^{e_{J, r}} \prod_{\substack{i \in \mathcal{Q}_J \\ i \ne r}} p_i \not\equiv 0 \pmod{p_r}. \tag{1.4}
   $$
   Hence $\gcd(N_J, D_J) = 1$, and the **exact reduced denominator of $W_J$ is $D_J = \prod_{1 \le j \le J,\, p_j \nmid b} p_j$**.
3. **Necessity of pairwise distinctness (negative control):** If duplicate primes are permitted, $p_r$ can divide the sum of its own numerators and cancel completely from the reduced denominator: for $(b, J) = (2, 3)$ and $(q_1, q_2, q_3) = (3, 3, 3)$ ($k_j = 2, S_3 = 6$), $W_3 = \frac{2^7 + 2^5 + 2^3}{3} = \frac{168}{3} = 56 \in \mathbb{Z}$ has reduced denominator $1 \ne 3^3$ (and at $J = 2$, $(3, 3)$ gives $W_2 = \frac{40}{3}$ with reduced denominator $3 \ne 3^2$).

*Proof.* For (1), $1 \le j \le J$ implies $S_J - S_j = \sum_{i = j + 1}^{J} k_i \ge 0$, while $k_j \ge 1$ gives $2 k_j - 1 \ge 1$, proving (1.2). Since $e_{J, j} \ge 1$, $p_j \mid b$ implies $p_j \mid b \mid b^{e_{J, j}}$, giving integrality in both subcases (at $p_j = b$, $b^1 \le b < b^2 \implies k_j = 2 \implies e_{J, j} = S_J - S_j + 3$).

For (2), $N_J \in \mathbb{Z}$ and $W_J = N_J / D_J$ follow immediately from clearing $p_j$ ($j \in \mathcal{Q}_J$) and using (1) on $p_j \mid b$. Fix any $r \in \mathcal{Q}_J$. In (1.3), $p_r \mid D_J$ kills the first term modulo $p_r$, and for every $j \in \mathcal{Q}_J \setminus \{r\}$ the product $\prod_{i \in \mathcal{Q}_J, i \ne j} p_i$ contains the factor $p_r$ (at $i = r$), vanishing modulo $p_r$. Only the $j = r$ summand survives modulo $p_r$, giving the congruence in (1.4). Because $p_r$ is prime with $p_r \nmid b$, Euclid's lemma gives $p_r \nmid b^{e_{J, r}}$; because $p_1, \dots, p_J$ are pairwise distinct primes, $p_r \nmid p_i$ for every $i \in \mathcal{Q}_J \setminus \{r\}$, so Euclid's lemma gives $p_r \nmid \prod_{i \in \mathcal{Q}_J, i \ne r} p_i$ and hence $p_r \nmid N_J$. Since $D_J$ is a product of primes $\{p_r : r \in \mathcal{Q}_J\}$ none of which divides $N_J$, $\gcd(N_J, D_J) = 1$. Direct arithmetic confirms (3). $\square$

**Concrete $p = b$ and $p \mid b$ witnesses (certified in Check 1 of [`check_prime_order.py`](check_prime_order.py)):**
- *Prime base $b = 2$, class $\mathcal{P}_2(2) = \{2, 3\}$:* Under ordering $(2, 3)$, $W_1 = 2^2 \cdot \frac{2}{2} = \frac{4}{1}$ ($\mathrm{den} = 1$) and $W_2 = 2^4(1 + \frac{1}{6}) = \frac{56}{3}$ ($\mathrm{den} = 3$); under reversed ordering $(3, 2)$, $W_1 = 2^2 \cdot \frac{2}{3} = \frac{8}{3}$ ($\mathrm{den} = 3$) and $W_2 = 2^4(\frac{2}{3} + \frac{1}{4}) = \frac{44}{3}$ ($\mathrm{den} = 3$, unchanged when $p_2 = 2 = b$ enters).
- *Composite base $b = 6$, class $\mathcal{P}_1(6) = \{2, 3, 5\}$:* Under $(2, 3, 5)$, $W_1 = 6^1 \cdot \frac{1}{2} = 3$ ($\mathrm{den} = 1$), $W_2 = 6^2(\frac{1}{2} + \frac{1}{18}) = 20$ ($\mathrm{den} = 1$, as both $2 \mid 6$ and $3 \mid 6$), and $W_3 = 6^3(\frac{5}{9} + \frac{1}{180}) = \frac{606}{5}$ ($\mathrm{den} = 5$). At $b = 30$ with $(2, 3, 5)$, $\mathrm{den}(W_1) = \mathrm{den}(W_2) = \mathrm{den}(W_3) = 1$.

---

### 1.2 Linear denominator growth $\log_b D_J \sim S_J$ and comparison with `GF-10`, `GF-33`, $P_b$, and $R_b$

#### Proposition 1.2 (All-cut denominator logarithm brackets and full linear density $\log_b D_J \sim S_J$)
*Evidence label: `Paper proof` (two-sided finite inequality (1.5) uses no external input; asymptotic (1.6) uses the Prime Number Theorem).*

1. **Universal finite bracket:** For every integer base $b \ge 2$, every $J \ge 1$, and **every** $J$-tuple of pairwise distinct primes $(p_1, \dots, p_J)$:
   $$
   S_J - J - 1 \;\le\; S_J - J - \log_b\bigl(\mathrm{rad}(b)\bigr) \;\le\; \log_b D_J \;<\; S_J, \qquad \mathrm{rad}(b) := \prod_{p \mid b} p \le b. \tag{1.5}
   $$
2. **Uniform asymptotic across intra-class permutations:** For every intra-class permutation sequence $\boldsymbol{\sigma} \in \Omega$, as $J \to \infty$ (equivalently $S_J \to \infty$), uniformly in $\boldsymbol{\sigma}$:
   $$
   \log_b D_J = S_J - O_b\!\left(\frac{S_J}{\log S_J}\right) = \bigl(1 - o(1)\bigr) S_J, \qquad \lim_{J \to \infty} \frac{\log_b D_J}{S_J} = 1. \tag{1.6}
   $$

*Proof.* (1) For each $1 \le j \le J$, $b^{k_j - 1} \le p_j < b^{k_j}$ takes base-$b$ logarithms to $k_j - 1 \le \log_b p_j < k_j$. Summing over $1 \le j \le J$ gives $S_J - J \le \sum_{j = 1}^{J} \log_b p_j < S_J$ (strict on the right because $J \ge 1$). The primes $p_j \mid b$ in $\{p_1, \dots, p_J\}$ are distinct prime divisors of $b$, so their product divides $\mathrm{rad}(b) \le b$ and their $\log_b$-sum lies in $[0, \log_b \mathrm{rad}(b)] \subseteq [0, 1]$. Subtracting yields (1.5).

(2) Locate $K = k_J$ so $M_{K-1} < J \le M_K$. By the Prime Number Theorem ($\pi(x) \sim \frac{x}{\log x}$, Montgomery & Vaughan 2007, Theorem 6.9, p. 179), for $K \ge 2$ we have $S_J > S_{M_{K-1}} \ge (K - 1) m_{K-1} \gg_b b^K$, whence $K \asymp_b \log_b S_J$. Meanwhile, splitting $J = M_{\lfloor K/2 \rfloor} + (J - M_{\lfloor K/2 \rfloor})$ bounds $J \le b^{\lfloor K/2 \rfloor} + \frac{S_J}{\lfloor K/2 \rfloor + 1} = O_b(S_J / K) = O_b(S_J / \log S_J)$. Substituting into (1.5) gives (1.6) uniformly over $\boldsymbol{\sigma} \in \Omega$. $\square$

#### Proposition 1.3 (Six-series structural separation: $U_b$ vs. `GF-10`, `GF-33`, $C_b^{\mathrm{rec}}$, $P_b$, and $R_b$)
*Evidence label: `Paper proof` (finite primorial comparison verified up to $X = 60$ across $b \in \{2, 3, 6, 10\}$ in Check 1 of [`check_prime_order.py`](check_prime_order.py)).*

1. **Relationship between $U_b(\boldsymbol{\sigma})$ and $C_b^{\mathrm{rec}}(\boldsymbol{\sigma})$ (`GF-590`):** Letting $j_b$ denote the unique slot with $p_{j_b} = b$ when $b$ is prime, Euclidean division $b^{2 k_j - 1} = p_j B_b(p_j) + (b^{2 k_j - 1} \bmod p_j)$ for $p_j \ne b$ and $B_b(b) = 0$ give the exact decomposition
   $$
   U_b(\boldsymbol{\sigma}) = C_b^{\mathrm{rec}}(\boldsymbol{\sigma}) + \mathbf{1}_{b\text{ prime}} \cdot b^{-S_{j_b - 1}} + \sum_{\substack{j \ge 1 \\ p_j \nmid b}} \frac{b^{2 k_j - 1} \bmod p_j}{p_j} \, b^{-S_j}. \tag{1.7}
   $$
   Unlike $R_b = P_b - T_b$ in logarithm placement (`GF-593`), where uncovered gaps of density $\ge \delta_b$ isolate $P_b - R_b = T_b$ modulo $1$, in (1.7) there are **zero uncovered gaps**: every block $[S_{j-1} + 1, S_j]$ receives the accumulated continuing periodic tails of **all** earlier primes $p_i \nmid b$ ($1 \le i < j$).
2. **Exact shifted denominators of $P_b$ and $R_b$ (`GF-593`) vs. $U_b$:** Truncating $P_b = \sum_p \frac{1}{p b^p}$ and $R_b = P_b - T_b$ to primes $p \le X$:
   - For every integer $X \ge b + 1$, $b^X \sum_{p \le X} \frac{1}{p b^p} = \sum_{p \le X} \frac{b^{X - p}}{p}$ has $X - p \ge 1$ whenever $p \mid b$ (note the boundary exception at $X = b$ when $b$ is prime, where $b^b \cdot \frac{1}{b \cdot b^b} = \frac{1}{b}$ retains denominator $b$ because $X - b = 0$, in contrast to $e_{J, J} = 3$ in Theorem 1.1(1)), so $\mathrm{den}(b^X P_{b, \le X}) = \prod_{p \le X,\, p \nmid b} p$.
   - Setting $E_b(X) := \max_{p \le X}(p + 2 k_b(p) - 1)$ for $X \ge b$, $b^{E_b(X)} R_{b, \le X} = \mathbf{1}_{b\text{ prime}} b^{E_b(X) - (b+1)} + \sum_{p \le X,\, p \nmid b} \frac{(b^{2 k_b(p)-1} \bmod p) b^{E_b(X) - e_b(p)}}{p}$ also has reduced denominator $\prod_{p \le X,\, p \nmid b} p$ (since $p \nmid b \implies p \nmid (b^{2 k_b(p)-1} \bmod p)$).

| Construction | Shifted prefix at scale $N$ | Exact reduced denominator $q_N$ | Asymptotic $\log_b q_N$ vs. shift $N$ | Distributional mechanism |
| --- | --- | --- | --- | --- |
| **[`GF-10`](../../../docs/results.md#gf-10)** ($W$ on $n_k = 2^{k^3}$) | $b^N \sum_{2^{i^3} \le N} \frac{1}{p^{i^2} \ell_i b^{2^{i^3}}}$ | $p^{k^2} \ell_1 \cdots \ell_k$ ($2^{k^3} \le N < 2^{(k+1)^3}$) | $\Theta_{b, p}\bigl((\log N)^{2/3}\bigr) = o(\log N)$ | Protected $p$-adic pole; full periods $\mathrm{ord}_{q_N}(b) \le N^{o(1)} \ll N$; $\mu(W) = \infty$ |
| **[`GF-33`](../../../docs/results.md#gf-33)** ($W, W', V$ on shells $2^k$; $n_j \asymp j\sqrt{\log j}$ in $V$) | $b^N V_{\le N}$ ($2^k \le N < 2^{k+1}$, integer fillers $= 1$) | $D_k = p^k \prod_{j^2 \le k} \ell_j$ | $\Theta_{b, p}(\log N) = o(N)$ | Geometric regrouping + anchored upper-set $p$-pole; $\mu(V) = 2$ |
| **[`GF-590`](../../../docs/results.md#gf-590)** ($C_b^{\mathrm{rec}}$) | $b^{S_J} \sum_{j=1}^J B_b(p_j) b^{-S_j}$ ($N = S_J$) | $1$ (pure $b$-adic rational) | $0$ | Zero carry across blocks; deterministic preimage cap $\le b$ in base $b$ only |
| **Fixed-index $P_b$ & $R_b$ ([`GF-593`](../../../docs/results.md#gf-593))** | $b^X P_{b, \le X}$ ($N = X \ge b+1$); $b^{E_b(X)} R_{b, \le X}$ | $\prod_{p \le X,\, p \nmid b} p$ | $\sim \frac{N}{\log b}$ (slope $\frac{1}{\log b} \ne 1$) | Slope $< 1$ for $b \ge 3$ leaves uncovered density $\ge 1 - \frac{1}{\log b}$; slope $\frac{1}{\log 2} > 1$ at $b = 2$ |
| **Ordered continuing series $U_b(\boldsymbol{\sigma})$ (Phase 80)** | $W_J = b^{S_J} U_{b, \le J}$ ($N = S_J$) | $D_J = \prod_{1 \le j \le J,\, p_j \nmid b} p_j$ | $\sim N$ (**full linear slope $1$** in every base $b \ge 2$) | Period of $1/D_J$ exceeds shift $N$; analyzed via remaining-pool branching uniformly over accumulated offsets |

---

## 2. Uniform intra-class permutations, future-tail telescoping, and cylinder branching (C2)

### 2.1 Sharp future-tail telescoping enclosure, wraparound at $b = 2$, and non-wrapping for $b \ge 3$

Equip $\Omega := \prod_{k = 1}^{\infty} \mathfrak{S}(\mathcal{P}_k(b))$ with the product probability measure $\mathbb{P} := \bigotimes_{k = 1}^{\infty} \mathrm{Unif}(\mathfrak{S}(\mathcal{P}_k(b)))$. Recall that $m_1 = 0$ iff $b = 2$, $m_1 = 1$ iff $b = 3$ ($\mathcal{P}_1(3) = \{2\}$), and $m_k \ge 2$ for every $(b, k) \notin \{(2, 1), (3, 1)\}$ (by Ramanujan's 1919 two-prime Bertrand bound $\pi(2x) - \pi(x) \ge 2$ for $x \ge 6$ and direct inspection of $b^{k-1} < 6$). For any $\boldsymbol{\sigma} \in \Omega$ and cut $j \ge 0$, decompose
$$
U_b(\boldsymbol{\sigma}) = \alpha_j(\mathbf{p}_{\le j}) + \mathrm{Tail}_j(\boldsymbol{\sigma}), \qquad
\alpha_j(\mathbf{p}_{\le j}) := \sum_{i = 1}^{j} b^{-S_{i-1}} \frac{b^{k_i - 1}}{p_i}, \qquad
\mathrm{Tail}_j(\boldsymbol{\sigma}) := \sum_{i = j + 1}^{\infty} b^{-S_{i-1}} \frac{b^{k_i - 1}}{p_i}.
$$

#### Lemma 2.1 (Sharp telescoping future-tail bounds, binary wrap/exceedance witnesses, and $U_b < 1$ for $b \ge 3$)
*Evidence label: `Paper proof` (binary witnesses and ternary upper bound certified exhaustively across $960 + 720$ permutations in Check 2 of [`check_prime_order.py`](check_prime_order.py)).*

Fix $b \in \mathbb{Z}_{\ge 2}$, $j \in \mathbb{N}$, and any realized prefix $\mathbf{p}_{\le j} = (p_1, \dots, p_j) \in \mathcal{H}_j$. Put
$$
\tau_j(\mathbf{p}_{\le j}) := \begin{cases}
1, & \text{if } b \text{ is composite or } b \in \{p_1, \dots, p_j\} \text{ (in particular, for all } j \ge \pi(b^2 - 1)\text{)}, \\
1 + b^{-2}, & \text{if } b \text{ is prime and } b \notin \{p_1, \dots, p_j\}.
\end{cases} \tag{2.1}
$$
1. **Strict two-sided future-tail enclosure:** For **every** completion $(p_{j+1}, p_{j+2}, \dots)$ extending $\mathbf{p}_{\le j}$ in $\Omega$,
   $$
   \frac{1}{b} \, b^{-S_j} \;<\; \mathrm{Tail}_j(\boldsymbol{\sigma}) \;<\; \tau_j(\mathbf{p}_{\le j}) \, b^{-S_j} \;\le\; \left(1 + \frac{1}{b^2}\right) b^{-S_j}. \tag{2.2}
   $$
   Consequently, as $(p_{j+1}, p_{j+2}, \dots)$ varies over all admissible completions, $\mathrm{Tail}_j(\boldsymbol{\sigma})$ lies in an open interval of width strictly at most $\bigl(\tau_j(\mathbf{p}_{\le j}) - \frac{1}{b}\bigr) b^{-S_j} \le \bigl(1 - \frac{b - 1}{b^2}\bigr) b^{-S_j} < b^{-S_j}$.
2. **Sharpness of $\tau_j = 1 + b^{-2} > 1$ when $b = 2 \notin \{p_1, \dots, p_j\}$ and global range of $U_b$:**
   - **Binary ($b = 2$, $\mathcal{P}_2(2) = \{2, 3\}$):** Naive $\mathrm{Tail}_j < b^{-S_j}$ **fails** whenever $2 \notin \{p_1, \dots, p_j\}$:
     - At $j = 0$ ($b^{-S_0} = 1$): every $\boldsymbol{\sigma}$ with $p_1 = 2$ (so $p_2 = 3$) satisfies $\frac{7}{6} < 1.209278340 < U_2(\boldsymbol{\sigma}) < 1.221882434 < \frac{5}{4} = (1 + 2^{-2}) 2^{-S_0}$, so **$U_2(\boldsymbol{\sigma}) > 1$ wraps modulo $1$ across $0 \equiv 1$**; whereas every $\boldsymbol{\sigma}$ with $p_1 = 3$ (so $p_2 = 2$) satisfies $\frac{29}{30} < U_2(\boldsymbol{\sigma}) < 1$.
     - At $j = 1$ with $p_1 = 3$ ($S_1 = 2$, $2^{-S_1} = \frac{1}{4}$, $2 \notin \{p_1\}$): $p_2 = 2$ forces $\frac{1}{4} < \frac{163}{560} < 0.292611673 < \mathrm{Tail}_1(\boldsymbol{\sigma}) < 0.305215767 < \frac{5}{16} = (1 + 2^{-2}) 2^{-S_1}$.
   - **All bases $b \ge 3$ (never wrap past $1$):** For every integer base $b \ge 3$ and every $\boldsymbol{\sigma} \in \Omega$,
     $$
     0 \;<\; U_b(\boldsymbol{\sigma}) \;<\; \frac{1}{2} + \left(1 + \frac{1}{b^2}\right) \frac{1}{b} \;\le\; \frac{47}{54} \;<\; 1, \qquad \text{so } \{U_b(\boldsymbol{\sigma})\} = U_b(\boldsymbol{\sigma}). \tag{2.3}
     $$

*Proof.* (1) *Lower bound:* Every prime $p_i$ ($i \ge j + 1$) satisfies $p_i < b^{k_i}$, so $\frac{b^{k_i - 1}}{p_i} > \frac{1}{b}$ and all summands of $\mathrm{Tail}_j(\boldsymbol{\sigma})$ are strictly positive; retaining the single term $i = j + 1$ gives $\mathrm{Tail}_j(\boldsymbol{\sigma}) > b^{-S_j} \cdot \frac{1}{b}$.

*Upper bound:* Examine each term $i \ge j + 1$.
- If $p_i \ne b$, then $p_i$ is not a power of $b$ ($b^0 = 1 \notin \mathbb{P}$, $b^1 = b \ne p_i$, and $b^{k-1}$ is composite for $k \ge 3$), so $p_i \ge b^{k_i - 1} + 1$. Moreover, $b^{k_i} - (b^{k_i - 1} + 1) = b^{k_i - 1}(b - 1) - 1 = 0$ holds only at $(b, k_i) = (2, 1)$, where $\mathcal{P}_1(2) = \emptyset$; hence for **every** prime $p_i \ne b$ we have $b^{k_i - 1} + 1 < b^{k_i}$ strictly, and therefore
  $$
  b^{-S_{i-1}} \frac{b^{k_i - 1}}{p_i} \;\le\; b^{-S_{i-1}} \left(1 - \frac{1}{b^{k_i - 1} + 1}\right) \;<\; b^{-S_{i-1}} \bigl(1 - b^{-k_i}\bigr) = b^{-S_{i-1}} - b^{-S_i}. \tag{2.4}
  $$
- If $p_i = b$ (which occurs for at most one index $i_* \ge j + 1$, and only when $b$ is prime and $b \notin \{p_1, \dots, p_j\}$), then $k_{i_*} = 2$ and $S_{i_*} = S_{i_* - 1} + 2 \ge S_j + 2$, so
  $$
  b^{-S_{i_* - 1}} \frac{b^{2 - 1}}{b} = b^{-S_{i_* - 1}} = \bigl(b^{-S_{i_* - 1}} - b^{-S_{i_*}}\bigr) + b^{-S_{i_*}} \;\le\; \bigl(b^{-S_{i_* - 1}} - b^{-S_{i_*}}\bigr) + b^{-2} b^{-S_j}. \tag{2.5}
  $$
Let $i_0 \in \{j + 1, j + 2\}$ be the first index $\ge j + 1$ with $p_{i_0} \ne b$, and let $\delta_{i_0} := (b^{-S_{i_0 - 1}} - b^{-S_{i_0}}) - b^{-S_{i_0 - 1}} \frac{b^{k_{i_0} - 1}}{p_{i_0}} > 0$ be its fixed positive margin in (2.4). For every partial cutoff $N \ge i_0$, telescoping $\sum_{i = j + 1}^{N} (b^{-S_{i-1}} - b^{-S_i}) = b^{-S_j} - b^{-S_N} < b^{-S_j}$ yields $\sum_{i = j + 1}^{N} b^{-S_{i-1}} \frac{b^{k_i - 1}}{p_i} \le \tau_j(\mathbf{p}_{\le j}) b^{-S_j} - \delta_{i_0} - b^{-S_N}$. Letting $N \to \infty$ preserves strict inequality $\mathrm{Tail}_j(\boldsymbol{\sigma}) \le \tau_j(\mathbf{p}_{\le j}) b^{-S_j} - \delta_{i_0} < \tau_j(\mathbf{p}_{\le j}) b^{-S_j}$.

(2) At $b = 2$, $j = 0$ with $p_1 = 2, p_2 = 3$, the first two terms already contribute $1 + \frac{1}{6} = \frac{7}{6} > 1$; at $j = 1$ with $p_1 = 3, p_2 = 2$, the minimum of $p_3, p_4 \in \{5, 7\}$ occurs at $(p_3, p_4) = (7, 5)$, contributing $\frac{1}{4} + \frac{1}{28} + \frac{1}{160} = \frac{163}{560} > \frac{1}{4}$. For $b \ge 3$, $2 \in \mathcal{P}_1(b)$ makes $m_1 \ge 1$, so $k_1 = 1$, $S_1 = 1$, $p_1 \ge 2 \implies \alpha_1 = \frac{1}{p_1} \le \frac{1}{2}$, and (2.2) gives $\mathrm{Tail}_1(\boldsymbol{\sigma}) < (1 + b^{-2}) b^{-1} \le \frac{10}{27}$ ($b \ge 3$), proving $U_b(\boldsymbol{\sigma}) < \frac{1}{2} + \frac{10}{27} = \frac{47}{54} < 1$. $\square$

---

### 2.2 Uniform one-step compatible-prime branching bound across all offsets, carries, and wraparound

Fix any target resolution $n \in \mathbb{Z}_{\ge 1}$ and locate the unique active slot $J = J(n) \ge 1$ satisfying
$$
S_{J - 1} < n \le S_J.
$$
For each slot $1 \le j \le J$, define the number of constrained digits in slot $j$ by
$$
m_j(n) := \min(n, S_j) - S_{j - 1} = \begin{cases}
k_j, & \text{if } 1 \le j \le J - 1 \text{ (completed slot)}, \\
\ell := n - S_{J - 1} \in \{1, \dots, k_J\}, & \text{if } j = J \text{ (final unfinished or boundary slot)}.
\end{cases}
$$
At slot $j$ ($M_{k-1} < j \le M_k$, $k = k_j$, intra-class draw $r := j - M_{k-1} \in \{1, \dots, m_k\}$), given any realized prefix $\mathbf{p}_{< j} = (p_1, \dots, p_{j-1})$, let $\mathcal{R}_j(\mathbf{p}_{< j}) := \mathcal{P}_k(b) \setminus \{p_{M_{k-1}+1}, \dots, p_{j-1}\}$ ($|\mathcal{R}_j(\mathbf{p}_{< j})| = m_k - r + 1$) be the remaining unused pool in class $k$.

#### Lemma 2.2 (All-offset one-step compatible-prime bound, including unfinished blocks, small pools, and wraparound)
*Evidence label: `Paper proof` (verified against the exact uncountable-offset supremum on $\mathbb{T}$ across $329$ $(b, k, r, n)$ configurations in Check 3 of [`check_prime_order.py`](check_prime_order.py)).*

Fix $b \in \mathbb{Z}_{\ge 2}$, $n \in \mathbb{Z}_{\ge 1}$, **any** arc $\mathcal{C} = \pi([u, u + \delta)) \subset \mathbb{T}$ of length $0 < \delta \le b^{-n}$ (in particular any aligned base-$b$ length-$n$ cylinder $\mathcal{C} = \pi(I_w^{(b)})$, $w \in \Sigma_b^n$), any slot $1 \le j \le J(n)$, and any realized prefix $\mathbf{p}_{< j} \in \mathcal{H}_{j-1}$ (or any subset pool $\mathcal{R} \subseteq \mathcal{P}_{k_j}(b)$ and **any** arbitrary real incoming offset $\alpha_{j-1} \in \mathbb{R}$). Define the compatible next-prime set
$$
\mathrm{Comp}_j(\mathcal{C}; \mathbf{p}_{< j}, \mathcal{R}) := \Bigl\{p \in \mathcal{R} : \exists (p_{j+1}, p_{j+2}, \dots) \text{ extending } (\mathbf{p}_{< j}, p) \text{ in } \Omega \text{ with } \pi\bigl(U_b(\boldsymbol{\sigma})\bigr) \in \mathcal{C}\Bigr\}.
$$
1. **Universal bound across completed and unfinished slots:**
   $$
   \bigl|\mathrm{Comp}_j(\mathcal{C}; \mathbf{p}_{< j}, \mathcal{R})\bigr| \;\le\; \min\!\Bigl(|\mathcal{R}|,\; b^{k_j - m_j(n) + 1}\Bigr). \tag{2.6}
   $$
2. **Sharpened completed-slot bound ($1 \le j \le J(n) - 1$, where $m_j(n) = k_j$):** For every completed slot $1 \le j \le J(n) - 1$,
   $$
   \bigl|\mathrm{Comp}_j(\mathcal{C}; \mathbf{p}_{< j}, \mathcal{R})\bigr| \;\le\; \min\!\Bigl(|\mathcal{R}|,\; B_{\mathrm{comp}}(b, k_j)\Bigr) \;\le\; \min\bigl(|\mathcal{R}|,\, b\bigr), \tag{2.7}
   $$
   where
   $$
   B_{\mathrm{comp}}(b, k) := \begin{cases}
   \pi(b - 1) \le b - 2, & \text{if } k = 1, \\
   2, & \text{if } b = 2 \text{ and } k = 2, \\
   1, & \text{if } b = 2 \text{ and } k \ge 3, \\
   \frac{b + 1}{2} \le b - 1, & \text{if } b \ge 3 \text{ is odd and } k \ge 2, \\
   \frac{b}{2} + 1 \le b - 1, & \text{if } b \ge 4 \text{ is even and } k \ge 2.
   \end{cases} \tag{2.8}
   $$

*Proof.* Trivial cardinality gives $|\mathrm{Comp}_j| \le |\mathcal{R}| \le |\mathcal{P}_{k_j}(b)|$. First dispose of $j = 1$ and of $k_j = 1$:
- If $k_j = 1$ (which also covers $j = 1$ for every $b \ge 3$, since $2 \in \mathcal{P}_1(b)$), then $|\mathcal{R}| \le |\mathcal{P}_1(b)| = \pi(b - 1) \le b - 2 < b = b^{1 - 1 + 1}$, proving both (2.6) and (2.7).
- If $j = 1$ and $b = 2$, then $k_1 = 2$ and $\mathcal{P}_2(2) = \{2, 3\}$ has $|\mathcal{R}| \le 2 = b \le 2^{2 - m_1(n) + 1}$ (since $m_1(n) \in \{1, 2\}$), again proving (2.6) and (2.7).

Assume henceforth that **$j \ge 2$ and $k := k_j \ge 2$**. Then $S_{j-1} \ge S_1 \ge 1$ (with $S_{j-1} \ge 2$ when $b = 2$), $S_j = S_{j-1} + k \ge 3$, and $n = S_{j-1} + m_j(n) \ge S_{j-1} + 1 \ge 2$ (with $n \ge 3$ when $b = 2$). Put
$$
\tau^* := \begin{cases}
1, & \text{if } b \text{ is composite, or } k \ge 3, \text{ or } b \in \{p_1, \dots, p_{j-1}\}, \\
1 + b^{-2}, & \text{if } b \text{ is prime, } k = 2, \text{ and } b \notin \{p_1, \dots, p_{j-1}\}.
\end{cases}
$$
Notice that for every $p \in \mathcal{R}$, $\tau_j(\mathbf{p}_{< j}, p) \le \tau^*$ (when $k \ge 3$ and $b$ is prime, $b \in \mathcal{P}_2(b)$ has already appeared in $\mathbf{p}_{< j}$, so $\tau_j = 1$). By Lemma 2.1(1), every completion of $(\mathbf{p}_{< j}, p)$ satisfies $\mathrm{Tail}_j(\boldsymbol{\sigma}) \in \bigl(\frac{1}{b} b^{-S_j},\, \tau^* b^{-S_j}\bigr)$. Hence if $\pi(U_b(\boldsymbol{\sigma})) \in \pi([u, u + \delta))$ with $\delta \le b^{-n}$, then $x(p) := b^{-S_{j-1}} \frac{b^{k - 1}}{p}$ must satisfy $\pi(x(p)) \in \pi((A, B))$, where
$$
A := u - \alpha_{j-1} - \tau^* b^{-S_j}, \qquad
B := u + b^{-n} - \alpha_{j-1} - \frac{1}{b} b^{-S_j}, \qquad
L := B - A = b^{-n} + \left(\tau^* - \frac{1}{b}\right) b^{-S_j}. \tag{2.9}
$$

**Step 1 (Absence of wraparound splitting on $E_j$ for all $j \ge 2$).** Every $p \in \mathcal{P}_k(b)$ satisfies $b^{k-1} \le p < b^k$, so $x(p)$ lies in the real interval $E_j := \bigl(b^{-(S_{j-1}+1)},\, b^{-S_{j-1}}\bigr]$, whose diameter is $(1 - \frac{1}{b}) b^{-S_{j-1}} \le \frac{b - 1}{b^2} \le \frac{1}{4}$ ($\forall b \ge 2$, $S_{j-1} \ge 1$). Meanwhile:
- For $b \ge 3$: $n \ge 2$ and $S_j \ge 3$ give $L \le 3^{-2} + \frac{7}{9} \cdot 3^{-3} = \frac{34}{243} < \frac{3}{4}$.
- For $b = 2$: $S_{j-1} \ge 2 \implies n \ge 3$ and $S_j \ge 4$, so $L \le 2^{-3} + \frac{3}{4} \cdot 2^{-4} = \frac{11}{64} < \frac{3}{4}$.

If two distinct integer translates $(A + z_1, B + z_1)$ and $(A + z_2, B + z_2)$ ($z_1 \le z_2 - 1$) both intersected $E_j$, points $y_1, y_2 \in E_j$ in them would satisfy $\frac{1}{4} \ge y_2 - y_1 > (A + z_2) - (B + z_1) \ge 1 - L > \frac{1}{4}$, a contradiction. Thus $\pi^{-1}(\pi((A, B))) \cap E_j$ is contained in **one** open interval $(A + z_0, B + z_0)$ of length $L$.

**Step 2 (Exact prime-gap span inside $(A + z_0, B + z_0)$).** If $|\mathrm{Comp}_j| \le 1$, both (2.6) and (2.7) hold trivially (since $m_k \ge 1$ when $\mathrm{Comp}_j \ne \emptyset$ and $B_{\mathrm{comp}}(b, k) \ge 1$). Suppose $|\mathrm{Comp}_j| \ge 2$, and let $p_{\min} < p_{\max}$ be the least and greatest primes in $\mathrm{Comp}_j \subseteq \mathcal{P}_k(b)$. Because $p_{\min} < p_{\max} < b^k$, we have $p_{\min} p_{\max} < b^{2k}$ strictly, so
$$
L \;>\; x(p_{\min}) - x(p_{\max}) = b^{-S_j} \frac{b^{2k - 1}}{p_{\min} p_{\max}} (p_{\max} - p_{\min}) \;>\; b^{-(S_j + 1)} (p_{\max} - p_{\min}),
$$
and multiplying by $b^{S_j + 1}$ gives the **strict** inequality
$$
p_{\max} - p_{\min} \;<\; b^{S_j + 1} L = b^{S_j + 1 - n} + b \tau^* - 1. \tag{2.10}
$$
Also note that for $k \ge 2$: if $b \ge 3$, every prime $p \in \mathcal{P}_k(b)$ satisfies $p \ge b \ge 3$ and is **odd**; if $b = 2$ and $k \ge 3$, every prime $p \in \mathcal{P}_k(2)$ satisfies $p \ge 5$ and is **odd**. Now evaluate (2.10):

- *Completed slots ($1 \le j \le J - 1$, so $n \ge S_j + 1$, $S_j + 1 - n \le 0$, $b^{S_j + 1 - n} \le 1$):*
  - If $b = 2$ and $k = 2$: $|\mathcal{P}_2(2)| = 2 = B_{\mathrm{comp}}(2, 2)$.
  - If $b = 2$ and $k \ge 3$: here $\tau^* = 1$, so (2.10) gives $p_{\max} - p_{\min} < 1 + 2 \cdot 1 - 1 = 2 \implies p_{\max} - p_{\min} \le 1$, impossible for two distinct odd primes $p_{\min} < p_{\max}$! Hence $|\mathrm{Comp}_j| \le 1 = B_{\mathrm{comp}}(2, k)$.
  - If $b \ge 3$ and $k \ge 2$: $\tau^* \le 1 + b^{-2}$ gives $p_{\max} - p_{\min} < 1 + b + \frac{1}{b} - 1 = b + \frac{1}{b}$, and since $p_{\max} - p_{\min} \in \mathbb{Z}$ and $0 < \frac{1}{b} < 1$, **$p_{\max} - p_{\min} \le b$**. Because $p_{\min}$ is odd, the odd integers in $[p_{\min}, p_{\min} + b]$ number $1 + \lfloor b / 2 \rfloor = B_{\mathrm{comp}}(b, k) \le b - 1 < b$. This proves (2.7) and the $j < J$ case of (2.6).
- *Final slot ($j = J$, $n = S_{J-1} + \ell$ with $1 \le \ell \le k$, so $S_J + 1 - n = k - \ell + 1 \ge 1$):*
  - If $b = 2$ and $k = 2$: $|\mathcal{P}_2(2)| = 2 \le 2^{2 - \ell + 1}$.
  - If $k \ge 3$ (any $b \ge 2$): here $\tau^* = 1$, so (2.10) gives $p_{\max} - p_{\min} < b^{k - \ell + 1} + b - 1 \implies p_{\max} - p_{\min} \le b^{k - \ell + 1} + b - 2$. Since $p_{\min}$ is odd, the number of odd integers in $[p_{\min}, p_{\max}]$ is at most $1 + \bigl\lfloor \frac{b^{k - \ell + 1} + b - 2}{2} \bigr\rfloor = \bigl\lfloor \frac{b^{k - \ell + 1} + b}{2} \bigr\rfloor \le b^{k - \ell + 1}$ (as $b \le b^{k - \ell + 1}$ for $k - \ell + 1 \ge 1$).
  - If $b \ge 3$ and $k = 2$: $\tau^* \le 1 + b^{-2}$ gives $p_{\max} - p_{\min} < b^{3 - \ell} + b + \frac{1}{b} - 1 \implies p_{\max} - p_{\min} \le b^{3 - \ell} + b - 1$. Since $p_{\min} \ge 3$ is odd: at $\ell = 2$, $[p_{\min}, p_{\min} + 2b - 1]$ contains exactly $b = b^{2 - 2 + 1}$ odd integers; at $\ell = 1$, $[p_{\min}, p_{\min} + b^2 + b - 1]$ contains $\frac{b^2 + b}{2} < b^2 = b^{2 - 1 + 1}$ odd integers (as $b \ge 3 \implies \frac{b + 1}{2} < b$).

Thus $|\mathrm{Comp}_J| \le \min(|\mathcal{R}|, b^{k_J - \ell + 1})$ in every case, completing (2.6). $\square$

---

### 2.3 Compatible-history counts, falling factorials, and uniform all-cut cylinder probability

#### Theorem 2.3 (Exact falling-factorial cylinder upper bound and quantitative $b^{-n + O_b(n \log \log n / \log n)}$ rate)
*Evidence label: `Paper proof` (resting on Chebyshev's 1852 prime lower bound, or PNT, for the asymptotic error term $E_b(n)$ only; finite falling-factorial bound (2.11) requires no external input and is verified exhaustively against exact small-pool distributions in Check 2 of [`check_prime_order.py`](check_prime_order.py)).*

Fix an integer base $b \ge 2$ and any resolution $n \in \mathbb{Z}_{\ge 1}$. Locate $J = J(n) \ge 1$ with $S_{J-1} < n \le S_J$, let $K := k_J$ be the active length class, let $R := J - M_{K-1} \in \{1, \dots, m_K\}$ be the number of draws taken in class $K$, and let $\ell := n - S_{J-1} \in \{1, \dots, K\}$ be the constrained length in slot $J$ (so $n = \sum_{k=1}^{K-1} k m_k + (R - 1) K + \ell$).

1. **Exact falling-factorial bound across completed classes, partial classes, small pools, and the unfinished block:** For **every** arc $\mathcal{C} \subset \mathbb{T}$ of length $|\mathcal{C}| \le b^{-n}$, the number of compatible length-$J$ histories $\mathcal{H}_J(\mathcal{C}) := \{\mathbf{p}_{\le J} \in \mathcal{H}_J : \exists \boldsymbol{\sigma} \text{ extending } \mathbf{p}_{\le J} \text{ with } \pi(U_b(\boldsymbol{\sigma})) \in \mathcal{C}\}$ divided by $|\mathcal{H}_J| = (m_K)_R \prod_{k = 1}^{K - 1} m_k!$ satisfies
   $$
   \mathbb{P}\bigl(\pi(U_b) \in \mathcal{C}\bigr) \;\le\; \frac{|\mathcal{H}_J(\mathcal{C})|}{|\mathcal{H}_J|}
   \;\le\; \left(\prod_{k = 1}^{K - 1} \frac{\prod_{s = 1}^{m_k} \min(s, b)}{m_k!}\right) \cdot \frac{\left(\prod_{r = 1}^{R - 1} \min(m_K - r + 1,\, b)\right) \min\bigl(m_K - R + 1,\, b^{K - \ell + 1}\bigr)}{(m_K)_R}, \tag{2.11}
   $$
   where $(m)_R := \prod_{r = 1}^{R} (m - r + 1) = \frac{m!}{(m - R)!}$ is the falling factorial (and small classes $m_k \le b$ naturally contribute factor $\frac{m_k!}{m_k!} = 1$).
2. **Elementary falling-factorial inequality:** For all integers $1 \le R \le m$,
   $$
   (m)_R = \binom{m}{R} R! \;\ge\; \left(\frac{m}{R}\right)^R R! \;>\; \left(\frac{m}{e}\right)^R. \tag{2.12}
   $$
3. **Uniform all-cut quantitative exponent:** There exists a constant $C_b > 0$ depending only on $b$ such that for **every** $n \ge 3$ and **every** arc $\mathcal{C} \subset \mathbb{T}$ of length $|\mathcal{C}| \le b^{-n}$ (in particular every base-$b$ length-$n$ cylinder $I_w^{(b)}$),
   $$
   \mathbb{P}\bigl(\pi(U_b) \in \mathcal{C}\bigr) \;\le\; b^{-n + E_b(n)}, \qquad
   E_b(n) \;\le\; C_b \, \frac{n \log \log n}{\log n} = o(n) \qquad (n \to \infty). \tag{2.13}
   $$

*Proof.*
(1) Every $\boldsymbol{\sigma} \in \Omega$ with $\pi(U_b(\boldsymbol{\sigma})) \in \mathcal{C}$ has its length-$J$ prefix $\mathbf{p}_{\le J}(\boldsymbol{\sigma})$ in $\mathcal{H}_J(\mathcal{C})$, and under $\mathbb{P} = \bigotimes_{k \ge 1} \mathrm{Unif}(\mathfrak{S}(\mathcal{P}_k(b)))$ every $\mathbf{p}_{\le J} \in \mathcal{H}_J$ has equal marginal probability $|\mathcal{H}_J|^{-1}$; hence $\mathbb{P}(\pi(U_b) \in \mathcal{C}) \le |\mathcal{H}_J(\mathcal{C})| / |\mathcal{H}_J|$. Define $\mathcal{H}_j(\mathcal{C})$ similarly for $0 \le j \le J$ ($|\mathcal{H}_0(\mathcal{C})| \le 1$). For each $1 \le j \le J$ and each $\mathbf{p}_{< j} \in \mathcal{H}_{j-1}(\mathcal{C})$, the fiber $\{p_j : (\mathbf{p}_{< j}, p_j) \in \mathcal{H}_j(\mathcal{C})\}$ equals $\mathrm{Comp}_j(\mathcal{C}; \mathbf{p}_{< j}, \mathcal{R}_j(\mathbf{p}_{< j}))$, which by Lemma 2.2(1) has cardinality at most the deterministic number $C_j := \min(|\mathcal{R}_j|, b^{k_j - m_j(n) + 1})$. Induction on $j = 0, \dots, J$ gives $|\mathcal{H}_J(\mathcal{C})| \le \prod_{j = 1}^{J} C_j$; grouping $1 \le j \le J$ by length classes $1 \le k \le K - 1$ (where $|\mathcal{R}_j|$ runs from $m_k$ down to $1$ and $m_j(n) = k$) and the active class $K$ ($R$ draws) yields (2.11).

(2) For $0 \le s < R \le m$, $(m - s) R = m R - s R \ge m R - s m = m(R - s)$, so $\binom{m}{R} = \prod_{s = 0}^{R - 1} \frac{m - s}{R - s} \ge (m / R)^R$. Multiplying by $R!$ and using $e^R = \sum_{t = 0}^{\infty} \frac{R^t}{t!} > \frac{R^R}{R!}$ gives (2.12).

(3) By Chebyshev's elementary prime bounds (Chebyshev 1852; or PNT, $m_k \sim \frac{b - 1}{b \log b} \frac{b^k}{k}$), there exist an integer $K_0 = K_0(b) \ge 2$ and a constant $A_b > 1$ such that $m_k \ge \frac{b^{k + 1}}{A_b k}$ for all $k \ge K_0$.
- For small classes $1 \le k < K_0$, each factor in (2.11) is $\le 1 = b^{-k m_k} \cdot b^{k m_k}$, contributing total excess exponent $\le S_{M_{K_0 - 1}} = O_b(1)$.
- For each completed class $K_0 \le k \le K - 1$, bounding $\prod_{s = 1}^{m_k} \min(s, b) \le b^{m_k}$ and $m_k! > (m_k / e)^{m_k}$ gives
  $$
  \frac{\prod_{s = 1}^{m_k} \min(s, b)}{m_k!} \;<\; \left(\frac{e b}{m_k}\right)^{m_k}
  = b^{-k m_k} \left(\frac{e \, b^{k + 1}}{m_k}\right)^{m_k}
  \;\le\; b^{-k m_k} (e A_b k)^{m_k}. \tag{2.14}
  $$
- If $K \ge K_0$, for the partial class $K$ ($1 \le R \le m_K$, $1 \le \ell \le K$), bounding the numerator in (2.11) by $b^{R - 1} \cdot b^{K - \ell + 1} = b^{R + K - \ell}$ and the denominator by $(m_K)_R > (m_K / e)^R$ from (2.12) gives the exact $\ell$-cancelling identity
  $$
  P_{K, R, \ell}^{\mathrm{part}} \;<\; b^{K - \ell} \left(\frac{e b}{m_K}\right)^R
  = b^{-((R - 1) K + \ell)} \left(\frac{e \, b^{K + 1}}{m_K}\right)^R
  \;\le\; b^{-((R - 1) K + \ell)} (e A_b K)^R. \tag{2.15}
  $$

Multiplying over $1 \le k \le K$ (using $\sum_{k=1}^{K-1} k m_k + (R - 1) K + \ell = n$) yields $\mathbb{P}(\pi(U_b) \in \mathcal{C}) \le b^{-n + E_b(n)}$ with
$$
E_b(n) \;\le\; S_{M_{K_0 - 1}} + \sum_{k = K_0}^{K - 1} m_k \log_b(e A_b k) + R \log_b(e A_b K).
$$
For $K \ge K_0 + 1$, we have $n > S_{M_{K-1}} \ge (K - 1) m_{K-1} \gg_b b^K$ (so $K \asymp_b \log_b n$), $m_k \le b^k / k$ for large $k$ gives $\sum_{k = K_0}^{K - 1} m_k \log_b(e A_b k) \ll_b \frac{\log K}{K} b^K \ll_b \frac{\log K}{K} n$, and $n > (R - 1) K$ gives $R \le \frac{n}{K} + 1$, so $R \log_b(e A_b K) \ll_b \frac{\log K}{K} n + \log K \ll_b \frac{n \log \log n}{\log n}$ (including at $R = 1$, where $\log K = O_b(\log \log n)$). Absorbing finitely many $3 \le n \le S_{M_{K_0}}$ into $C_b$ establishes (2.13). $\square$

---

## 3. Radix transfer, almost-sure absolute normality, restricted $\lfloor \sqrt{k} \rfloor$-prefix permutations, and natural order (C3)

### 3.1 Comparable-resolution interval covering and almost-sure absolute normality

For any integer radix $g \ge 2$, word length $m \ge 1$, and word $v = v_1 \cdots v_m \in \Sigma_g^m$, write $\mathrm{val}_g(v) := \sum_{r = 1}^{m} v_r g^{m - r}$ and $I_v^{(g)} := [\mathrm{val}_g(v) g^{-m}, (\mathrm{val}_g(v) + 1) g^{-m}) \subseteq [0, 1)$.

#### Lemma 3.1 (Comparable-resolution radix transfer and exact cylinder-to-word-count identity)
*Evidence label: `Paper proof` ($223{,}364$ cylinder covers across six radix pairs verified in Check 4 of [`check_prime_order.py`](check_prime_order.py)).*

1. **Two-cell comparable-resolution cover:** Let $b, g \in \mathbb{Z}_{\ge 2}$ and $m \in \mathbb{Z}_{\ge 1}$, and put $n := \lfloor m \log_b g \rfloor \in \mathbb{N}$ (characterized in integer powers by $b^n \le g^m < b^{n + 1}$). Every half-open interval $[u, u + g^{-m}) \subseteq [0, 1)$ (in particular every base-$g$ length-$m$ cylinder $I_v^{(g)}$) is covered by **at most $2$** aligned base-$b$ length-$n$ cylinders $[c b^{-n}, (c + 1) b^{-n})$ ($0 \le c < b^n$). Consequently, if every aligned base-$b$ length-$n$ cylinder has $\mu$-measure $\le b^{-n + E(n)}$ for a probability measure $\mu$ on $[0, 1)$ with $E(n) = o(n)$, then every base-$g$ length-$m$ cylinder ($m \ge \lceil \log_g b \rceil$) satisfies
   $$
   \mu\bigl(I_v^{(g)}\bigr) \;\le\; 2 \, b^{-n + E(n)} \;<\; 2 b \cdot g^{-m} \, b^{E(\lfloor m \log_b g \rfloor)} = g^{-m + E_{b, g}(m)}, \qquad
   E_{b, g}(m) := \log_g(2 b) + (\log_g b) E\bigl(\lfloor m \log_b g \rfloor\bigr) = o_{b, g}(m). \tag{3.1}
   $$
2. **Unconditional orbit-count identity (valid for all $x \in \mathbb{R}$, including $g$-adic rationals):** For every real $x \in \mathbb{R}$, every radix $g \ge 2$, every word $w \in \Sigma_g^L$ ($L \ge 1$), and every prefix $M \ge 1$, set $m := M + L - 1$ and let $v \in \Sigma_g^m$ be the unique length-$m$ word with $\{x\} \in I_v^{(g)}$. Then for every $0 \le t < M$, $\{g^t x\} \in I_{v_{t+1} \cdots v_{t+L}}^{(g)}$, and hence
   $$
   M f_M\bigl(x; I_w^{(g)}\bigr) := \#\bigl\{0 \le t < M : \{g^t x\} \in I_w^{(g)}\bigr\} = \nu(v; w) := \#\bigl\{1 \le i \le m - L + 1 : v_i \cdots v_{i+L-1} = w\bigr\}. \tag{3.2}
   $$

*Proof.* (1) At $n = 0$ ($g^m < b$), $[0, 1)$ itself is $1 \le 2$ base-$b$ length-$0$ cylinder. For $n \ge 1$, $b^{-(n+1)} < g^{-m} \le b^{-n}$; putting $c_- := \lfloor b^n u \rfloor$, we have $c_- b^{-n} \le u$ and $(c_- + 2) b^{-n} > (b^n u - 1 + 2) b^{-n} = u + b^{-n} \ge u + g^{-m}$, so $[u, u + g^{-m}) \subseteq [c_- b^{-n}, (c_- + 1) b^{-n}) \cup [(c_- + 1) b^{-n}, \min(1, (c_- + 2) b^{-n}))$, using at most $2$ base-$b$ length-$n$ cylinders. Since $b^{-n} < b \cdot g^{-m}$, (3.1) follows.

(2) $\{x\} \in I_v^{(g)}$ means $\{x\} = \sum_{r = 1}^{m} v_r g^{-r} + \delta$ with $0 \le \delta < g^{-m}$. For $0 \le t \le M - 1$, $m - t \ge L \ge 1$ and $g^t \{x\} = \sum_{r = 1}^{t} v_r g^{t - r} + y_t$, where the first sum is an integer and $0 \le y_t := \sum_{s = 1}^{m - t} v_{t + s} g^{-s} + g^t \delta < \sum_{s = 1}^{m - t} (g - 1) g^{-s} + g^{-(m - t)} = 1$. Hence $\{g^t x\} = \{g^t \{x\}\} = y_t$, and $0 \le y_t - \mathrm{val}_g(v_{t+1}\cdots v_{t+L}) g^{-L} = \sum_{s = L + 1}^{m - t} v_{t + s} g^{-s} + g^t \delta < g^{-L}$, placing $\{g^t x\} \in I_{v_{t+1}\cdots v_{t+L}}^{(g)}$. Summing over $i = t + 1 \in \{1, \dots, M\} = \{1, \dots, m - L + 1\}$ gives (3.2). $\square$

#### Theorem 3.2 (General $b^{-n + o(n)}$ absolute-normality criterion and almost-sure absolute normality of $U_b$)
*Evidence label: `Paper proof`.*

1. **General criterion:** Let $X$ be any real random variable on a probability space $(\tilde{\Omega}, \tilde{\mathbb{P}})$ such that $\max_{w \in \Sigma_b^n} \tilde{\mathbb{P}}(\{X\} \in I_w^{(b)}) \le b^{-n + E(n)}$ with $E(n) = o(n)$ as $n \to \infty$. Then $\tilde{\mathbb{P}}$-almost surely, **$X$ is absolutely normal** (normal in **every** integer base $g \ge 2$ simultaneously).
2. **Full intra-class permutations:** For every integer construction base $b \ge 2$, under $\mathbb{P} = \bigotimes_{k \ge 1} \mathrm{Unif}(\mathfrak{S}(\mathcal{P}_k(b)))$, the random continuing-reciprocal real $U_b(\boldsymbol{\sigma})$ is **almost surely absolutely normal** (with transferred base-$g$ cylinder exponent $E_{b, g}(m) = O_{b, g}\!\left(\frac{m \log \log m}{\log m}\right)$).

*Proof.* (1) First note that for any fixed $x_0 \in [0, 1)$, $\tilde{\mathbb{P}}(\{X\} = x_0) \le \inf_{n \ge 1} b^{-n + E(n)} = 0$; since $\mathbb{Q} \cap [0, 1)$ is countable, $\tilde{\mathbb{P}}(X \in \mathbb{Q}) = 0$. Outside the null event $\{X \in \mathbb{Q}\}$, $X$ is irrational and therefore cannot be a $g$-adic rational in any base $g \ge 2$, so its canonical base-$g$ word frequencies $f_M(X; w)$ coincide identically with the half-open cylinder frequencies $f_M(X; I_w^{(g)})$ ([Phase 79 Lemma 1.1](../../phase79/Tails/README.md#lemma-11-unconditional-alignment-of-0-based-orbit-hits-and-1-based-canonical-digits)).

Fix any triple $(g, L, q) \in \mathbb{Z}_{\ge 2} \times \mathbb{Z}_{\ge 1} \times \mathbb{Z}_{\ge 1}$ and put $\varepsilon := 1/q > 0$. For every prefix $M \ge \max(L + 1, \lceil 2 L / \varepsilon \rceil)$, set $m := M + L - 1$ (so $m \le 2 M$ and $|m g^{-L} - M g^{-L}| = (L - 1) g^{-L} < L \le \frac{\varepsilon}{2} M$). By Lemma 3.1(2), if $|f_M(X; I_w^{(g)}) - g^{-L}| > \varepsilon$ for some $w \in \Sigma_g^L$, then the unique $v \in \Sigma_g^m$ with $\{X\} \in I_v^{(g)}$ satisfies $|\nu(v; w) - m g^{-L}| > \varepsilon M - (L - 1) g^{-L} \ge \frac{\varepsilon}{2} M \ge \frac{\varepsilon}{4} m$, i.e., $v \in \mathcal{A}_g(m; \varepsilon / 4, L) := \{v \in \Sigma_g^m : \exists w \in \Sigma_g^L,\ |\nu(v; w) - m g^{-L}| > (\varepsilon/4) m\}$.

Partitioning the $m - L + 1$ overlapping starts into $L$ residue classes modulo $L$ (each a sum of $m_r \le m / L$ independent $\mathrm{Bernoulli}(g^{-L})$ trials under uniform measure on $\Sigma_g^m$) and applying Hoeffding's inequality $\mathbb{E}[e^{\lambda(Y - p)}] \le e^{\lambda^2 / 8}$ (Hoeffding 1963, §4, Lemma 1; proved inline in [Phase 78 Lemma 2.2](../../phase78/Primes/README.md#lemma-22-explicit-overlapping-atypical-string-count-on-sigma_bk)) gives, for all $m \ge \max(2 L - 1, \lceil 8(L - 1)/(\varepsilon g^L) \rceil)$,
$$
\#\mathcal{A}_g(m; \varepsilon / 4, L) \;\le\; 2 L g^L \exp\!\left(-\frac{(\varepsilon / 4)^2}{2 L} m\right) g^m
= 2 L g^L \, g^{(1 - c_{g, L, q}) m}, \qquad c_{g, L, q} := \frac{1}{32 q^2 L \log g} > 0.
$$
By Lemma 3.1(1), there exists $M_0 = M_0(b, g, L, q)$ such that for all $M \ge M_0$ ($m = M + L - 1$), $E_{b, g}(m) \le \frac{1}{2} c_{g, L, q} m$. Union-bounding over $v \in \mathcal{A}_g(m; \varepsilon/4, L)$ yields for all $M \ge M_0$:
$$
\tilde{\mathbb{P}}\Bigl(\exists w \in \Sigma_g^L : \bigl|f_M(X; I_w^{(g)}) - g^{-L}\bigr| > \frac{1}{q}\Bigr)
\;\le\; \#\mathcal{A}_g(m; \varepsilon / 4, L) \cdot g^{-m + E_{b, g}(m)}
\;\le\; 2 L g^L \, g^{-\frac{1}{2} c_{g, L, q} (M + L - 1)}. \tag{3.3}
$$
Since $g^{-\frac{1}{2} c_{g, L, q}} = \exp(-\frac{1}{64 q^2 L}) < 1$, the series $\sum_{M = 1}^{\infty} \tilde{\mathbb{P}}(\exists w \in \Sigma_g^L : |f_M(X; I_w^{(g)}) - g^{-L}| > 1/q) < \infty$ converges. By the **First Borel–Cantelli Lemma**, the event $\tilde{\Omega}_{g, L, q} := \{\lim_{M \to \infty} \max_{w \in \Sigma_g^L} |f_M(X; I_w^{(g)}) - g^{-L}| \le 1/q\}$ has $\tilde{\mathbb{P}}(\tilde{\Omega}_{g, L, q}) = 1$. Intersecting over the **countable** set of all $(g, L, q) \in \mathbb{Z}_{\ge 2} \times \mathbb{Z}_{\ge 1} \times \mathbb{Z}_{\ge 1}$ and $\tilde{\Omega} \setminus \{X \in \mathbb{Q}\}$ gives $\tilde{\mathbb{P}}(\tilde{\Omega}_{\mathrm{abs}}) = 1$, where on $\tilde{\Omega}_{\mathrm{abs}}$ the **same** real $X$ is normal in every integer base $g \ge 2$.

(2) Immediate from Theorem 2.3(3) and (1). $\square$

---

### 3.2 Restricted permutations sharing $\lfloor \sqrt{k} \rfloor$ leading base-$b$ digits: two-sided entropy loss and preserved absolute normality

Now specify the restricted leading-digit permutation model cleanly. For each length class $k \ge 1$, put
$$
s_k := \lfloor \sqrt{k} \rfloor \in \{1, 2, \dots, k\}, \qquad
\mathcal{U}_k(b) := \bigl[b^{s_k - 1},\, b^{s_k}\bigr) \cap \mathbb{Z}, \qquad
Q_k := \bigl|\mathcal{U}_k(b)\bigr| = (b - 1) b^{s_k - 1} < b^{s_k} \le b^{\sqrt{k}}.
$$
Partition $\mathcal{P}_k(b)$ according to the first $s_k$ base-$b$ digits $u_k(p) := \lfloor p \, b^{-(k - s_k)} \rfloor \in \mathcal{U}_k(b)$:
$$
\mathcal{P}_k(b) = \bigsqcup_{u \in \mathcal{U}_k(b)} \mathcal{P}_{k, u}(b), \qquad
\mathcal{P}_{k, u}(b) := \mathcal{P}_k(b) \cap \bigl[u \, b^{k - s_k},\; (u + 1) b^{k - s_k}\bigr), \qquad
m_{k, u} := \bigl|\mathcal{P}_{k, u}(b)\bigr|.
$$
Fix **any** deterministic ordering $\prec_k$ of the prefix buckets $\mathcal{U}_k(b)$ for each $k \ge 1$ (canonically, increasing numerical order $b^{s_k - 1} < \cdots < b^{s_k} - 1$), and draw independent uniform permutations $\sigma_{k, u} \in \mathfrak{S}(\mathcal{P}_{k, u}(b))$ within each bucket (empty buckets $m_{k, u} = 0$ have $0! = 1$ empty tuple; singleton buckets $m_{k, u} = 1$ have $1! = 1$ deterministic prime), concatenating buckets in order $\prec_k$ and classes in increasing $k = 1, 2, \dots$. Denote this product probability space by $(\Omega_{\mathrm{rest}}, \mathbb{P}_{\mathrm{rest}})$.

*(Note that empty and singleton buckets genuinely occur: as certified in Check 4 of [`check_prime_order.py`](check_prime_order.py), at $(b, k) = (2, 4)$ where $s_4 = 2$, both buckets $[8, 12) \cap \mathbb{P} = \{11\}$ and $[12, 16) \cap \mathbb{P} = \{13\}$ are **singletons**, losing the entire $1$ bit of $\log_2(2!)$; at $(b, k) = (7, 1)$ where $s_1 = 1$, three buckets $u \in \{1, 4, 6\}$ are **empty** and three $u \in \{2, 3, 5\}$ are **singletons**.)*

#### Theorem 3.3 (Unconditional two-sided entropy loss and almost-sure absolute normality under $\lfloor \sqrt{k} \rfloor$-prefix permutations)
*Evidence label: `Paper proof` (resting only on Chebyshev's 1852 prime lower bound or PNT for $m_k \gg_b b^k / k$, with **zero** short-interval prime assumptions on individual buckets $\mathcal{P}_{k, u}(b)$; verified across $42$ $(b, k)$ partitions and $30{,}130$ partial cuts in Check 4 of [`check_prime_order.py`](check_prime_order.py)).*

Fix an integer construction base $b \ge 2$, and define the base-$b$ permutation entropy loss of class $k \ge 1$ by
$$
\Delta H_b(k) := \log_b(m_k!) - \sum_{u \in \mathcal{U}_k(b)} \log_b(m_{k, u}!) = \log_b\!\left(\frac{m_k!}{\prod_{u \in \mathcal{U}_k(b)} m_{k, u}!}\right).
$$
1. **Exact all-$k$ upper bound and asymptotic two-sided entropy loss (including empty, singleton, and sparse buckets):** For **every** $k \ge 1$ (regardless of how many buckets $\mathcal{P}_{k, u}(b)$ are empty, singletons, or sparse),
   $$
   0 \;\le\; \Delta H_b(k) \;\le\; m_k \log_b Q_k = m_k \Bigl(\lfloor \sqrt{k} \rfloor - 1 + \log_b(b - 1)\Bigr) \;<\; m_k \lfloor \sqrt{k} \rfloor, \tag{3.4}
   $$
   and as $k \to \infty$,
   $$
   m_k \Bigl(\lfloor \sqrt{k} \rfloor - \log_b k - O_b(1)\Bigr) \;\le\; \Delta H_b(k) \;<\; m_k \lfloor \sqrt{k} \rfloor, \qquad
   \lim_{k \to \infty} \frac{\Delta H_b(k)}{m_k \sqrt{k}} = 1, \qquad
   \frac{\Delta H_b(k)}{k \, m_k} \sim \frac{1}{\sqrt{k}} \to 0. \tag{3.5}
   $$
2. **All-cut uniform cylinder bound and almost-sure absolute normality under $\mathbb{P}_{\mathrm{rest}}$:** There exists a constant $C_b' > 0$ depending only on $b$ such that for **every** cut $n \ge 3$ and **every** arc $\mathcal{C} \subset \mathbb{T}$ of length $|\mathcal{C}| \le b^{-n}$,
   $$
   \mathbb{P}_{\mathrm{rest}}\bigl(\pi(U_b) \in \mathcal{C}\bigr) \;\le\; b^{-n + E_b^{\mathrm{rest}}(n)}, \qquad
   E_b^{\mathrm{rest}}(n) \;\le\; C_b' \, \frac{n}{\sqrt{\log n}} = o(n). \tag{3.6}
   $$
   Consequently, by Theorem 3.2(1), **$U_b(\boldsymbol{\sigma})$ is $\mathbb{P}_{\mathrm{rest}}$-almost surely absolutely normal** (normal in every integer base $g \ge 2$).
3. **General prefix-length dichotomy ($s_k = o(k)$ vs. linear $s_k = \lfloor \theta k \rfloor$):** The same proof establishes $\mathbb{P}_{\mathrm{rest}}$-almost-sure absolute normality for **any** prefix schedule $1 \le s_k \le k$ satisfying $s_k = o(k)$ (with $E_b^{\mathrm{rest}}(n) = O_b\bigl(n \cdot \max_{k \approx \log_b n}(s_k + \log k)/k\bigr) = o(n)$). Conversely, for any **linear** prefix schedule $s_k = \lfloor \theta k \rfloor$ with fixed $\theta \in (0, 1]$, $\Delta H_b(k) \ge (\theta k - \log_b k - O_b(1)) m_k = (\theta - o(1)) k m_k$ consumes a positive proportion $\theta$ of the class digit length $k m_k$, degrading the cylinder bound to $b^{-(1 - \theta) n + o(n)}$ (at $\theta = 1$, $s_k = k$, every bucket has $m_{k, u} \in \{0, 1\}$, $\Delta H_b(k) = \log_b(m_k!)$, and $\mathbb{P}_{\mathrm{rest}}$ collapses to the deterministic point mass on natural prime order $U_b^{\mathrm{nat}}$).

*Proof.*
(1) *Upper bound (multinomial sum identity):* Because $\sum_{u \in \mathcal{U}_k(b)} m_{k, u} = m_k$ with $m_{k, u} \in \mathbb{N}$, the single multinomial coefficient $\frac{m_k!}{\prod_{u \in \mathcal{U}_k(b)} m_{k, u}!}$ is one nonnegative summand in the polynomial expansion
$$
\frac{m_k!}{\prod_{u \in \mathcal{U}_k(b)} m_{k, u}!} \;\le\; \sum_{\substack{(c_u)_{u \in \mathcal{U}_k(b)} \in \mathbb{N}^{Q_k} \\ \sum_u c_u = m_k}} \frac{m_k!}{\prod_{u \in \mathcal{U}_k(b)} c_u!} = \left(\sum_{u \in \mathcal{U}_k(b)} 1\right)^{m_k} = Q_k^{m_k}. \tag{3.7}
$$
Since $Q_k = (b - 1) b^{s_k - 1} < b^{s_k}$, taking $\log_b$ yields (3.4) for every $k \ge 1$.

*Matching lower bound:* Every bucket $\mathcal{P}_{k, u}(b)$ is a subset of the integer interval $[u b^{k - s_k}, (u + 1) b^{k - s_k}) \cap \mathbb{Z}$, which contains **at most $b^{k - s_k}$ integers**; hence $0 \le m_{k, u} \le b^{k - s_k}$ for every $u \in \mathcal{U}_k(b)$. Therefore $m_{k, u}! \le m_{k, u}^{m_{k, u}} \le b^{(k - s_k) m_{k, u}}$ (valid also at $m_{k, u} = 0$ where $0! = 1 = b^0$), and multiplying over $u \in \mathcal{U}_k(b)$ gives $\prod_u m_{k, u}! \le b^{(k - s_k) m_k}$, i.e., $\sum_u \log_b(m_{k, u}!) \le (k - s_k) m_k$. Meanwhile, $m_k! > (m_k / e)^{m_k}$ and $m_k \ge \frac{b^{k + 1}}{A_b k}$ ($k \ge K_0(b)$) give $\log_b(m_k!) \ge m_k(k + 1 - \log_b k - \log_b(e A_b))$. Subtracting gives $\Delta H_b(k) \ge m_k(s_k - \log_b k - O_b(1))$, proving (3.5).

(2) Regard $\Omega_{\mathrm{rest}} \subseteq \Omega$ as a subset of valid intra-class permutations. At each slot $1 \le j \le J(n)$ (lying in some bucket $(k, u)$ at intra-bucket draw $r \in \{1, \dots, m_{k, u}\}$), conditioning on $\mathbf{p}_{< j}$ under $\mathbb{P}_{\mathrm{rest}}$ makes $p_j$ uniform on the remaining intra-bucket pool $\mathcal{R}_j^{\mathrm{rest}} \subseteq \mathcal{P}_{k, u}(b) \subseteq \mathcal{P}_k(b)$ of size $m_{k, u} - r + 1$. Applying Lemma 2.2(1) to $\mathcal{R} = \mathcal{R}_j^{\mathrm{rest}}$ gives $\le \min(m_{k, u} - r + 1, b) \le b$ compatible choices at every completed slot $1 \le j \le J - 1$, and $\le \min(m_{K, u_*} - R_* + 1, b^{K - \ell + 1}) \le b^{K - \ell + 1}$ compatible choices at the final slot $j = J$ (lying in active bucket $u_* \in \mathcal{U}_K(b)$ at intra-bucket draw $R_* \in \{1, \dots, m_{K, u_*}\}$, with $\ell = n - S_{J-1} \in \{1, \dots, K\}$).
- *Completed classes $K_0 \le k \le K - 1$:* Using (3.7), $Q_k < b^{\sqrt{k}}$, and $m_k! > (m_k / e)^{m_k}$:
  $$
  \prod_{u \in \mathcal{U}_k(b)} \frac{\prod_{s = 1}^{m_{k, u}} \min(s, b)}{m_{k, u}!}
  \;\le\; \frac{b^{m_k}}{\prod_{u \in \mathcal{U}_k(b)} m_{k, u}!}
  \;\le\; \frac{(b \, Q_k)^{m_k}}{m_k!}
  \;<\; b^{-k m_k} \left(\frac{e \, b^{k + 1} Q_k}{m_k}\right)^{m_k}
  \;\le\; b^{-k m_k} \bigl(e A_b k \, b^{\sqrt{k}}\bigr)^{m_k}, \tag{3.8}
  $$
  where empty ($0! = 1$) and singleton ($1! = 1$) buckets require no separate case split because $\min(1, b) / 1! \le b^1 / 1!$ and $1 = b^0 / 0!$ hold identically.
- *Partial final class $K$ ($R = J - M_{K-1} \in \{1, \dots, m_K\}$):* Set $r_u := m_{K, u}$ for $u \prec_K u_*$, $r_{u_*} := R_*$, and $r_u := 0$ for $u_* \prec_K u$. Then $r_u \in \mathbb{N}$ and $\sum_{u \in \mathcal{U}_K(b)} r_u = R$. Because $(m_{K, u_*})_{R_*} = \binom{m_{K, u_*}}{R_*} R_*! \ge R_*! = r_{u_*}!$, the class-$K$ survival factor satisfies, by the same multinomial identity $\frac{R!}{\prod_u r_u!} \le Q_K^R$ and $R! > (R / e)^R$:
  $$
  P_{K, R, \ell}^{\mathrm{rest, part}} \;\le\; \frac{b^{R - 1} \cdot b^{K - \ell + 1}}{\bigl(\prod_{u \prec_K u_*} m_{K, u}!\bigr) (m_{K, u_*})_{R_*}}
  \;\le\; b^{K - \ell} \frac{b^R}{\prod_{u \in \mathcal{U}_K(b)} r_u!}
  \;\le\; b^{K - \ell} \frac{(b \, Q_K)^R}{R!}
  \;<\; b^{-((R - 1) K + \ell)} \left(\frac{A_K^*}{R}\right)^R, \tag{3.9}
  $$
  where $A_K^* := e \, b^{K + 1} Q_K$. To bound $R \log_b(A_K^* / R)$ uniformly over **all** $1 \le R \le m_K$ for $K \ge 2$, split at $R_0 := b^K / K^2$:
  - Note $\frac{A_K^*}{R_0} = e b K^2 Q_K < e b K^2 b^{\sqrt{K}}$, so $\log_b(A_K^* / R_0) \le \sqrt{K} + 2 \log_b K + \log_b(e b) = O_b(\sqrt{K})$, and for all $0 < R \le R_0$ we have $\frac{A_K^*}{e R} \ge \frac{A_K^*}{e R_0} = b K^2 Q_K \ge 8 > 1$, making $R \mapsto R \log_b(A_K^* / R)$ strictly increasing on $(0, R_0]$.
  - Hence if $1 \le R \le R_0$, $R \log_b(A_K^* / R) \le R_0 \log_b(A_K^* / R_0) \ll_b \frac{b^K}{K^{3/2}} \ll_b \frac{n}{K^{3/2}}$; if $R_0 < R \le m_K$, then $\frac{A_K^*}{R} < \frac{A_K^*}{R_0} = e b K^2 Q_K$ while $R \le \frac{n}{K} + 1 \le \frac{2 n}{K}$, giving $R \log_b(A_K^* / R) \ll_b \frac{n}{\sqrt{K}}$.

Summing $\sum_{k = K_0}^{K - 1} m_k(\sqrt{k} + \log_b(e A_b k)) \ll_b \frac{b^K}{\sqrt{K}} \ll_b \frac{n}{\sqrt{K}}$ with the class-$K$ error and $K \asymp_b \log_b n$ yields (3.6). Clause (3) follows identically upon replacing $\lfloor \sqrt{k} \rfloor$ by $s_k$. $\square$

---

### 3.3 Increasing (natural) prime order: deterministic incoming offset and moving-offset negative control

Keep the deterministic increasing prime order $2 = p_1 < p_2 < p_3 < \cdots$ ($U_b^{\mathrm{nat}} := \sum_{j = 1}^{\infty} b^{-S_{j-1}} \frac{b^{k_j - 1}}{p_j}$) strictly separate from the random ensembles $\mathbb{P}$ and $\mathbb{P}_{\mathrm{rest}}$.

#### Proposition 3.4 (Deterministic incoming fractional offset in $U_b^{\mathrm{nat}}$ and adversarial moving-offset collapse control)
*Evidence label: `Paper proof` for (1)–(3) ($75$ slots and certified prefix divergences checked in Check 5 of [`check_prime_order.py`](check_prime_order.py)); normality of $U_b^{\mathrm{nat}}$ in any integer base $g \ge 2$ remains `Open`.*

1. **Exact incoming fractional-offset representation:** In natural prime order $p_1 < p_2 < \cdots$, scaling $U_b^{\mathrm{nat}}$ to the start $S_{j-1}$ of slot $j \ge 1$ yields
   $$
   \bigl\{b^{S_{j-1}} U_b^{\mathrm{nat}}\bigr\} = \left\{\Phi_{j-1}(p_1, \dots, p_{j-1}) + \frac{b^{k_j - 1}}{p_j} + b^{S_{j-1}} \mathrm{Tail}_j^{\mathrm{nat}}\right\}, \tag{3.10}
   $$
   where $b^{S_{j-1}} \mathrm{Tail}_j^{\mathrm{nat}} \in \bigl(b^{-(k_j + 1)}, (1 + b^{-2}) b^{-k_j}\bigr)$ and the incoming fractional offset is the deterministic finite modular prime sum
   $$
   \Phi_{j-1}(p_1, \dots, p_{j-1}) := \bigl\{b^{S_{j-1}} \alpha_{j-1}\bigr\}
   = \left\{\sum_{i = 1}^{j - 1} \frac{b^{S_{j-1} - S_{i-1} + k_i - 1} \bmod p_i}{p_i}\right\} \in [0, 1). \tag{3.11}
   $$
   *(Concrete carry divergences from $C_b^{\mathrm{rec}}$: at $b = 3$, $\frac{1}{2} + \frac{1}{3} = \frac{5}{6} > \frac{2}{3}$ already changes ternary place $1$ from $d_1(C_3^{\mathrm{rec}}) = 1$ to $d_1(U_3^{\mathrm{nat}}) = 2$; at $b = 10$, place $3$ changes from $2$ to $5$; at $b = 2$, $\{U_2^{\mathrm{nat}}\}$ diverges from $C_2^{\mathrm{rec}}$ at binary place $4$.)*
2. **Decisive negative control (why uniform fixed-offset preimage bounds fail when offsets move deterministically with $j$):** Although for every **fixed** offset $\Phi \in [0, 1)$ at most $b$ primes $p \in \mathcal{P}_k(b)$ map $\Phi + \frac{b^{k-1}}{p} + \eta \bmod 1$ into $[0, b^{-(k-1)})$, if the offset is allowed to vary deterministically with $j$ as $\tilde{\Phi}_{j-1} := \bigl\{-\frac{b^{k_j - 1}}{p_j}\bigr\} \in [0, 1)$, then at **every** slot $j$ with $k_j \ge 2$:
   $$
   \tilde{\Phi}_{j-1} + \frac{b^{k_j - 1}}{p_j} = 1 \equiv 0 \pmod 1, \qquad
   0 \;<\; b^{S_{j-1}} \mathrm{Tail}_j^{\mathrm{nat}} \;<\; \left(1 + \frac{1}{b^2}\right) b^{-k_j} \;\le\; \frac{5}{4} b^{-k_j} \;<\; b^{-(k_j - 1)}, \tag{3.12}
   $$
   forcing at least $k_j - 1$ consecutive base-$b$ zeros in every slot $j$ ($k_j \ge 2$) and collapsing the asymptotic digit-$0$ frequency to $1 \ne 1/b$.
3. **Exact concentration / counting step that fails for $U_b^{\mathrm{nat}}$ (first remaining gap):** Under $\mathbb{P}$ (and $\mathbb{P}_{\mathrm{rest}}$), conditioning on $\mathbf{p}_{< j}$ freezes $\Phi_{j-1}$ while $p_j$ still ranges uniformly over a pool of size $\ge m_{k_j, u} - r + 1$ on which $p \mapsto \Phi_{j-1} + \frac{b^{k_j - 1}}{p} \bmod 1$ has bounded preimage multiplicity $\le b$. In natural prime order, each slot $j$ evaluates a **single** pair $(\Phi_{j-1}, p_j)$ at a moving offset $\Phi_{j-1}$; proving even base-$b$ normality of $U_b^{\mathrm{nat}}$ requires ruling out correlation between $\Phi_{j-1}$ in (3.11) and $\frac{b^{k_j - 1}}{p_j} \bmod 1$ (e.g., via nontrivial Weyl exponential-sum bounds on $\sum_{j \le J} e\bigl(h(\Phi_{j-1} + b^{k_j - 1}/p_j)\bigr)$), leaving $U_b^{\mathrm{nat}}$ **`Open`**.

*Proof.* In (1), for each $1 \le i \le j - 1$, $S_{j-1} - S_{i-1} + k_i - 1 = (S_{j-1} - S_i) + 2 k_i - 1 \ge 1$, so Euclidean division of $b^{S_{j-1} - S_{i-1} + k_i - 1}$ by $p_i$ drops the integer quotient modulo $1$ and leaves (3.11). In (2), for $k_j \ge 2$ and $p_j \ne b$, $0 < \frac{b^{k_j - 1}}{p_j} < 1 \implies \tilde{\Phi}_{j-1} = 1 - \frac{b^{k_j - 1}}{p_j}$ (while at $p_j = b$, $\frac{b}{b} = 1$ and $\tilde{\Phi}_{j-1} = 0$, still congruent to $0 \pmod 1$), and $1 + b^{-2} \le \frac{5}{4} < 2 \le b$ gives $(1 + b^{-2}) b^{-k_j} < b^{-(k_j - 1)}$. Statement (3) records the exact scope boundary. $\square$

---

## 4. Full-length binary uncovered proportion, consecutive prime-gap excess, and literature audit (C4)

Return now to the fixed-index logarithm placement of [Phase 78](../../phase78/Primes/README.md) ([`GF-591`](../../../docs/results.md#gf-591)) and [Phase 79](../../phase79/Tails/README.md) ([`GF-593`](../../../docs/results.md#gf-593)):
$$
P_b = \sum_{p \in \mathbb{P}} \frac{1}{p \, b^p} = T_b + R_b, \qquad
T_b = \sum_{p \in \mathbb{P}} B_b(p) \, b^{-(p + 2 k_b(p) - 1)}, \qquad
\widetilde{I}_b(p) := \bigl[p + k_b(p) - 1,\; p + 2 k_b(p) - 1\bigr] \cap \mathbb{Z},
$$
with extended occupied union $\widetilde{U}_N(b) := \bigcup_{p \in \mathbb{P}} \bigl(\widetilde{I}_b(p) \cap \{1, \dots, N\}\bigr)$, uncovered site set $G_N(b) := \{1, \dots, N\} \setminus \widetilde{U}_N(b)$, and true uncovered lower density $\underline{\delta}_b^{\mathrm{uncov}} := \liminf_{N \to \infty} |G_N(b)| / N$. *(Remark on $p_1 = 2$ in binary: since $B_2(2) = 0$, one may also consider the odd-prime union $\widetilde{U}_N^{\mathrm{odd}}(2) := \bigcup_{p \ge 3} (\widetilde{I}_2(p) \cap \{1, \dots, N\})$; because $\widetilde{I}_2(2) = [3, 5]$ and $\widetilde{I}_2(3) = [4, 6]$ share $[4, 5]$ while $\min_{p \ge 5} \widetilde{I}_2(p) = 7$, we have $\widetilde{U}_N(2) \setminus \widetilde{U}_N^{\mathrm{odd}}(2) = \{3\} \cap \{1, \dots, N\}$, so $|G_N^{\mathrm{odd}}(2)| = |G_N(2)| + \mathbf{1}_{N \ge 3}$ differs by at most $1$ site and has identical asymptotic density.)*

### 4.1 Exact all-$N$ consecutive-gap excess identity, neighboring length changes, and final gap

#### Theorem 4.1 (Exact all-$N$ uncovered site formula via positive prime-gap excess above extended block length)
*Evidence label: `Paper proof` (finite identity (4.1) and bounds (4.2)–(4.3) use zero external inputs and are verified for every $1 \le N \le 5{,}000$ across $b \in \{2, 3, 4, 10\}$ in Check 6 of [`check_prime_order.py`](check_prime_order.py); asymptotic equivalence (4.4) uses $p_{\pi(N)+1} - p_{\pi(N)} = o(N)$ from PNT).*

Let $2 = p_1 < p_2 < p_3 < \cdots$ be the increasing enumeration of $\mathbb{P}$, and for each $m \ge 1$ put $k_m := k_b(p_m)$, $\ell_m := p_m + k_m - 1$, and $e_m := p_m + 2 k_m - 1$, so $\widetilde{I}_b(p_m) = [\ell_m, e_m] \cap \mathbb{Z}$ has extended length $|\widetilde{I}_b(p_m)| = k_m + 1$.

1. **Exact all-$N$ identity (with neighboring length jumps and final gap):** Both endpoint sequences $\ell_1 < \ell_2 < \cdots$ and $e_1 < e_2 < \cdots$ are strictly increasing. For $1 \le N < \ell_1 = k_b(2) + 1$, $|G_N(b)| = N$. For **every** integer $N \ge \ell_1 = k_b(2) + 1$, let $M = M_b(N) := \max\{m \ge 1 : \ell_m \le N\}$; then
   $$
   |G_N(b)| = N - |\widetilde{U}_N(b)|
   = k_b(2) + \sum_{m = 1}^{M - 1} \Bigl((p_{m+1} - p_m) - (k_m + 1) + (k_{m+1} - k_m)\Bigr)_+ + \bigl(N - p_M - 2 k_M + 1\bigr)_+. \tag{4.1}
   $$
2. **Telescoping bound on neighboring digit-length changes:** Separating the pure extended-block excess $((p_{m+1} - p_m) - (k_m + 1))_+$ from the length-change term $\Delta_b^{\mathrm{len}}(M) := \sum_{m = 1}^{M - 1} \bigl[((p_{m+1} - p_m) - (k_m + 1) + (k_{m+1} - k_m))_+ - ((p_{m+1} - p_m) - (k_m + 1))_+\bigr]$ yields, for every $N \ge k_b(2) + 1$,
   $$
   0 \;\le\; \Delta_b^{\mathrm{len}}\bigl(M_b(N)\bigr) \;\le\; k_b(p_M) - k_b(2) \;\le\; \lfloor \log_b N \rfloor. \tag{4.2}
   $$
3. **Completed-gap plus clipped-last-gap sandwich (without locating $M_b(N)$):** Put $E_b^{\mathrm{comp}}(N) := \sum_{p_{m+1} \le N} ((p_{m+1} - p_m) - (k_m + 1))_+$. For every $N \ge k_b(2) + 1$,
   $$
   \Bigl|\, |G_N(b)| - \Bigl[E_b^{\mathrm{comp}}(N) + \bigl(N - p_{\pi(N)} - 2 k_b(p_{\pi(N)}) + 1\bigr)_+\Bigr] \Bigr| \;\le\; 2 k_b(N) + 2. \tag{4.3}
   $$
4. **Asymptotic binary uncovered proportion:** Specializing to $b = 2$ ($k_2(2) + 1 = 3$ is $\ell_1$, initial prefix $|[1, 2]| = 2$),
   $$
   \underline{\delta}_2^{\mathrm{uncov}} = \liminf_{N \to \infty} \frac{|G_N(2)|}{N}
   = \liminf_{X \to \infty} \frac{1}{X} \sum_{p_m \le X} \Bigl((p_{m+1} - p_m) - \bigl(k_2(p_m) + 1\bigr)\Bigr)_+
   = \liminf_{X \to \infty} \frac{1}{X} \sum_{p_{m+1} \le X} \Bigl((p_{m+1} - p_m) - \bigl(k_2(p_m) + 1\bigr)\Bigr)_+. \tag{4.4}
   $$

*Proof.*
(1) Since $p_m < p_{m+1}$ and $1 \le k_m \le k_{m+1}$, we have $\ell_m < \ell_{m+1}$ and $e_m < e_{m+1}$ strictly for all $m \ge 1$. For $N \ge \ell_1$, an interval $[\ell_m, e_m]$ meets $\{1, \dots, N\}$ iff $\ell_m \le N$, i.e., iff $1 \le m \le M = M_b(N)$. Because $e_1 < e_2 < \cdots < e_M$, we have $\max_{1 \le r \le m} e_r = e_m$ for every $1 \le m \le M$: no interval $[\ell_r, e_r]$ with $r \le m$ extends past $e_m$, and no interval $[\ell_r, e_r]$ with $r \ge m + 1$ starts before $\ell_{m+1}$. Partitioning $\{1, \dots, N\} \setminus \bigcup_{m = 1}^{M} [\ell_m, e_m]$ at the milestones $\ell_1 < \ell_2 < \cdots < \ell_M \le N < \ell_{M+1}$ therefore decomposes $G_N(b)$ disjointly into:
- $[1, \ell_1 - 1]$, of exact cardinality $\ell_1 - 1 = (2 + k_b(2) - 1) - 1 = k_b(2)$ ($= 2$ at $b = 2$ and $1$ for all $b \ge 3$);
- For each $1 \le m \le M - 1$, $[\ell_m, \ell_{m+1} - 1] \setminus [\ell_m, e_m] = [e_m + 1, \ell_{m+1} - 1] \cap \mathbb{Z} \subseteq [1, N]$, of exact cardinality $(\ell_{m+1} - 1 - e_m)_+ = ((p_{m+1} - p_m) - (k_m + 1) + (k_{m+1} - k_m))_+$;
- $[\ell_M, N] \setminus [\ell_M, e_M] = [e_M + 1, N] \cap \mathbb{Z}$, of exact cardinality $(N - e_M)_+ = (N - p_M - 2 k_M + 1)_+$.

Summing these $M + 1$ disjoint pieces yields (4.1).

(2) Since $0 \le (x + d)_+ - (x)_+ \le d$ for all $x \in \mathbb{Z}$ and $d = k_{m+1} - k_m \ge 0$, summing over $1 \le m \le M - 1$ telescopes to $0 \le \Delta_b^{\mathrm{len}}(M) \le \sum_{m=1}^{M-1} (k_{m+1} - k_m) = k_M - k_1 \le k_b(N) - 1 = \lfloor \log_b N \rfloor$.

(3) Every $m \le M - 1$ satisfies $p_{m+1} \le \ell_{m+1} \le \ell_M \le N$. Conversely, if $m \ge M + 1$ satisfies $p_{m+1} \le N$, then $\ell_m = p_m + k_m - 1 \ge N + 1$ gives $p_m \ge N + 2 - k_m$, so $p_{m+1} - p_m \le N - (N + 2 - k_m) = k_m - 2 < k_m + 1$ and $((p_{m+1} - p_m) - (k_m + 1))_+ = 0$ identically! Thus $E_b^{\mathrm{comp}}(N)$ differs from $\sum_{m=1}^{M-1} ((p_{m+1} - p_m) - (k_m + 1))_+$ by at most the single $m = M$ term (present iff $p_{M+1} \le N < \ell_{M+1} = p_{M+1} + k_{M+1} - 1$).
- If $p_{M+1} > N$: then $M = \pi(N)$ (since $p_M \le \ell_M \le N < p_{M+1}$), so $(N - e_M)_+ = (N - e_{\pi(N)})_+$ and $|G_N(b)| - [E_b^{\mathrm{comp}}(N) + (N - e_{\pi(N)})_+] = k_b(2) + \Delta_b^{\mathrm{len}}(M) \in [1, k_b(N)]$.
- If $p_{M+1} \le N$: then $M < \pi(N)$ with $\ell_{\pi(N)} \ge \ell_{M+1} > N$, so $(N - e_{\pi(N)})_+ = 0$, while $0 < \ell_{M+1} - 1 - N \le k_{M+1} - 2 \le k_b(N) - 2$ implies $|(N - e_M)_+ - ((p_{M+1} - p_M) - (k_M + 1))_+| \le k_{M+1} - 2 + (k_{M+1} - k_M) \le 2 k_b(N) - 3$; adding $k_b(2) + \Delta_b^{\mathrm{len}}(M) \le k_b(N)$ gives difference $\le 2 k_b(N) + 2$.

(4) By PNT, $\pi((1 + \varepsilon) X) > \pi(X)$ for every $\varepsilon > 0$ and large $X$, so $0 \le p_{\pi(X)+1} - p_{\pi(X)} = o(X)$ unconditionally. Hence both the single clipped final gap $(X - e_{\pi(X)})_+ \le p_{\pi(X)+1} - p_{\pi(X)} = o(X)$ and the single boundary summand $m = \pi(X)$ between $\sum_{p_m \le X}$ and $\sum_{p_{m+1} \le X}$ are $o(X)$, while $(2 k_2(X) + 2) / X \to 0$, yielding (4.4). $\square$

---

### 4.2 Exact equivalence with empty logarithmic integer intervals $\mathcal{B}_1(\lambda \log X)$, audit of `arXiv:0809.2967`, and zero-density barrier for record gaps

Following equations (3)–(5) of D. Bazzanella, A. Languasco, and A. Zaccagnini, *Prime numbers in logarithmic intervals*, `arXiv:0809.2967v1` (17 Sep 2008), published in *Trans. Amer. Math. Soc.* **362** (2010), no. 5, 2667–2684, define for $X \ge 2$ and real $K > 1$:
$$
\mathcal{A}_1(K) := \bigl\{p \le X,\ p \in \mathbb{P} : (p, p + K] \cap \mathbb{P} = \emptyset\bigr\}, \qquad
\mathcal{B}_1(K) := \bigl\{m \in [1, X] \cap \mathbb{Z} : (m, m + K] \cap \mathbb{P} = \emptyset\bigr\}. \tag{4.5}
$$

#### Proposition 4.2 (Exact binary threshold $\lambda_{\mathrm{bin}} = 1/\log 2$ and verified shortfall of unconditional short-interval moment theorems)
*Evidence label: `Paper proof` (certified nine-decimal outward rational brackets for $\frac{1}{\log 2}$, Cheer–Goldston's $\frac{1977}{1727}$, and equations (4), (6)–(8), (11) of `arXiv:0809.2967v1` verified in pure `Fraction` arithmetic in Check 6 of [`check_prime_order.py`](check_prime_order.py)).*

1. **Two-way threshold equivalence at $\lambda_{\mathrm{bin}} := \frac{1}{\log 2}$:** For any real $K \ge 1$, an integer $m \in [p_r, p_{r+1} - 1]$ satisfies $(m, m + K] \cap \mathbb{P} = \emptyset$ iff $m + \lfloor K \rfloor \le p_{r+1} - 1$, counting $((p_{r+1} - p_r) - \lfloor K \rfloor)_+$ integers between $p_r$ and $p_{r+1}$; hence $|\mathcal{B}_1(K)| = \sum_{p_r \le X} ((p_{r+1} - p_r) - \lfloor K \rfloor)_+ + o(X)$ as $X \to \infty$ (for $K = O(\log X)$). Consequently:
   - If there exist $\lambda_+ > \frac{1}{\log 2}$ and $c > 0$ such that $|\mathcal{B}_1(\lambda_+ \log X)| \ge (c - o(1)) X$ as $X \to \infty$, then $\underline{\delta}_2^{\mathrm{uncov}} \ge c > 0$ (which by Phase 78 Theorem 3.3 and Phase 79 Theorem 3.2 would immediately settle base-$2$ nonnormality of $T_2$ with $D^-(T_2; 2) \ge c > 0$ and symmetric conditional transfer on the **original** full-length binary pair $(P_2, R_2)$).
   - Conversely, if $\underline{\delta}_2^{\mathrm{uncov}} \ge c > 0$, then for **every** $0 < \lambda_- < \frac{1}{\log 2}$, $|\mathcal{B}_1(\lambda_- \log X)| \ge (c - o(1)) X$ as $X \to \infty$.
2. **Certified rational brackets against published unconditional and conditional thresholds:**
   - **Required binary threshold:**
     $$
     \frac{1442695040}{10^9} \;<\; \lambda_{\mathrm{bin}} = \frac{1}{\log 2} \;<\; \frac{1442695041}{10^9}. \tag{4.6}
     $$
   - **Cheer & Goldston (1987), *Trans. Amer. Math. Soc.* **304** (1987), 469–486, Theorem 3:** Unconditionally proves $|\mathcal{B}_1(\lambda \log X)| \gg_\lambda X$ for $\lambda \le 1 + \frac{1}{2 B}$; with the Fouvry–Grupp (1986) Bombieri–Davenport twin-sieve constant $B = 3.454 = \frac{1727}{500}$, this reaches $\lambda_{\mathrm{CG}} = \frac{1977}{1727} \in \bigl(\frac{1144759698}{10^9}, \frac{1144759699}{10^9}\bigr)$.
   - **Bazzanella, Languasco, & Zaccagnini (`arXiv:0809.2967v1`, 2008 / *Trans. Amer. Math. Soc.* **362** (2010), 2667–2684), Theorem 3 & eq. (11):** Combines Hölder integral short-interval prime moments over prime starts (Theorem 1, Corollary 1, Theorem 2) with $B = 3.454$. Evaluating their formula (11) at their rational witness $(\ell, \omega, \nu, B) = (12, \frac{2491}{2250}, \frac{666856}{10^6}, \frac{3454}{1000})$ certifies an unconditional threshold
     $$
     \frac{1145358745}{10^9} \;<\; \lambda_{\mathrm{BLZ}} \;<\; \frac{1145358746}{10^9}, \qquad
     \lambda_{\mathrm{bin}} - \lambda_{\mathrm{BLZ}} \;>\; \frac{297336294}{10^9} \;>\; 0.297336, \tag{4.7}
     $$
     falling strictly short of $\frac{1}{\log 2}$ (while Theorem 5 of `arXiv:0809.2967v1` for *prime* starts $|\mathcal{A}_1(\lambda \log X)| \gg X / \log X$ reaches only $\lambda < 2/B \approx 0.579038 < 1$, cf. Erdős Problem #968).
   - **Conditional $k$-tuple threshold (`arXiv:0809.2967v1`, §1, p. 5, first bullet after Theorem 3):** Assuming a uniform Hardy–Littlewood $k$-tuple conjecture ($B = 1$, eqs. (7)–(8) at $\ell = 10, \omega = \frac{39943}{30000}, \nu = \frac{23435}{10^5}$), their formula certifies $\lambda_{\mathrm{BLZ}}^{\mathrm{cond}} \in \bigl(\frac{1508146803}{10^9}, \frac{1508146804}{10^9}\bigr) > \frac{1}{\log 2}$ (and Cheer–Goldston under $B = 1$ already reaches $1.5 > \frac{1}{\log 2}$; Poisson/Cramér heuristics predict $|\mathcal{B}_1(\lambda \log X)|/X \to e^{-\lambda} = e^{-1/\log 2} \approx 0.236325$).

*Proof.* For (1), if $\lambda_+ > \frac{1}{\log 2}$, then for all large $X$ and all $p_m \le X$, $k_2(p_m) + 1 \le 2 + \frac{\log X}{\log 2} \le \lfloor \lambda_+ \log X \rfloor$, so $((p_{m+1} - p_m) - (k_2(p_m) + 1))_+ \ge ((p_{m+1} - p_m) - \lfloor \lambda_+ \log X \rfloor)_+$ termwise; summing over $p_m \le X$ and applying (4.4) gives $\underline{\delta}_2^{\mathrm{uncov}} \ge c$. Conversely, fix $0 < \lambda_- < \frac{1}{\log 2}$. Primes $p_m \le X / \log X$ satisfy $\sum_{p_m \le X / \log X} (p_{m+1} - p_m) \le \frac{X}{\log X} + (p_{\pi(X/\log X)+1} - p_{\pi(X/\log X)}) = o(X)$ by PNT, while every prime $p_m \in (X / \log X, X]$ has $k_2(p_m) + 1 > \frac{\log X - \log \log X}{\log 2} + 1 \ge \lfloor \lambda_- \log X \rfloor$ for large $X$; hence $|\mathcal{B}_1(\lambda_- \log X)| \ge \sum_{X/\log X < p_m \le X} ((p_{m+1} - p_m) - (k_2(p_m) + 1))_+ - o(X) \ge (c - o(1)) X$. Statement (2) is verified directly by exact rational bounds (noting that on $0 < \Delta < 1$ with $\nu < 1 - \frac{1}{2B}$, $\frac{\partial}{\partial \Delta}\bigl[\frac{1 - \nu\Delta}{1 - \Delta} + \frac{1 - \Delta}{2B}\bigr] = \frac{1 - \nu}{(1 - \Delta)^2} - \frac{1}{2B} > 0$, so outward rational brackets on $\Delta_{\ell, \omega}(\nu)$ propagate monotonically to outward brackets on $\lambda$). $\square$

#### Proposition 4.3 (Why record prime gaps, small clusters, and primorial Erdős–Rankin / Maynard / FGKMT / limit-point constructions give zero lower density)
*Evidence label: `Paper proof`.*

1. **Single record gap or sublinear cluster:** Let $G_{\max}(X) := \max_{p_m \le X} (p_{m+1} - p_m)$. Any subfamily $\mathcal{S}(X) \subseteq \{m : p_m \le X\}$ of $K(X) := |\mathcal{S}(X)|$ gaps contributes to $\frac{1}{X} \sum_{p_m \le X} ((p_{m+1} - p_m) - (k_2(p_m) + 1))_+$ at most $\frac{K(X) G_{\max}(X)}{X}$. Because $G_{\max}(X) = o(X)$ unconditionally by PNT (and $G_{\max}(X) \ll X^{0.525}$ by Baker–Harman–Pintz 2001), any single record gap or bounded cluster $K(X) = O(1)$ — including the extremal gap theorems $G_{\max}(X) \gg \frac{\log X \log_2 X \log_4 X}{\log_3 X}$ of Maynard (*Ann. of Math.* **183** (2016), 915–933, `arXiv:1408.5110`), Ford–Green–Konyagin–Tao (*Ann. of Math.* **183** (2016), 935–974, `arXiv:1408.4505`), and Ford–Green–Konyagin–Maynard–Tao (*J. Amer. Math. Soc.* **31** (2018), 65–105, `arXiv:1412.5029`, Theorem 1) — contributes $o(1)$ (indeed $O(\frac{\log X \log_2 X \log_4 X}{X \log_3 X}) \to 0$) to $\underline{\delta}_2^{\mathrm{uncov}}$.
2. **Periodic translates of an Erdős–Rankin primorial residue class:** Suppose a run of $H = H(X) \ge \frac{\log X}{\log 2}$ consecutive composite integers is certified by sieving modulo a primorial $P(y) := \prod_{p \le y} p$, choosing one residue class $m_0 \pmod{P(y)}$ such that $\gcd(m_0 + r, P(y)) > 1$ for all $1 \le r \le H$. Even counting **all** periodic translates $\{m_0 + t P(y) + r : t \ge 1,\ 1 \le r \le H\} \cap [1, X]$, their proportion in $[1, X]$ is at most $\frac{H}{P(y)} + \frac{H}{X}$. By Jacobsthal's function bound $H < j(P(y)) \ll (\pi(y) \log \pi(y))^2 \ll y^2$ (Iwaniec, *Demonstratio Math.* **11** (1978), 225–231), achieving $H \ge \frac{\log X}{\log 2}$ forces $y \gg \sqrt{\log X} \to \infty$ (and in Erdős–Rankin / FGKMT, $y \asymp c \log X$), whereas $P(y) = e^{(1 + o(1)) y}$ by PNT; hence $\frac{H}{P(y)} \ll y^2 e^{-(1 + o(1)) y} \to 0$ as $X \to \infty$.
3. **Normalized-gap limit-point theorems:** In Banks–Freiberg–Maynard (*Proc. Lond. Math. Soc.* (3) **113** (2016), 515–539, `arXiv:1404.5094`), Pintz (`arXiv:1407.2213`), and Merikoski (*J. Lond. Math. Soc.* (2) **102** (2020), 99–124, `arXiv:1908.08816`), combining Maynard–Tao $k$-tuple weights with an Erdős–Rankin pre-sieve modulo $P(y)$ at $y = \varepsilon \log X$ ($P(y) = X^{\varepsilon + o(1)}$) produces $\ll \frac{X}{P(y) \log X} = O(X^{1 - \varepsilon} / \log X)$ gaps of length $\asymp \log X$, whose total gap-excess sum is $O(X^{1 - \varepsilon}) = o(X)$ — again **zero** asymptotic density.

*Proof.* Each assertion is proved inline above. $\square$

**Diagnostic finite measurements vs. absent analytic estimate (strict evidence boundary):**
In Check 6 of [`check_prime_order.py`](check_prime_order.py), exact evaluation of (4.1) at $b = 2$ yields $|G_{1000}(2)| = 63$ ($6.30\%$), $|G_{10000}(2)| = 1{,}061$ ($10.61\%$), $|G_{50000}(2)| = 6{,}158$ ($12.316\%$, including final clipped gap $12$), and $|G_{100000}(2)| = 12{,}769$ ($12.769\%$, from $1{,}669$ positive-excess gaps, pure excess $12{,}760$, length-jump $\Delta_2^{\mathrm{len}} = 7 \le 16 = \lfloor \log_2 10^5 \rfloor$). Per [evidence rules](../../../docs/research-objectives.md#evidence-labels), these numbers are **strictly finite diagnostic measurements** and provide zero proof that $\underline{\delta}_2^{\mathrm{uncov}} > 0$. Equally, the shortfall $\lambda_{\mathrm{BLZ}} \approx 1.14536 < 1.44270 \approx 1/\log 2$ reflects an **absent unconditional analytic prime-gap estimate**, **not** a proven obstruction (since under the $k$-tuple conjecture $\lambda_{\mathrm{BLZ}}^{\mathrm{cond}} \approx 1.50815 > 1/\log 2$ would make $\underline{\delta}_2^{\mathrm{uncov}} > 0$).

---

## 5. Wave 3 Lean 4 formalization candidates and Hail replay record

### 5.1 Lean 4 formalization candidates for Wave 3 (`NormalityChecker/Phase80PrimeOrder.lean`)

Per [dispatch §Review and formalization](../../../docs/phase80-dispatch.md#review-and-formalization) (*"Start with A's finite window, C's branching bound and F's offset transfer... One owner per new NormalityChecker module. Reuse existing interfaces"*), no `.lean` file is edited in Wave 1. Below are six self-contained finite statements over `ℕ` and `ℚ` (zero analytic axioms, reusing `NormalityChecker.Phase78PrimeBlocks.blockLen`) ready for Wave 3 kernel formalization; all six are **Wave 3 formalization specifications (not yet kernel-verified)**:

```lean
-- Wave 3 candidate specification (NOT YET KERNEL-VERIFIED): NormalityChecker/Phase80PrimeOrder.lean
import Mathlib
import NormalityChecker.Phase78PrimeBlocks

namespace NormalityChecker.Phase80PrimeOrder
open Finset Phase78PrimeBlocks

/-- Cumulative base-`b` digit length `S_j = ∑_{i < j} blockLen b (p i)` of a finite prime list. -/
def cumLen (b : ℕ) (p : List ℕ) : ℕ := (p.map (blockLen b)).sum

/-- Shifted continuing-reciprocal partial sum `W_J = b^(S_J) ∑_{j < J} b^(-S_j) * b^(k_j - 1) / p_j`. -/
def shiftedContinuingSum (b : ℕ) (p : List ℕ) : ℚ :=
  let S := cumLen b p
  ((List.range p.length).map fun j =>
    let pj := p[j]!
    let kj := blockLen b pj
    let Sj := cumLen b (p.take j)
    ((b : ℚ) ^ (S - Sj + kj - 1)) / (pj : ℚ)).sum

/-- 1. (C1) Exact reduced denominator of `shiftedContinuingSum b p` for distinct primes,
    covering `p ∣ b` and `p = b`. -/
theorem shiftedContinuingSum_den_eq_prod_coprime (b : ℕ) (hb : 2 ≤ b)
    (p : List ℕ) (hprime : ∀ q ∈ p, Nat.Prime q) (hnodup : p.Nodup) :
    (shiftedContinuingSum b p).den = ((p.filter fun q => ¬ q ∣ b).prod) := by
  sorry

/-- 2. (C2) Exact finite telescoping tail bounds `(1/b) b^(-S_j) < Tail < τ * b^(-S_j)`
    with `τ = 1 + 1/b^2` when `b` is among the tail primes and `τ = 1` otherwise. -/
theorem finite_continuing_tail_bounds (b S_j : ℕ) (hb : 2 ≤ b)
    (tail : List ℕ) (hne : tail ≠ []) (hprime : ∀ q ∈ tail, Nat.Prime q) :
    let T : ℚ := ((List.range tail.length).map fun i =>
      let qi := tail[i]!
      let ki := blockLen b qi
      let Si := S_j + cumLen b (tail.take i)
      ((b : ℚ) ^ (ki - 1)) / ((qi : ℚ) * (b : ℚ) ^ Si)).sum
    let τ : ℚ := if b ∈ tail then 1 + 1 / (b : ℚ) ^ 2 else 1
    (1 / (b : ℚ)) * (1 / (b : ℚ) ^ S_j) < T ∧ T < τ * (1 / (b : ℚ) ^ S_j) := by
  sorry

/-- 3. (C2) Finite reciprocal-arc prime span bound: if `b^(k-1) ≤ p₁ ≤ p₂ < b^k` and
    `b^(k-1)/p₁ - b^(k-1)/p₂ < b^(S_prev) * L`, then `(p₂ - p₁ : ℚ) < b^(S_prev + k + 1) * L`. -/
theorem reciprocal_arc_span_lt {b k S_prev p₁ p₂ : ℕ} {L : ℚ}
    (hb : 2 ≤ b) (hk : 1 ≤ k) (h1 : b ^ (k - 1) ≤ p₁) (h12 : p₁ < p₂) (h2 : p₂ < b ^ k)
    (hdiff : ((b : ℚ) ^ (k - 1)) / ((p₁ : ℚ) * (b : ℚ) ^ S_prev) -
             ((b : ℚ) ^ (k - 1)) / ((p₂ : ℚ) * (b : ℚ) ^ S_prev) < L) :
    ((p₂ - p₁ : ℕ) : ℚ) < (b : ℚ) ^ (S_prev + k + 1) * L := by
  sorry

/-- 4. (C2) Pure `ℕ` falling-factorial lower bound `m^R * R! ≤ R^R * m.descFactorial R`. -/
theorem pow_mul_factorial_le_pow_mul_descFactorial (m R : ℕ) (hR : R ≤ m) :
    m ^ R * Nat.factorial R ≤ R ^ R * Nat.descFactorial m R := by
  sorry

/-- 5. (C3) Comparable-resolution interval cover (≤ 2 base-`b` cells) and exact multinomial
    entropy-loss bound `m! ≤ card(U)^m * ∏_{u ∈ U} (c u)!` (including empty/singleton buckets). -/
theorem multinomial_entropy_loss_le_pow {α : Type*} [DecidableEq α]
    (U : Finset α) (c : α → ℕ) :
    Nat.factorial (∑ u ∈ U, c u) ≤ U.card ^ (∑ u ∈ U, c u) * ∏ u ∈ U, Nat.factorial (c u) := by
  sorry

/-- 6. (C4) Exact all-`N` uncovered site identity for any family of closed intervals `[lo m, hi m]`
    with strictly increasing left and right endpoints (`lo 0 ≤ N`). -/
theorem monotone_intervals_uncovered_card_eq (M N : ℕ) (hM : 1 ≤ M)
    (lo hi : ℕ → ℕ)
    (h_le : ∀ m < M, 1 ≤ lo m ∧ lo m ≤ hi m)
    (h_lo_mono : StrictMonoOn lo (Set.Iio M))
    (h_hi_mono : StrictMonoOn hi (Set.Iio M))
    (h_active : lo (M - 1) ≤ N) :
    let U := (Finset.range M).biUnion fun m => Finset.Icc (lo m) (hi m)
    ((Finset.Icc 1 N) \ U).card =
      (lo 0 - 1) + (∑ m ∈ Finset.range (M - 1), (lo (m + 1) - 1 - hi m)) + (N - hi (M - 1)) := by
  sorry

end NormalityChecker.Phase80PrimeOrder
```

*(Note on `ℕ` truncated subtraction in Target 6: because `1 ≤ lo m` for all `m < M`, `(lo (m + 1) - 1) - hi m` and `N - hi (M - 1)` in Lean 4's `ℕ` arithmetic coincide identically with `(lo (m + 1) - 1 - hi m)_+` and `(N - hi (M - 1))_+`, including when `hi m > N`.)*

---

### 5.2 Local and Hail replay commands and outcomes

From the repository root (or inside an isolated `/tmp/` directory containing `inputs.json`, `check_prime_order.py`, and `expected_output.txt`):

```sh
python3 -I -B notes/phase80/Primes/check_prime_order.py
python3 -I -B -O notes/phase80/Primes/check_prime_order.py
```

Both plain and `-O` runs exit with status `0` and produce `2539`-byte LF output matching [`expected_output.txt`](expected_output.txt) byte for byte (`SHA-256: 54ad9e9a1c2739895dc0902ea403f466951954f5d496d49945c8c9cc85938f08`), replayed on `Hail` (`Linux Hail 7.0.0-43-generic x86_64`, `Python 3.14.4`) over `ssh -o BatchMode=yes hail` inside a private `mktemp -d /tmp/phase80-pkgc-XXXXXX` workspace cleaned via `trap 'rm -rf "$TMPD"' EXIT`:
- **Check 1:** Exact reduced denominators across $b \in \{2, 3, 4, 5, 6, 10, 12, 30\}$ ($864$ cuts, $13{,}849$ prime-residue checks), $p = b$ and $p \mid b$ witnesses, duplicate-prime cancellation control $W_2([3, 3, 3]) = 56/1$, and four-series primorial match ($U_b, C_b^{\mathrm{rec}}, P_b, R_b$) at $X = 60$.
- **Check 2:** Exhaustive small-pool enumeration with exact tail enclosures over $960$ binary histories ($k \in \{2, 3, 4, 5\}$, $S_{11} = 43$, $1 \le n \le 30$) and $720$ ternary histories ($k \in \{1, 2, 3\}$, $S_9 = 22$, $1 \le n \le 16$), certifying binary wrap/exceedance witnesses and $U_3 < 47/54 < 1$.
- **Check 3:** Exact uncountable-offset sliding-arc maximum on $\mathbb{T}$ across $329$ $(b, k, r, n)$ configurations, confirming Lemma 2.2 ($B_{\mathrm{comp}}(2, k) = 1$ for $k \ge 3$).
- **Check 4:** $223{,}364$ comparable-resolution cylinder covers ($\le 2$ cells) across six radix pairs, plus $42$ $(b, k)$ $\lfloor \sqrt{k} \rfloor$-prefix bucket partitions and $30{,}130$ partial cuts ($12$ empty, $16$ singleton, $100$ sparse buckets).
- **Check 5:** $75$ natural-order incoming-offset modular identities, adversarial moving-offset zero-collapse control, and certified first digit divergences between $U_b^{\mathrm{nat}}$ and $C_b^{\mathrm{rec}}$ ($b = 2$: place $4$; $b = 3$: place $1$; $b = 10$: place $3$).
- **Check 6:** Exact all-$N$ gap-excess identity (4.1) and sandwich (4.3) across $N = 1..5000$ and $b \in \{2, 3, 4, 10\}$, binary finite diagnostic checkpoints up to $X = 10^5$, and certified nine-decimal outward rational brackets for $1/\log 2$, Cheer–Goldston ($1977/1727$), and `arXiv:0809.2967v1` Theorem 3 (unconditional vs. conditional $k$-tuple).
