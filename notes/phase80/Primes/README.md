# Phase 80 · Package C: Prime order, continuing reciprocals, and the full binary gap

*Research and proof note for Phase 80, Package C ([dispatch](../../../docs/phase80-dispatch.md#c--prime-order-and-the-full-binary-gap), [design](../../../docs/prime-representations.md#change-only-the-order)). Cross-model review is internal and is not independent human peer review. Finite digit, rational-enclosure, and prime-gap computations below are strictly finite certificates or diagnostic measurements and never serve as asymptotic evidence ([evidence rules](../../../docs/research-objectives.md#evidence-labels)).*

**Companion verification files in this folder:**
- [`inputs.json`](inputs.json) — deterministic finite verification parameters (`1556` bytes, LF, SHA-256 `2caa60bcde8f1f9d9de2bdf1821863837e8132fbde484d16d62746f496c8ee5c`).
- [`check_prime_order.py`](check_prime_order.py) — pure Python standard-library exact integer and `fractions.Fraction` checker (zero floating-point literals or calls, zero `assert` statements; executes byte-identically under `python3 -I -B` and `python3 -I -B -O`; `53500` bytes, LF, SHA-256 `8f71e2d51d330b54df89b4df85c607637a419bfc4a18706dda42f07d816ca3a1`).
- [`expected_output.txt`](expected_output.txt) — byte-for-byte reference output (`2916` bytes, LF, SHA-256 `771212ceb01bb782f297f9a7b23b07b7beffe21d8a1b80c5268a24f4368edee4`).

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
2. **All-prime protected-pole and regrouped series ([`GF-10`](../../../docs/results.md#gf-10), [`GF-33`](../../../docs/results.md#gf-33)):** Earlier constructions in which every prime coprime to $b$ persists in shifted prefix denominators achieve base-$b$ polynomial normality by keeping the shifted denominator sub-exponential in the shift $N$: `GF-10` places terms at $n_k = 2^{k^3}$ with $\log_b q_N = \Theta_{b, p}((\log N)^{2/3})$ ($\mu = \infty$), and `GF-33` places distinguished poles on $2^k$ (with integer fillers on $n_j \asymp j\sqrt{\log j}$ in $V$) so $\log_b D_k = \Theta_{b, p}(\log N) = o(N)$ ($\mu = 2$). Neither mechanism applies to $U_b$, where $\log_b D_J \sim S_J$ grows linearly with the shift.
3. **Logarithm-position prime sums and tail transfer ([`GF-591`](../../../docs/results.md#gf-591), [`GF-593`](../../../docs/results.md#gf-593), [Phase 79](../../phase79/Tails/README.md)):** Placing the finite blocks at their Taylor shifts in $P_b = \sum_p \frac{1}{p b^p} = T_b + R_b$ yields uncovered-zero density $\underline{\delta}_b^{\mathrm{uncov}} \ge \delta_b = \max(0, 1 - 1/\log b)$, settling nonnormality of $T_b$ and symmetric conditional transfer on $(P_b, R_b)$ for all $b \ge 3$, while $\delta_2 = 0$ is vacuous on full-length binary $(P_2, R_2)$ (forcing Phase 79 to pass to shortened blocks $(T_{2, \alpha}, R_{2, \alpha})$ for $0 < \alpha < \log 2$, with $R_{2, \alpha} - R_2 \ge 1/512 > 0$).
4. **Exchangeable pool conditioning ([`LS-20`](../../../docs/results.md#ls-20), [`Phase77Exchange.lean`](../../../NormalityChecker/Phase77Exchange.lean)):** Conditions ordered draws without replacement on the remaining intra-shell menu; here we combine remaining-pool conditioning with uniform real-arc preimage bounds across carry and tail perturbations.

### Separate verdicts across the four Package C regimes

| Regime / target | Verdict | Evidence label | Exact scope & first remaining gap |
| --- | --- | --- | --- |
| **1. Full intra-class permutations** ($\mathbb{P} = \bigotimes_{k \ge 1} \mathrm{Unif}(\mathfrak{S}(\mathcal{P}_k(b)))$) | **Almost-sure absolute normality PROVED** ($U_b(\boldsymbol{\sigma})$ is normal in **every** integer base $g \ge 2$ for $\mathbb{P}$-a.e. $\boldsymbol{\sigma}$) | `Paper proof` | All-cut cylinder bound $\le b^{-n + O_b(n \log \log n / \log n)}$, $\le 2$-cell radix covering to every $g \ge 2$, Hoeffding atypical-word union bound, Borel–Cantelli, and countable intersection over $(g, L, q)$. No effective discrepancy rate on individual realizations is claimed beyond Borel–Cantelli summability. |
| **2. Restricted $\lfloor \sqrt{k} \rfloor$-prefix permutations** ($\mathbb{P}_{\mathrm{rest}}$ within buckets sharing leading $\lfloor \sqrt{k} \rfloor$ base-$b$ digits, fixed bucket order) | **Two-sided entropy loss $\Delta H_b(k) \sim m_k \sqrt{k}$ AND almost-sure absolute normality PROVED** | `Paper proof` | Exact multinomial convexity handles empty, singleton, and sparse buckets unconditionally without short-interval prime assumptions, giving cylinder bound $\le b^{-n + O_b(n / \sqrt{\log n})}$ (generalizing to any $s_k = o(k)$ and identifying linear-prefix failure at $s_k = \lfloor \theta k \rfloor$, $\theta \in (0, 1]$). |
| **3. Increasing (natural) prime order** ($U_b^{\mathrm{nat}}$ with $p_1 < p_2 < \cdots$) | **Remains `Open` in every integer base $g \ge 2$ (including $g = b$)**; exact incoming offset formula & decoupled slot-by-slot moving-offset collapse control proved | `Open` (normality of $U_b^{\mathrm{nat}}$); `Paper proof` (offset identity & slot-by-slot control) | *First remaining gap:* $\Phi_{j-1} = \bigl\{\sum_{i=1}^{j-1} \frac{b^{S_{j-1} - S_{i-1} + k_i - 1} \bmod p_i}{p_i}\bigr\}$ varies deterministically with $j$; decoupled slot-by-slot artificial offsets force leading zeros (though without forming one real orbit), and ruling out correlation between the coupled orbit offsets $\Phi_{j-1}$ and $b^{k_j - 1}/p_j \bmod 1$ (plus internal block shifts) remains unproved. |
| **4. Full-length binary uncovered proportion** ($\underline{\delta}_2^{\mathrm{uncov}}$ for $T_2$ and $(P_2, R_2)$) | **Unconditional all-$N$ gap-excess identity, exact equivalence at $\lambda_{\mathrm{bin}} = 1/\log 2$, BLZ witness comparison, & bounded-cluster / single-progression zero-density barrier PROVED**; **`Conditional` positivity $\underline{\delta}_2^{\mathrm{uncov}} \ge \frac{c(2)}{2}(2 - \frac{1}{\log 2}) > 0$, binary nonnormality of $T_2$, & nonvacuous conditional transfer on $(P_2, R_2)$ DEDUCED** from Ding–Li–Zhang (`arXiv:2612.11137v2`, Theorem 1.4) | `Paper proof` (identities, equivalence at $1/\log 2$, BLZ witness audit, & single-class barrier); `Conditional` on `External input` (`arXiv:2612.11137v2`, Theorem 1.4, unrefereed preprint) | *Strict evidence boundary:* Historical Cheer–Goldston / BLZ (`arXiv:0809.2967v1`, Theorem 3, eq. (12)) witness reaches $\lambda < 1.145358746 < 1/\log 2$. Ding–Li–Zhang (`arXiv:2612.11137v2`, 14 Dec 2026, Theorem 1.4) supplies the two-sided prime-gap lower density at $C = 2$; because `arXiv:2612.11137v2` is an unrefereed preprint whose full sieve proof is not independently re-proved here, all consequences resting on it carry `Conditional` (`External input`), normality of one member of $(P_2, R_2)$ remains an `Open` premise, simple nonnormality of $T_2$ does not follow, and zero benchmark statuses change. |

### Claim-by-claim ledger

| ID | Claim | Evidence label | Exact domain & quantifier order | External inputs |
| --- | --- | --- | --- | --- |
| **C-1** | Exact reduced denominator $\mathrm{den}(W_J) = \prod_{1 \le j \le J,\, p_j \nmid b} p_j$ for any distinct primes $(p_1, \dots, p_J)$ (including $D_0 = 1$, $p = b$ and $p \mid b$ integer terms, and duplicate-prime cancellation control), two-sided inequality $S_J - J - 1 \le \log_b D_J < S_J$ for all $J \ge 1$ ($\log_b D_0 = 0 = S_0$ at $J = 0$), linear denominator density $\log_b D_J = S_J - O_b(S_J/\log S_J) \sim S_J$, and separation from `GF-10`, `GF-33`, $C_b^{\mathrm{rec}}$, $P_b$, and $R_b$ (Theorem 1.1, Proposition 1.2, Proposition 1.3). | `Paper proof` | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall J \in \mathbb{N}$ ($\forall J \ge 1$ for strict $\log_b D_J < S_J$),\ $\forall$ distinct primes $(p_1, \dots, p_J)$ (finite core uses no external input); $J \to \infty$ asymptotic uniform over $\boldsymbol{\sigma} \in \Omega$ | Prime Number Theorem ($\pi(x) \sim x/\log x$, $\vartheta(x) \sim x$) for $\log_b D_J \sim S_J$ only |
| **C-2** | Sharp telescoping future-tail enclosure $\frac{1}{b} b^{-S_j} < \mathrm{Tail}_j(\boldsymbol{\sigma}) < \tau_j b^{-S_j}$ (with binary wrap/tail-exceedance witnesses showing uniform $\tau_j = 1$ fails when $2 \notin \{p_1, \dots, p_j\}$, repaired two-sided $p_1 = 3$ bounds including $(3, 2, 7, 5)$, and $0 < U_b < 47/54 < 1$ for all $b \ge 3$), arbitrary-real-offset circle compatible-prime bound $\le \min(|\mathcal{R}|, b^{k_j - m_j(n) + 1})$ (and completed-slot cap $B_{\mathrm{comp}}(b, k_j) \le b$, equal to $1$ for $b = 2, k_j \ge 3$), and tree-induction / falling-factorial cylinder bound $\sup_{|\mathcal{C}| \le b^{-n}} \mathbb{P}(\pi(U_b) \in \mathcal{C}) \le b^{-n + O_b(n \log \log n / \log n)}$ across every cut $n \ge 3$ (Lemma 2.1, Lemma 2.2, Theorem 2.3). | `Paper proof` | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall n \in \mathbb{Z}_{\ge 1},\ \forall$ arc $\mathcal{C} \subset \mathbb{T}$ with $|\mathcal{C}| \le b^{-n},\ \forall 1 \le j \le J(n),\ \forall \alpha \in \mathbb{R},\ \forall \mathbf{p}_{< j} \in \mathcal{H}_{j-1}$ | Chebyshev's 1852 prime lower bound (or PNT) for $m_k \gg_b b^k / k$ in the asymptotic exponent $E_b(n)$ |
| **C-3** | Comparable-resolution $\le 2$-cell interval transfer to every radix $g \ge 2$, almost-sure absolute normality of $U_b$ under $\mathbb{P}$ (Theorem 3.2), unconditional two-sided entropy loss $m_k(\lfloor \sqrt{k} \rfloor - \log_b k - O_b(1)) \le \Delta H_b(k) \le m_k \lfloor \sqrt{k} \rfloor$ (strict `<` whenever $m_k \ge 1$, i.e. $(b, k) \ne (2, 1)$) and preserved almost-sure absolute normality under restricted $\lfloor \sqrt{k} \rfloor$-prefix permutations $\mathbb{P}_{\mathrm{rest}}$ for any prescribed bucket order including hostile empty/singleton/sparse orders (Theorem 3.3), plus deterministic incoming-offset formula and decoupled slot-by-slot moving-offset collapse control for $U_b^{\mathrm{nat}}$ (Proposition 3.4; normality of $U_b^{\mathrm{nat}}$ remains `Open`). | `Paper proof` (Theorems 3.2–3.3 & Prop. 3.4); `Open` (normality of $U_b^{\mathrm{nat}}$) | $\forall b \in \mathbb{Z}_{\ge 2},\ \mathbb{P}\bigl(\forall g \in \mathbb{Z}_{\ge 2},\ D_M(U_b; g) \to 0\bigr) = 1$ and $\mathbb{P}_{\mathrm{rest}}\bigl(\forall g \in \mathbb{Z}_{\ge 2},\ D_M(U_b; g) \to 0\bigr) = 1$ (one full-measure event simultaneously across all integer radices $g \ge 2$) | Chebyshev's 1852 prime lower bound (or PNT); Hoeffding (1963) & First Borel–Cantelli Lemma (proved inline) |
| **C-4** | Unconditional all-$N$ uncovered site identity (4.1), length-jump telescoping bound $0 \le \Delta_b^{\mathrm{len}} \le \lfloor \log_b N \rfloor$, completed-gap sandwich $\le 2 k_b(N)$ (4.3), exact asymptotic equivalence of $\underline{\delta}_2^{\mathrm{uncov}} > 0$ with empty logarithmic integer intervals $\mathcal{B}_1(\lambda \log X)$ **at** $\lambda_{\mathrm{bin}} = 1/\log 2$ (and for some $\lambda_+ > 1/\log 2$), audit of Cheer–Goldston (1987) and Bazzanella–Languasco–Zaccagnini (`arXiv:0809.2967v1`, Theorem 3, eqs. (6)–(10), (12)–(13), & Theorem 5), and zero-density proof for bounded clusters and single-progression primorial translates (Theorem 4.1, Prop. 4.2, Prop. 4.3); **plus** `Conditional` deduction from Ding–Li–Zhang (`arXiv:2612.11137v2`, Theorem 1.4, unrefereed preprint) of $\underline{\delta}_2^{\mathrm{uncov}} \ge \frac{c(2)}{2}(2 - \frac{1}{\log 2}) > 0$, base-$2$ nonnormality of $T_2$ ($D^-(T_2; 2) \ge \frac{c(2)}{2}(2 - \frac{1}{\log 2}) > 0$), and nonvacuous symmetric conditional transfer on $(P_2, R_2)$ (Theorem 4.4). | `Paper proof` (Theorem 4.1, Props. 4.2–4.3); `Conditional` on `External input` `arXiv:2612.11137v2` Theorem 1.4 (Theorem 4.4) | $\forall b \in \mathbb{Z}_{\ge 2},\ \forall N \in \mathbb{Z}_{\ge k_b(2)+1}$ (exact finite identity & sandwich); unconditional equivalence as $X \to \infty$; Theorem 4.4 conditional on `arXiv:2612.11137v2` Theorem 1.4 (and transfer on $(P_2, R_2)$ further conditional on base-$2$ normality of one of $P_2, R_2$) | PNT ($p_{\pi(X)+1} - p_{\pi(X)} = o(X)$); Iwaniec (1978, pp. 225–232) via FGKMT (`arXiv:1412.5029v3`, (1.3)); `arXiv:0809.2967v1` for witness audit; `arXiv:2612.11137v2` Theorem 1.4 (`External input`, unrefereed preprint) for Theorem 4.4 only |
| **C-5** | Exact Python integer and `Fraction` verification suite ([`inputs.json`](inputs.json), [`check_prime_order.py`](check_prime_order.py), [`expected_output.txt`](expected_output.txt)) covering Checks 1–6 (including Wave 3 regression checks and narrowed scope annotations) and replayed byte-identically on Hail under `python3 -I -B` and `python3 -I -B -O`. | `Finite certificate` | Bounded finite ranges in Checks 1–6 (Check 6 prime-gap figures up to $X = 10^5$ explicitly labeled finite diagnostic measurements) | None |

**Explicit non-implications and benchmark separation:**
1. **Strict separation from the Copeland–Erdős constant ([`BC-48`](../../../docs/constants/bc-48.md)):** The original Copeland–Erdős decimal $0.235711131719\ldots_{10}$ concatenates the decimal digits of the primes $p_j$ themselves (without reciprocals and without continuing tails); its base-$10$ normality (Copeland & Erdős 1946; hence also base-$10^r$ normality for every integer power $r \ge 1$) and first-order discrepancy profile ([`CC-70`](../../phase76/Results.md#5-the-prime-decimal-first-order-profile)) remain distinct from $U_b$, while its transcendence and base-$g$ normality for integer radices $g \ge 2$ **multiplicatively independent of $10$** ($g \notin \{10^r : r \ge 1\}$) remain `Open`.
2. **Almost-sure results do not promote deterministic constants:** Almost-sure absolute normality of $U_b(\boldsymbol{\sigma})$ under $\mathbb{P}$ and $\mathbb{P}_{\mathrm{rest}}$ (whose proofs in §§2–3 are completely independent of any prime-gap input) implies **nothing** about the specific deterministic realization $U_b^{\mathrm{nat}}$ (natural order), nor about $P_b = \sum_p \frac{1}{p b^p}$, $R_b$, or $\log(\frac{b}{b-1})$ (in particular $\ln 2$, [`BC-09`](../../../docs/constants/bc-09.md)).
3. **Unrefereed preprint hygiene:** Theorem 4.4 rests on Ding–Li–Zhang (`arXiv:2612.11137v2`, Theorem 1.4), an unrefereed arXiv preprint whose full adjacent-dimension sieve proof is not independently re-proved here. Per [benchmark and evidence rules](../../../docs/research-objectives.md#evidence-labels), unrefereed preprints and conditional deductions claim **no** unconditional peer-reviewed proof, yield **no** simple nonnormality for $T_2$, and change **zero** benchmark statuses in this package.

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

(2) Locate $K = k_J$ so $M_{K-1} < J \le M_K$. By the Prime Number Theorem ($\pi(x) \sim \frac{x}{\log x}$, Montgomery & Vaughan 2007, Theorem 6.9, p. 179), for sufficiently large $K \ge K_0(b)$ (avoiding the empty class $m_1 = 0$ at $b = K = 2$) we have $m_k \asymp_b b^k / k$ for $k \in \{K - 1, K\}$, so even at the first slot $J = M_{K-1} + 1$ of class $K$ we have $b^K \ll_b (K - 1) m_{K-1} \le S_{M_{K-1}} < S_J \le \sum_{k = 1}^{K} k m_k \ll_b b^K$, whence $S_J \asymp_b b^K$ and $K \asymp_b \log_b S_J$. Meanwhile, $J \le M_K = \pi(b^K - 1) = O_b(b^K / K) = O_b(S_J / \log S_J)$. Substituting into (1.5) gives (1.6) uniformly over $\boldsymbol{\sigma} \in \Omega$. $\square$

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
| **Ordered continuing series $U_b(\boldsymbol{\sigma})$ (Phase 80)** | $W_J = b^{S_J} U_{b, \le J}$ ($N = S_J$) | $D_J = \prod_{1 \le j \le J,\, p_j \nmid b} p_j$ | $\sim N$ (**full linear slope $1$** in every base $b \ge 2$) | Zero uncovered gaps with full-density coprime denominator; analyzed via remaining-pool branching uniformly over accumulated offsets |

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
2. **Failure of uniform multiplier $1$ when $b = 2 \notin \{p_1, \dots, p_j\}$ and global range of $U_b$:**
   - **Binary ($b = 2$, $\mathcal{P}_2(2) = \{2, 3\}$):** A naive uniform bound $\sup \mathrm{Tail}_j \le b^{-S_j}$ **fails** across admissible completions while $2 \notin \{p_1, \dots, p_j\}$ (showing multiplier $1$ can fail without claiming $\tau_j = 1 + 2^{-2} = 5/4$ is optimal; (2.2) likewise covers odd prime bases $b \in \{3, 5, 7, \dots\}$ before $b$ is drawn):
     - At $j = 0$ ($2^{-S_0} = 1$): every $\boldsymbol{\sigma}$ with $p_1 = 2$ (so $p_2 = 3$) satisfies $\frac{7}{6} < 1.209278340 < U_2(\boldsymbol{\sigma}) < 1.221882434 < \frac{5}{4} = (1 + 2^{-2}) 2^{-S_0}$, so **$U_2(\boldsymbol{\sigma}) > 1$ wraps modulo $1$ across $0 \equiv 1$**. By contrast, on the $p_1 = 3$ branch (so $p_2 = 2$, $S_2 = 4$), the naive $j = 0$ bound $U_2 < 1$ **does** hold: every completion satisfies $\frac{91}{96} < \frac{206249}{215040} < U_2(\boldsymbol{\sigma}) < \frac{104521}{107520} < \frac{47}{48} < 1$, and completions extending $(3, 2, 7, 5)$ ($S_4 = 10$) satisfy $U_2(\boldsymbol{\sigma}) < \frac{2}{3} + \frac{1}{4} + \frac{1}{28} + \frac{1}{160} + \frac{1}{1024} = \frac{103177}{107520} < \frac{29}{30}$.
     - At $j = 1$ with $p_1 = 3$ ($S_1 = 2$, $2^{-S_1} = \frac{1}{4}$, $2 \notin \{p_1\}$): $p_2 = 2$ forces $\frac{1}{4} < \frac{163}{560} < 0.292611673 < \mathrm{Tail}_1(\boldsymbol{\sigma}) < 0.305215767 < \frac{5}{16} = (1 + 2^{-2}) 2^{-S_1}$ on every completion.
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

(2) At $b = 2$, $j = 0$ with $p_1 = 2, p_2 = 3$, the first two terms already contribute $1 + \frac{1}{6} = \frac{7}{6} > 1$. On the $p_1 = 3, p_2 = 2$ branch ($S_2 = 4$, $\alpha_2 = \frac{2}{3} + \frac{1}{4} = \frac{11}{12}$, $\tau_2 = 1$), (2.2) at $j = 2$ gives $\frac{11}{12} + \frac{1}{32} = \frac{91}{96} < U_2 < \frac{11}{12} + \frac{1}{16} = \frac{47}{48} < 1$; refining through $S_4 = 10$ over $(p_3, p_4) \in \{(7, 5), (5, 7)\}$ gives $\alpha_4(3, 2, 7, 5) = \frac{3221}{3360}$ with $\mathrm{Tail}_4 \in (\frac{1}{2048}, \frac{1}{1024})$ (hence $\frac{206249}{215040} < U_2 < \frac{103177}{107520} < \frac{29}{30}$ on $(3, 2, 7, 5)$) and $\alpha_4(3, 2, 5, 7) + \frac{1}{1024} = \frac{3263}{3360} + \frac{1}{1024} = \frac{104521}{107520}$ globally on $p_1 = 3$, while subtracting $\alpha_1 = \frac{2}{3}$ gives $\mathrm{Tail}_1 > \frac{1}{4} + \frac{1}{28} + \frac{1}{160} = \frac{163}{560} > \frac{1}{4}$. For $b \ge 3$, $2 \in \mathcal{P}_1(b)$ makes $m_1 \ge 1$, so $k_1 = 1$, $S_1 = 1$, $p_1 \ge 2 \implies \alpha_1 = \frac{1}{p_1} \le \frac{1}{2}$, and (2.2) gives $\mathrm{Tail}_1(\boldsymbol{\sigma}) < (1 + b^{-2}) b^{-1} \le \frac{10}{27}$ ($b \ge 3$), proving $U_b(\boldsymbol{\sigma}) < \frac{1}{2} + \frac{10}{27} = \frac{47}{54} < 1$. $\square$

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

Fix $b \in \mathbb{Z}_{\ge 2}$, $n \in \mathbb{Z}_{\ge 1}$, **any** arc $\mathcal{C} = \pi([u, u + \delta)) \subset \mathbb{T}$ of length $0 < \delta \le b^{-n}$ (in particular any aligned base-$b$ length-$n$ cylinder $\mathcal{C} = \pi(I_w^{(b)})$, $w \in \Sigma_b^n$), any slot $1 \le j \le J(n)$, any realized prefix $\mathbf{p}_{< j} \in \mathcal{H}_{j-1}$, any subset pool $\mathcal{R} \subseteq \mathcal{R}_j(\mathbf{p}_{< j}) \subseteq \mathcal{P}_{k_j}(b)$, and **any** arbitrary real incoming offset $\alpha \in \mathbb{R}$. Substituting $\alpha$ in place of $\alpha_{j-1}(\mathbf{p}_{< j})$, define the compatible next-prime set
$$
\mathrm{Comp}_j(\mathcal{C}; \alpha, \mathbf{p}_{< j}, \mathcal{R}) := \left\{p \in \mathcal{R} : \exists (p_{j+1}, p_{j+2}, \dots) \text{ extending } (\mathbf{p}_{< j}, p) \text{ in } \Omega \text{ with } \pi\!\left(\alpha + b^{-S_{j-1}} \frac{b^{k_j - 1}}{p} + \mathrm{Tail}_j(\boldsymbol{\sigma})\right) \in \mathcal{C}\right\}
$$
(which at $\alpha = \alpha_{j-1}(\mathbf{p}_{< j})$ is $\mathrm{Comp}_j(\mathcal{C}; \mathbf{p}_{< j}, \mathcal{R}) := \mathrm{Comp}_j(\mathcal{C}; \alpha_{j-1}(\mathbf{p}_{< j}), \mathbf{p}_{< j}, \mathcal{R})$, the exact set of $p \in \mathcal{R}$ admitting a completion with $\pi(U_b(\boldsymbol{\sigma})) \in \mathcal{C}$).
1. **Universal bound across completed and unfinished slots:**
   $$
   \bigl|\mathrm{Comp}_j(\mathcal{C}; \alpha, \mathbf{p}_{< j}, \mathcal{R})\bigr| \;\le\; \min\!\Bigl(|\mathcal{R}|,\; b^{k_j - m_j(n) + 1}\Bigr). \tag{2.6}
   $$
2. **Sharpened completed-slot bound ($1 \le j \le J(n) - 1$, where $m_j(n) = k_j$):** For every completed slot $1 \le j \le J(n) - 1$,
   $$
   \bigl|\mathrm{Comp}_j(\mathcal{C}; \alpha, \mathbf{p}_{< j}, \mathcal{R})\bigr| \;\le\; \min\!\Bigl(|\mathcal{R}|,\; B_{\mathrm{comp}}(b, k_j)\Bigr) \;\le\; \min\bigl(|\mathcal{R}|,\, b\bigr), \tag{2.7}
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

Assume henceforth that **$j \ge 2$ and $k := k_j \ge 2$**. Then $S_{j-1} \ge S_1 \ge 1$ (with $S_{j-1} \ge 2$ when $b = 2$), $S_j = S_{j-1} + k \ge 3$, and $n \ge \min(n, S_j) = S_{j-1} + m_j(n) \ge S_{j-1} + 1 \ge 2$ (with $n \ge 3$ when $b = 2$). Put
$$
\tau^* := \begin{cases}
1, & \text{if } b \text{ is composite, or } k \ge 3, \text{ or } b \in \{p_1, \dots, p_{j-1}\}, \\
1 + b^{-2}, & \text{if } b \text{ is prime, } k = 2, \text{ and } b \notin \{p_1, \dots, p_{j-1}\}.
\end{cases}
$$
Notice that for every $p \in \mathcal{R}$, $\tau_j(\mathbf{p}_{< j}, p) \le \tau^*$ (when $k \ge 3$ and $b$ is prime, $b \in \mathcal{P}_2(b)$ has already appeared in $\mathbf{p}_{< j}$, so $\tau_j = 1$). By Lemma 2.1(1), every completion of $(\mathbf{p}_{< j}, p)$ satisfies $\mathrm{Tail}_j(\boldsymbol{\sigma}) \in \bigl(\frac{1}{b} b^{-S_j},\, \tau^* b^{-S_j}\bigr)$. Hence if $\pi(\alpha + x(p) + \mathrm{Tail}_j(\boldsymbol{\sigma})) \in \pi([u, u + \delta))$ with $\delta \le b^{-n}$, then $x(p) := b^{-S_{j-1}} \frac{b^{k - 1}}{p}$ must satisfy $\pi(x(p)) \in \pi((A, B))$, where
$$
A := u - \alpha - \tau^* b^{-S_j}, \qquad
B := u + b^{-n} - \alpha - \frac{1}{b} b^{-S_j}, \qquad
L := B - A = b^{-n} + \left(\tau^* - \frac{1}{b}\right) b^{-S_j}. \tag{2.9}
$$

**Step 1 (Absence of wraparound splitting on $E_j$ for all $j \ge 2$).** Every $p \in \mathcal{P}_k(b)$ satisfies $b^{k-1} \le p < b^k$, so $x(p)$ lies in the real interval $E_j := \bigl(b^{-(S_{j-1}+1)},\, b^{-S_{j-1}}\bigr]$, whose diameter is $(1 - \frac{1}{b}) b^{-S_{j-1}} \le \frac{b - 1}{b^2} \le \frac{1}{4}$ ($\forall b \ge 2$, $S_{j-1} \ge 1$). Meanwhile:
- For $b \ge 3$: $n \ge 2$ and $S_j \ge 3$ give $L \le b^{-2} + (1 - \frac{1}{b} + \frac{1}{b^2}) b^{-3}$ (note the coefficient $1 - \frac{1}{b} + \frac{1}{b^2} \in [\frac{7}{9}, 1)$ increases with $b$, whereas the product $(1 - \frac{1}{b} + \frac{1}{b^2}) b^{-3} < b^{-3}$ decreases: at $b = 3$, $L \le 3^{-2} + \frac{7}{9} \cdot 3^{-3} = \frac{34}{243}$, and for $b \ge 4$, $L < b^{-2} + b^{-3} \le \frac{1}{16} + \frac{1}{64} = \frac{5}{64} < \frac{34}{243} < \frac{3}{4}$).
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
Since $g^{-\frac{1}{2} c_{g, L, q}} = \exp(-\frac{1}{64 q^2 L}) < 1$, the series $\sum_{M = 1}^{\infty} \tilde{\mathbb{P}}(\exists w \in \Sigma_g^L : |f_M(X; I_w^{(g)}) - g^{-L}| > 1/q) < \infty$ converges. By the **First Borel–Cantelli Lemma**, the deviation exceeds $1/q$ for at most finitely many $M$ almost surely, so the event $\tilde{\Omega}_{g, L, q} := \bigl\{\limsup_{M \to \infty} \max_{w \in \Sigma_g^L} |f_M(X; I_w^{(g)}) - g^{-L}| \le 1/q\bigr\}$ satisfies $\tilde{\mathbb{P}}(\tilde{\Omega}_{g, L, q}) = 1$. Intersecting first over all $q \in \mathbb{Z}_{\ge 1}$ forces $\limsup_{M \to \infty} \max_{w \in \Sigma_g^L} |f_M(X; I_w^{(g)}) - g^{-L}| = 0$ (hence $\lim_{M \to \infty} f_M(X; I_w^{(g)}) = g^{-L}$ exists for all $w \in \Sigma_g^L$), and intersecting over the **countable** set of all $(g, L, q) \in \mathbb{Z}_{\ge 2} \times \mathbb{Z}_{\ge 1} \times \mathbb{Z}_{\ge 1}$ together with $\tilde{\Omega} \setminus \{X \in \mathbb{Q}\}$ gives $\tilde{\mathbb{P}}(\tilde{\Omega}_{\mathrm{abs}}) = 1$, where on $\tilde{\Omega}_{\mathrm{abs}}$ the **same** real $X$ is normal in every integer base $g \ge 2$.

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
   0 \;\le\; \Delta H_b(k) \;\le\; m_k \log_b Q_k = m_k \Bigl(\lfloor \sqrt{k} \rfloor - 1 + \log_b(b - 1)\Bigr) \;\le\; m_k \lfloor \sqrt{k} \rfloor \qquad \bigl(\text{strict } < m_k \lfloor \sqrt{k} \rfloor \text{ whenever } m_k \ge 1,\text{ i.e., } (b, k) \ne (2, 1)\bigr), \tag{3.4}
   $$
   and as $k \to \infty$ (where $m_k \ge 1$),
   $$
   m_k \Bigl(\lfloor \sqrt{k} \rfloor - \log_b k - O_b(1)\Bigr) \;\le\; \Delta H_b(k) \;<\; m_k \lfloor \sqrt{k} \rfloor, \qquad
   \lim_{k \to \infty} \frac{\Delta H_b(k)}{m_k \sqrt{k}} = 1, \qquad
   \frac{\Delta H_b(k)}{k \, m_k} \sim \frac{1}{\sqrt{k}} \to 0. \tag{3.5}
   $$
2. **All-cut uniform cylinder bound and almost-sure absolute normality under $\mathbb{P}_{\mathrm{rest}}$:** There exists a constant $C_b' > 0$ depending only on $b$ such that for **every** prescribed sequence of bucket orderings $(\prec_k)_{k \ge 1}$, **every** cut $n \ge 3$, and **every** arc $\mathcal{C} \subset \mathbb{T}$ of length $|\mathcal{C}| \le b^{-n}$,
   $$
   \mathbb{P}_{\mathrm{rest}}\bigl(\pi(U_b) \in \mathcal{C}\bigr) \;\le\; b^{-n + E_b^{\mathrm{rest}}(n)}, \qquad
   E_b^{\mathrm{rest}}(n) \;\le\; C_b' \, \frac{n}{\sqrt{\log n}} = o(n). \tag{3.6}
   $$
   Consequently, by Theorem 3.2(1), **$U_b(\boldsymbol{\sigma})$ is $\mathbb{P}_{\mathrm{rest}}$-almost surely absolutely normal** (normal in every integer base $g \ge 2$).
3. **General prefix-length dichotomy ($s_k = o(k)$ vs. linear $s_k = \max(1, \lfloor \theta k \rfloor)$):** Let $K = k_{J(n)} \asymp_b \log_b n$ be the active class at cut $n$. Splitting completed classes at $\lfloor K / 2 \rfloor$ bounds earlier classes $1 \le k < \lfloor K / 2 \rfloor$ by geometric decay $O_b(K b^{K / 2}) = O_b(\sqrt{n} \log n)$, so the same proof establishes $\mathbb{P}_{\mathrm{rest}}$-almost-sure absolute normality for **any** prefix schedule $1 \le s_k \le k$ satisfying $s_k = o(k)$, with
   $$
   E_b^{\mathrm{rest}}(n) = O_b\!\left(n \cdot \max_{\lfloor K / 2 \rfloor \le k \le K} \frac{s_k + \log k}{k}\right) = o(n).
   $$
   Conversely, for any **linear** prefix schedule $s_k = \max(1, \lfloor \theta k \rfloor)$ with fixed $\theta \in (0, 1]$, $\Delta H_b(k) \ge (\theta k - \log_b k - O_b(1)) m_k = (\theta - o(1)) k m_k$ charges $\theta k$ base-$b$ digits per draw plus logarithmic losses, degrading the cylinder upper bound to $b^{-(1 - \theta) n + O_b(n \log \log n / \log n)}$. At $\theta = 1$ ($s_k = k$), every bucket has $m_{k, u} \in \{0, 1\}$, $\Delta H_b(k) = \log_b(m_k!)$, and $\mathbb{P}_{\mathrm{rest}}$ collapses to the deterministic point mass on whichever fixed intra-class ordering of $\mathcal{P}_k(b)$ is induced by $(\prec_k)_{k \ge 1}$ (for example, reversing the two binary singleton buckets $3 \prec_2 2$ produces $(3, 2, \dots)$, whereas **canonical increasing numerical bucket order** yields natural prime order $U_b^{\mathrm{nat}}$).

*Proof.*
(1) *Upper bound (multinomial sum identity):* Because $\sum_{u \in \mathcal{U}_k(b)} m_{k, u} = m_k$ with $m_{k, u} \in \mathbb{N}$, the single multinomial coefficient $\frac{m_k!}{\prod_{u \in \mathcal{U}_k(b)} m_{k, u}!}$ is one nonnegative summand in the polynomial expansion
$$
\frac{m_k!}{\prod_{u \in \mathcal{U}_k(b)} m_{k, u}!} \;\le\; \sum_{\substack{(c_u)_{u \in \mathcal{U}_k(b)} \in \mathbb{N}^{Q_k} \\ \sum_u c_u = m_k}} \frac{m_k!}{\prod_{u \in \mathcal{U}_k(b)} c_u!} = \left(\sum_{u \in \mathcal{U}_k(b)} 1\right)^{m_k} = Q_k^{m_k}. \tag{3.7}
$$
Since $Q_k = (b - 1) b^{s_k - 1} < b^{s_k}$, taking $\log_b$ yields (3.4) for every $k \ge 1$ (with equality $0 = 0$ at $(b, k) = (2, 1)$ where $m_1 = 0$, and strict inequality whenever $m_k \ge 1$).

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
  where $A_K^* := e \, b^{K + 1} Q_K$ (note (3.9) holds for **every** prescribed bucket ordering $\prec_K$, including hostile empty-first or singleton-first orders where all buckets of size $\le b$ consume at most $b Q_K$ slots, and remains valid even when the right-hand side exceeds $1$ on early cuts). To bound $R \log_b(A_K^* / R)$ uniformly over **all** $1 \le R \le m_K$ for $K \ge 2$, split at $R_0 := b^K / K^2$:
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
2. **Decoupled slot-by-slot moving-offset control (resolution sensitivity and non-orbit scope):** Consider any fixed base $b \ge 2$, length $k \ge 1$, fixed offset $\Phi \in [0, 1)$, and free scaled tail envelope $\eta \in (b^{-(k+1)}, \tau^* b^{-k})$ (with $\tau^* = 1$ for $k \ge 3$ or composite $b$, and $\tau^* = 1 + b^{-2}$ otherwise). For $k = 1$ the pool has $|\mathcal{P}_1(b)| < b$; for $k \ge 2$ the reciprocals $b^{k-1}/p$ ($p \in \mathcal{P}_k(b)$) lie in $(1/b, 1]$ of diameter $1 - 1/b$. Mapping $\Phi + \frac{b^{k-1}}{p} + \eta \bmod 1$ into a **$k$-digit** target $[0, b^{-k})$ corresponds to an enlarged arc of width $L_k = (1 + \tau^* - b^{-1}) b^{-k} < 1/b$ for all $k \ge 2$, so only one integer translate meets $(1/b, 1]$, giving reciprocal span $< L_k$ and strict prime span $< b + b\tau^* - 1$, hence at most **$b$** primes (handling binary $k = 2$ directly since $|\mathcal{P}_2(2)| = 2 = b$). For a **$(k - 1)$-digit** target $[0, b^{-(k-1)})$: at $k = 2$ the pool itself has $|\mathcal{P}_2(b)| < b^2$, and for $k \ge 3$ the enlarged width $L_{k-1} = (b + \tau^* - b^{-1}) b^{-k} < 1/b$, giving a single translate, strict prime span $< b^2 + b\tau^* - 1$, and at most **$b^2$** primes *(concrete counterexample to a $b$ cap at $k - 1$ digits: at $b = 5, k = 3$ where $\tau^* = 1$, the six primes $97, 101, 103, 107, 109, 113 \in \mathcal{P}_3(5)$ have reciprocal span $\frac{25}{97} - \frac{25}{113} = \frac{400}{10961} < \frac{1}{25} = 5^{-2}$, so with free envelope value $\eta = \frac{1}{250} \in (5^{-4}, 5^{-3})$ and $\Phi = 1 - \frac{25}{113} - \eta$, all $6 > 5 = b$ primes land in $[0, 5^{-2})$, within the cap $b^2 = 25$)*. By contrast, if the offset is allowed to vary slot by slot with $j$ as $\tilde{\Phi}_{j-1} := \bigl\{-\frac{b^{k_j - 1}}{p_j}\bigr\} \in [0, 1)$, then at **every** slot $j$ with $k_j \ge 2$, the local remainder $y_j := \bigl\{\tilde{\Phi}_{j-1} + \frac{b^{k_j - 1}}{p_j} + b^{S_{j-1}} \mathrm{Tail}_j^{\mathrm{nat}}\bigr\}$ satisfies
   $$
   \tilde{\Phi}_{j-1} + \frac{b^{k_j - 1}}{p_j} \in \{0, 1\} \equiv 0 \pmod 1, \qquad
   0 \;<\; y_j = b^{S_{j-1}} \mathrm{Tail}_j^{\mathrm{nat}} \;<\; \left(1 + \frac{1}{b^2}\right) b^{-k_j} \;\le\; \frac{5}{4} b^{-k_j} \;<\; b^{-(k_j - 1)}. \tag{3.12}
   $$
   Hence the first $k_j$ base-$b$ digits of $y_j$ begin with at least $k_j - 1$ zeros; concatenating those $k_j$-digit slot outputs forms an artificial digit string with at most $J$ nonzero digits through length $S_J$, whose limiting digit-$0$ frequency is $1 \ne 1/b$. **Scope of this control:** the decoupled local remainders $(y_j)_{j \ge 1}$ need **not** come from a single real number's $b^{S_{j-1}}$-orbit — in natural binary order ($p_1 = 2, p_2 = 3, k_1 = k_2 = 2$), $y_1 = \mathrm{Tail}_1^{\mathrm{nat}} = \frac{1}{6} + \frac{1}{4} y_2$ satisfies $4 y_1 = \frac{2}{3} + y_2 \not\equiv y_2 \pmod 1$, contradicting $\{4 y_1\} = y_2$. Thus (3.12) rules out **only** slot-by-slot proof strategies that allow arbitrary offsets without enforcing the deterministic orbit-consistency recurrence.
3. **Exact concentration / counting step that fails for $U_b^{\mathrm{nat}}$ (first remaining gap):** Under the full law $\mathbb{P}$, conditioning on $\mathbf{p}_{< j}$ freezes $\Phi_{j-1}$ while $p_j$ still ranges uniformly over the remaining class pool of size $m_{k_j} - r_{\mathrm{cls}} + 1$ (where $r_{\mathrm{cls}}$ is the draw index inside $\mathcal{P}_{k_j}(b)$); under the restricted law $\mathbb{P}_{\mathrm{rest}}$, it ranges uniformly over the remaining bucket pool of size $m_{k_j, u} - r_{\mathrm{bkt}} + 1$ (where $r_{\mathrm{bkt}}$ is the draw index inside bucket $u$; e.g. at binary $k = 4$ the first full draw has size $2$ while either restricted bucket has size $1$). On each pool, $p \mapsto \Phi_{j-1} + \frac{b^{k_j - 1}}{p} \bmod 1$ has $k$-digit preimage multiplicity $\le b$. In natural prime order, there is no remaining random draw: the offsets obey the coupled recurrence $\Phi_j = \{b^{k_j}(\Phi_{j-1} + b^{k_j - 1}/p_j)\}$, and slot-start remainders $\{b^{S_{j-1}} U_b^{\mathrm{nat}}\}$ alone also do not automatically control all internal shifts inside length-$k_j$ blocks. Proving even base-$b$ normality of $U_b^{\mathrm{nat}}$ remains **`Open`**.

*Proof.* In (1), for each $1 \le i \le j - 1$, $S_{j-1} - S_{i-1} + k_i - 1 = (S_{j-1} - S_i) + 2 k_i - 1 \ge 1$ (with $\Phi_0 = 0$, and $p_i \mid b$ contributing $0 \bmod 1$ as in Theorem 1.1(1)), so Euclidean division of $b^{S_{j-1} - S_{i-1} + k_i - 1}$ by $p_i$ drops the integer quotient modulo $1$ and leaves (3.11). In (2), the $(b, k) = (5, 3)$ witness follows from $\frac{25}{97} - \frac{25}{113} = \frac{400}{10961} < \frac{400}{10000} = \frac{1}{25}$; for $\tilde{\Phi}_{j-1}$, $p_j \ne b$ gives $0 < \frac{b^{k_j - 1}}{p_j} < 1 \implies \tilde{\Phi}_{j-1} + \frac{b^{k_j - 1}}{p_j} = 1$, while $p_j = b$ gives $\frac{b}{b} = 1 \implies \tilde{\Phi}_{j-1} + 1 = 1$, and $1 + b^{-2} \le \frac{5}{4} < 2 \le b$ gives $(1 + b^{-2}) b^{-k_j} < b^{-(k_j - 1)}$; in binary natural order, $\mathrm{Tail}_1^{\mathrm{nat}} = 2^{-2} \cdot \frac{2}{3} + \mathrm{Tail}_2^{\mathrm{nat}} = \frac{1}{6} + \frac{1}{4}(2^2 \mathrm{Tail}_2^{\mathrm{nat}})$ gives $4 y_1 - y_2 = \frac{2}{3} \notin \mathbb{Z}$. Statement (3) records the exact scope boundary. $\square$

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
   \Bigl|\, |G_N(b)| - \Bigl[E_b^{\mathrm{comp}}(N) + \bigl(N - p_{\pi(N)} - 2 k_b(p_{\pi(N)}) + 1\bigr)_+\Bigr] \Bigr| \;\le\; 2 k_b(N). \tag{4.3}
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

Summing these $M + 1$ disjoint pieces yields (4.1). *(Concrete length-jump transition: in binary, $p_{11} = 31 \to p_{12} = 37$ has $k_{11} = 5 \to k_{12} = 6$, $e_{11} = 40$, and $\ell_{12} = 42$; uncovered site $41$ counts first as final gap $(41 - 40)_+ = 1$ at $N = 41$ and then as interior length-jump excess $(6 - 6 + 1)_+ = 1$ at $N = 42$, even though pure excess $((37 - 31) - 6)_+ = 0$.)*

(2) Since $0 \le (x + d)_+ - (x)_+ \le d$ for all $x \in \mathbb{Z}$ and $d = k_{m+1} - k_m \ge 0$, summing over $1 \le m \le M - 1$ telescopes to $0 \le \Delta_b^{\mathrm{len}}(M) \le \sum_{m=1}^{M-1} (k_{m+1} - k_m) = k_M - k_1 \le k_b(N) - 1 = \lfloor \log_b N \rfloor$.

(3) Every $m \le M - 1$ satisfies $p_{m+1} \le \ell_{m+1} \le \ell_M \le N$. Conversely, if $m \ge M + 1$ satisfies $p_{m+1} \le N$, then $\ell_m = p_m + k_m - 1 \ge N + 1$ gives $p_m \ge N + 2 - k_m$, so $p_{m+1} - p_m \le N - (N + 2 - k_m) = k_m - 2 < k_m + 1$ and $((p_{m+1} - p_m) - (k_m + 1))_+ = 0$ identically! Thus $E_b^{\mathrm{comp}}(N)$ differs from $\sum_{m=1}^{M-1} ((p_{m+1} - p_m) - (k_m + 1))_+$ by at most the single $m = M$ term (present iff $p_{M+1} \le N < \ell_{M+1} = p_{M+1} + k_{M+1} - 1$).
- If $p_{M+1} > N$: then $M = \pi(N)$ (since $p_M \le \ell_M \le N < p_{M+1}$), so $(N - e_M)_+ = (N - e_{\pi(N)})_+$ and $|G_N(b)| - [E_b^{\mathrm{comp}}(N) + (N - e_{\pi(N)})_+] = k_b(2) + \Delta_b^{\mathrm{len}}(M) \in [1, k_b(N)]$, whose absolute value is $\le k_b(N) \le 2 k_b(N)$.
- If $p_{M+1} \le N$ (so $p_{M+1} \le N \le \ell_{M+1} - 1 = p_{M+1} + k_{M+1} - 2$, including equality $N = \ell_{M+1} - 1$ as at $b = 2, N = 3$): then $M < \pi(N)$ with $e_{\pi(N)} \ge \ell_{\pi(N)} \ge \ell_{M+1} > N$, so $(N - e_{\pi(N)})_+ = 0$. Before taking positive parts, the signed difference between the final-gap argument $N - e_M = N - p_M - 2 k_M + 1$ and the $m = M$ pure-excess argument $(p_{M+1} - p_M) - (k_M + 1)$ is
  $$
  (N - e_M) - \bigl(p_{M+1} - p_M - k_M - 1\bigr) = N - p_{M+1} - k_M + 2 \in \bigl[2 - k_M,\; k_{M+1} - k_M\bigr],
  $$
  because $0 \le N - p_{M+1} \le k_{M+1} - 2$. Since $1 \le k_M \le k_{M+1} \le k_b(N)$, this signed difference has absolute value $\le \max(|2 - k_M|, k_{M+1} - k_M) \le k_b(N)$. By $1$-Lipschitzness $|(u)_+ - (v)_+| \le |u - v|$, $|(N - e_M)_+ - ((p_{M+1} - p_M) - (k_M + 1))_+| \le k_b(N)$; adding $k_b(2) + \Delta_b^{\mathrm{len}}(M) \le k_M \le k_b(N)$ gives total difference $\le 2 k_b(N)$, proving (4.3).

(4) By PNT, $\pi((1 + \varepsilon) X) > \pi(X)$ for every $\varepsilon > 0$ and large $X$, so $0 \le p_{\pi(X)+1} - p_{\pi(X)} = o(X)$ unconditionally. Hence both the single clipped final gap $(X - e_{\pi(X)})_+ \le p_{\pi(X)+1} - p_{\pi(X)} = o(X)$ and the single boundary summand $m = \pi(X)$ between $\sum_{p_m \le X}$ and $\sum_{p_{m+1} \le X}$ are $o(X)$, while $2 k_2(X) / X \to 0$, yielding (4.4). $\square$

---

### 4.2 Exact equivalence at $\lambda_{\mathrm{bin}} = 1/\log 2$ and historical audit of Cheer–Goldston and `arXiv:0809.2967v1`

Following D. Bazzanella, A. Languasco, and A. Zaccagnini, *Prime numbers in logarithmic intervals*, `arXiv:0809.2967v1` (17 Sep 2008), pp. 2–6, published in *Trans. Amer. Math. Soc.* **362** (2010), no. 5, 2667–2684 (eq. (4) for $\mathcal{B}_1(K)$, published (1.4), and Theorem 5, p. 6, for $\mathcal{A}_1(K)$), define for real $X \ge 2$ and $K > 1$:
$$
\mathcal{A}_1(K) := \bigl\{p \le X,\ p \in \mathbb{P} : (p, p + K] \cap \mathbb{P} = \emptyset\bigr\}, \qquad
\mathcal{B}_1(K) := \bigl\{m \in [1, X] \cap \mathbb{Z} : (m, m + K] \cap \mathbb{P} = \emptyset\bigr\}. \tag{4.5}
$$

#### Proposition 4.2 (Exact equivalence at $\lambda_{\mathrm{bin}} = 1/\log 2$ and shortfall of historical short-interval moment witnesses)
*Evidence label: `Paper proof` (unconditional; certified nine-decimal outward rational brackets for $\frac{1}{\log 2}$, Cheer–Goldston's $\frac{1977}{1727}$ as quoted by BLZ, and the witness endpoints of equations (6)–(9), (12)–(13) of `arXiv:0809.2967v1` verified in pure `Fraction` arithmetic in Check 6 of [`check_prime_order.py`](check_prime_order.py)).*

1. **Direct count comparison and three-way equivalence at $\lambda_{\mathrm{bin}} := \frac{1}{\log 2}$:** As $X \to \infty$ (with $\log_2 X = \frac{1}{\log 2} \log X$),
   $$
   \Bigl|\, \bigl|G_{\lfloor X \rfloor}(2)\bigr| - \bigl|\mathcal{B}_1(\log_2 X)\bigr| \,\Bigr| = O\!\left(\frac{X \log \log X}{\log X}\right) + o(X) = o(X), \qquad
   \underline{\delta}_2^{\mathrm{uncov}} = \liminf_{X \to \infty} \frac{\bigl|\mathcal{B}_1(\frac{1}{\log 2} \log X)\bigr|}{X}, \tag{4.6a}
   $$
   and for any $\lambda > 0$ and $h \in \mathbb{R}$ with $\lambda + h > 0$, $\bigl|\,|\mathcal{B}_1((\lambda + h)\log X)| - |\mathcal{B}_1(\lambda \log X)|\,\bigr| \le (|h| \log X + 1)\pi(X) + o(X) = (|h| + o(1)) X$. Consequently, the following three statements are unconditionally equivalent:
   - **(i)** $\underline{\delta}_2^{\mathrm{uncov}} > 0$;
   - **(ii)** $\liminf_{X \to \infty} \bigl|\mathcal{B}_1(\frac{1}{\log 2} \log X)\bigr| / X > 0$ (**equality at** $\lambda = \lambda_{\mathrm{bin}} = \frac{1}{\log 2}$);
   - **(iii)** there exist $\lambda_+ > \frac{1}{\log 2}$ and $c_+ > 0$ such that $\bigl|\mathcal{B}_1(\lambda_+ \log X)\bigr| \ge (c_+ - o(1)) X$ as $X \to \infty$ (which also forces $\liminf_{X \to \infty} |\mathcal{B}_1(\lambda_- \log X)| / X \ge \underline{\delta}_2^{\mathrm{uncov}} > 0$ for every $0 < \lambda_- \le \frac{1}{\log 2}$).
2. **Certified rational brackets against historical Cheer–Goldston and BLZ witnesses:**
   - **Required binary threshold:**
     $$
     \frac{1442695040}{10^9} \;<\; \lambda_{\mathrm{bin}} = \frac{1}{\log 2} \;<\; \frac{1442695041}{10^9}. \tag{4.6b}
     $$
   - **Cheer & Goldston (1987), *Trans. Amer. Math. Soc.* **304** (1987), 469–486, Theorem 3 (quoted via BLZ `arXiv:0809.2967v1`, pp. 4–5):** Working on $(X, 2X]$, Cheer and Goldston obtain endpoint $1 + \frac{1}{2 B}$; with the Fouvry–Grupp (1986) Bombieri–Davenport constant $B = 3.454 = \frac{1727}{500}$, this endpoint equals $\lambda_{\mathrm{CG}} := 1 + \frac{1}{2 B} = \frac{1977}{1727} \in \bigl(\frac{1144759698}{10^9}, \frac{1144759699}{10^9}\bigr)$ *(verified here through BLZ's comparison on pp. 4–5 rather than direct retrieval of the 1987 paper; as BLZ note on p. 5, second bullet, at $B = 1$ the Cheer–Goldston lower-density constant vanishes at equality $\lambda = 3/2$, so positive mass should only be asserted strictly below the endpoint)*.
   - **Bazzanella, Languasco, & Zaccagnini (`arXiv:0809.2967v1`, 2008 / *Trans. Amer. Math. Soc.* **362** (2010), 2667–2684), Theorem 3, eqs. (6)–(7), (10), (12)–(13) (published (1.6)–(1.7), (1.10), (1.12)–(1.13)):** Theorem 3 eq. (10) gives $|\mathcal{B}_1(\lambda \log X)| \ge (c_2(B, \lambda) - \varepsilon) X$ on the interval (13), with optimized endpoint minus $\varepsilon$ in **(12)** (whereas their eq. (11) is a second moment of prime gaps). Evaluating the right endpoint $\lambda_*(\Delta)$ of (12)–(13) via eqs. (6)–(7) at BLZ's reported rational witness $(\ell, \omega, \nu, B) = (12, \frac{2491}{2250}, \frac{666856}{10^6}, \frac{3454}{1000})$ certifies
     $$
     \frac{1145358745}{10^9} \;<\; \lambda_{\mathrm{BLZ}}^* \;<\; \frac{1145358746}{10^9}, \qquad
     \lambda_{\mathrm{bin}} - \lambda_{\mathrm{BLZ}}^* \;>\; \frac{297336294}{10^9} \;>\; 0.297336. \tag{4.7}
     $$
     For a fixed witness $(\ell, \omega, \nu)$, the squared numerator of $c_2(B, \lambda)$ in (10) vanishes at $\lambda = \lambda_{\mathrm{BLZ}}^*$, so positive density holds for $\lambda < \lambda_{\mathrm{BLZ}}^*$; this witness shortfall applies only to this evaluation of Theorem 3 and proves no obstruction. *(Note also that Theorem 5 of `arXiv:0809.2967v1`, p. 6, counts **prime** starts $|\mathcal{A}_1(\lambda \log X)| \gg X / \log X$ for fixed $\lambda < 2/B \approx 0.579038 < 1$, a different statistic.)*
   - **Conditional $k$-tuple witness (`arXiv:0809.2967v1`, pp. 4–5, eqs. (8)–(9), (12)–(13) under $k$-tuple assumption (18), $B = 1$):** At BLZ's conditional witness $(\ell, \omega, \nu, B) = (10, \frac{39943}{30000}, \frac{23435}{10^5}, 1)$, the right endpoint of (12)–(13) lies in $\bigl(\frac{1508146803}{10^9}, \frac{1508146804}{10^9}\bigr) > \frac{1}{\log 2}$, so any $\lambda \in (\frac{1}{\log 2}, 1.508146803]$ has $c_2(1, \lambda) > 0$ under (18) *(Poisson/Cramér heuristics predict $|\mathcal{B}_1(\lambda \log X)|/X \to e^{-\lambda}$, which at $\lambda = 1/\log 2$ evaluates to $e^{-1/\log 2} \approx 0.236290$)*.

*Proof.* For (1), let $N := \lfloor X \rfloor$. For any real $K = O(\log X)$ with $K \ge 1$, an integer $m \in [p_r, p_{r+1} - 1]$ ($1 \le r \le \pi(X) - 1$) satisfies $(m, m + K] \cap \mathbb{P} = \emptyset$ iff $m + \lfloor K \rfloor \le p_{r+1} - 1$, contributing $((p_{r+1} - p_r) - \lfloor K \rfloor)_+$ sites, while $m = 1$ and the last partial gap $[p_{\pi(X)}, N]$ contribute at most $1 + (p_{\pi(X)+1} - p_{\pi(X)}) = o(X)$ by PNT; thus $|\mathcal{B}_1(K)| = \sum_{p_r \le X} ((p_{r+1} - p_r) - \lfloor K \rfloor)_+ + o(X)$. Take $K = \log_2 X$. Discarding $p_r \le X / \log X$ changes both $\sum_{p_r \le X} ((p_{r+1} - p_r) - (k_2(p_r) + 1))_+$ and $\sum_{p_r \le X} ((p_{r+1} - p_r) - \lfloor \log_2 X \rfloor)_+$ by at most $\sum_{p_r \le X/\log X} (p_{r+1} - p_r) \le X/\log X + (p_{\pi(X/\log X)+1} - p_{\pi(X/\log X)}) = o(X)$. For every prime $p_r \in (X / \log X, X]$, $\log_2 X - \log_2 \log X < \log_2 p_r \le \log_2 X$ and $k_2(p_r) + 1 = 2 + \lfloor \log_2 p_r \rfloor$ imply $|(k_2(p_r) + 1) - \lfloor \log_2 X \rfloor| \le 3 + \log_2 \log X$. By $1$-Lipschitzness of $(\cdot)_+$, summing over the at most $\pi(X) = O(X/\log X)$ primes in $(X/\log X, X]$ bounds the difference by $\pi(X)(3 + \log_2 \log X) = O(X \log \log X / \log X) = o(X)$; combining with Theorem 4.1(3)–(4) proves (4.6a) and (i) $\Longleftrightarrow$ (ii). Changing $\lambda$ by $h$ changes $\lfloor (\lambda + h)\log X \rfloor - \lfloor \lambda \log X \rfloor$ by at most $|h| \log X + 1$, costing at most $(|h|\log X + 1)\pi(X) + o(X) = (|h| + o(1))X$; thus if $\underline{\delta}_2^{\mathrm{uncov}} = c > 0$, any $0 < h < c$ gives $\liminf_{X \to \infty} |\mathcal{B}_1((\frac{1}{\log 2} + h)\log X)| / X \ge c - h > 0$, proving (ii) $\implies$ (iii), while monotonicity of $|\mathcal{B}_1(K)|$ in $K$ gives (iii) $\implies$ (ii). Statement (2) is verified by exact rational arithmetic (since on $0 < \Delta < 1$ with $\nu < 1 - \frac{1}{2B}$, $\frac{\partial}{\partial \Delta}\bigl[\frac{1 - \nu\Delta}{1 - \Delta} + \frac{1 - \Delta}{2B}\bigr] = \frac{1 - \nu}{(1 - \Delta)^2} - \frac{1}{2B} > 0$, outward rational brackets on $\Delta_{\ell, \omega}(\nu)$ and $\widetilde{\Delta}_{\ell, \omega}(\nu)$ propagate monotonically to outward brackets on the right endpoint of (12)–(13)). $\square$

---

### 4.3 Limits of single record gaps, small clusters, and single-progression primorial translates

#### Proposition 4.3 (Why bounded record-gap clusters and single-progression primorial translates give zero lower density)
*Evidence label: `Paper proof` (unconditional).*

1. **Bounded or small gap clusters ($K(X) G_{\max}(X) = o(X)$):** Let $G_{\max}(X) := \max_{p_m \le X} (p_{m+1} - p_m)$. Any subfamily $\mathcal{S}(X) \subseteq \{m : p_m \le X\}$ of $K(X) := |\mathcal{S}(X)|$ gaps contributes to $\frac{1}{X} \sum_{p_m \le X} ((p_{m+1} - p_m) - (k_2(p_m) + 1))_+$ at most $\frac{K(X) G_{\max}(X)}{X}$, which vanishes whenever **$K(X) G_{\max}(X) = o(X)$** *(merely sublinear $K(X) = o(X)$ alone would not suffice without bounding $G_{\max}(X)$)*. Because $G_{\max}(X) = o(X)$ unconditionally by PNT — and $G_{\max}(X) \ll X^{0.525}$ by Baker, Harman, and Pintz (*Proc. London Math. Soc.* (3) **83** (2001), 532–562, Theorem 1) — any single record gap or bounded cluster $K(X) = O(1)$ contributes $o(1)$ (specifically $O(X^{-0.475})$ via Baker–Harman–Pintz), including the extremal lower-bound constructions $G_{\max}(X) \ge f(X) \frac{\log X \log_2 X \log_4 X}{(\log_3 X)^2}$ ($f(X) \to \infty$) of Maynard (*Ann. of Math.* **183** (2016), 915–933, `arXiv:1408.5110v2`, Theorem 1) and Ford–Green–Konyagin–Tao (*Ann. of Math.* **183** (2016), 935–974, `arXiv:1408.4505v2`, Theorem 1), and $G_{\max}(X) \gg \frac{\log X \log_2 X \log_4 X}{\log_3 X}$ of Ford–Green–Konyagin–Maynard–Tao (*J. Amer. Math. Soc.* **31** (2018), 65–105, `arXiv:1412.5029v3`, Theorem 1).
2. **Periodic translates of a single Erdős–Rankin primorial residue class:** Fix one residue class $m_0 \in \{0, 1, \dots, P(y) - 1\}$ modulo a primorial $P(y) := \prod_{p \le y} p$ certifying a composite run of length $H = H(X) \ge \frac{\log X}{\log 2}$ ($\gcd(m_0 + r, P(y)) > 1$ for $1 \le r \le H$). Restricting to actual composite runs starting in $[1, X]$, each run has length $H \le G_{\max}(X) = o(X)$ by PNT, and if $P(y) > X$ then no translate with $t \ge 1$ starts in $[1, X]$; in general, all translates $\{m_0 + t P(y) + r : t \ge 0,\ 1 \le r \le H\}$ starting in $[1, X]$ cover a proportion at most $\frac{H}{P(y)} + \frac{\min(H, G_{\max}(X))}{X}$. As recalled in FGKMT (`arXiv:1412.5029v3`, eq. (1.3) and following discussion, p. 4), Iwaniec's primorial Jacobsthal bound (*Demonstratio Math.* **11** (1978), 225–232) gives $H \le j(P(y)) - 1 \ll y^2$. Hence $H \ge \frac{\log X}{\log 2}$ forces $y \gg \sqrt{\log X} \to \infty$ while $P(y) = e^{(1 + o(1)) y}$ by PNT, giving $\frac{H}{P(y)} \ll y^2 e^{-(1 + o(1)) y} \to 0$ (and for $y = O(\log X)$, $H / X = O((\log X)^2 / X) \to 0$). **Scope limit:** this bound controls **one** residue class modulo $P(y)$ at scale $X$; it does **not** control a sieve average over a growing union of residue classes and shift patterns.
3. **Normalized-gap limit-point theorems vs. single fixed progressions:** Banks, Freiberg, and Maynard (*Proc. Lond. Math. Soc.* (3) **113** (2016), 515–539, `arXiv:1404.5094v2`), Pintz (`arXiv:1407.2213v2`), and Merikoski (*J. Lond. Math. Soc.* (2) **102** (2020), 99–124, `arXiv:1811.03008v3`) prove **limit-point / existence conclusions** for $(p_{n+1} - p_n) / \log p_n$; existence of infinitely many gaps near prescribed multiples of $\log p_n$ supplies neither an upper gap count nor positive lower density. Separately, any **one** fixed progression of modulus $P(y) = X^{\varepsilon + o(1)}$ ($y = \varepsilon \log X$ for fixed $\varepsilon > 0$) has at most $\lfloor X / P(y) \rfloor + 1 = O(1 + X / P(y))$ starts in $[1, X]$, so gaps of length $O(\log X)$ along one fixed progression contribute total length $O((1 + X / P(y)) \log X) = o(X)$ for every fixed $\varepsilon > 0$.

*Proof.* Each assertion is proved inline above. $\square$

---

### 4.4 Conditional binary deduction from Ding–Li–Zhang (`arXiv:2612.11137v2`, Theorem 1.4) and strict evidence boundary

**Primary external preprint audit (`External input`, checked 2026-12-20):**
Y. Ding, H. Li, and Z. Zhang, *Almost additive complements and cancellation between divisor sums of adjacent dimensions*, [`arXiv:2612.11137v2`](https://arxiv.org/pdf/2612.11137v2#page=4) `[math.NT]`, submitted 7 December 2026 (`v1`), revised 14 December 2026 (`v2`, 37 pp.), **Theorem 1.4** (p. 4, eq. (1.3)), with final deduction in **§7.3** (pp. 35–36) from the prime-centre average over $I_h = \{-h, \dots, -1, 1, \dots, h\}$ (Lemma 5.1, p. 24):
> *For every fixed $C > 0$ there are constants $c = c(C) > 0$ and $Y_2 = X_2(C)$, depending only on $C$, such that for every real $Y \ge Y_2$,*
> $$
> \#\bigl\{p_n \in (Y, 2 Y] : p_n - p_{n-1} > C \log p_n \text{ and } p_{n+1} - p_n > C \log p_n\bigr\} \;\ge\; c(C) \, \frac{Y}{\log Y}.
> $$

*(Ding–Li–Zhang also credit OpenAI, *Positive lower density of large prime gaps*, 25 September 2026 preprint, Theorem 1.1, for the sufficient one-sided predecessor $p_{n+1} - p_n > C \log p_n$ on a positive lower proportion of indices, and include an AI Use Disclosure on p. 36. **Source-verification limitations:** `arXiv:2612.11137v2` is an **unrefereed arXiv preprint** with no peer-reviewed journal publication. We directly verified the exact statement, quantifiers, endpoint convention $p_n \in (Y, 2Y]$ with $I_h = \{-h, \dots, -1, 1, \dots, h\}$ at $h = \lceil (C + 1) \log \lceil Y \rceil \rceil$, and the final log-weight-to-count step $\frac{1}{Y}\sum_{Y < p \le 2Y,\, p \in \mathcal{H}} \log p \ge \frac{1}{4 M_C} \implies |\mathcal{H} \cap \mathbb{P}| \gg_C Y / \log Y$ in §7.3, pp. 35–36; we have **not** independently re-proved its full adjacent-dimension divisor-sum sieve and correlation estimates in §§2–5 or replayed any external Lean development. Every conclusion below that uses `arXiv:2612.11137v2` Theorem 1.4 is therefore strictly labeled `Conditional` on that named `External input`.)*

#### Theorem 4.4 (Conditional positive binary uncovered density, base-$2$ nonnormality of $T_2$, and nonvacuous full-length transfer on $(P_2, R_2)$)
*Evidence label: `Conditional` (paper deduction resting on `External input` Ding–Li–Zhang `arXiv:2612.11137v2`, Theorem 1.4, unrefereed preprint, together with classical PNT and the proved finite/transfer machinery of Theorem 4.1, [Phase 78 Lemma 3.2(4)](../../phase78/Primes/README.md#L431), and [Phase 79 Lemma 3.1 & Theorem 3.2](../../phase79/Tails/README.md#L264)).*

Assume Theorem 1.4 of Ding, Li, and Zhang (`arXiv:2612.11137v2`, p. 4) at $C = 2$, with positive constant $c(2) > 0$ and threshold $Y_2 = X_2(2)$. Put
$$
c_{\mathrm{DLZ}} := \frac{c(2)}{2}\left(2 - \frac{1}{\log 2}\right) \;>\; 0 \qquad \left(\text{where } \frac{557304959}{10^9} \;<\; 2 - \frac{1}{\log 2} \;<\; \frac{557304960}{10^9}\right). \tag{4.8}
$$
Then:
1. **Positive full-length binary uncovered lower density across all large cuts:**
   $$
   \underline{\delta}_2^{\mathrm{uncov}} = \liminf_{N \to \infty} \frac{|G_N(2)|}{N} \;\ge\; c_{\mathrm{DLZ}} \;>\; 0. \tag{4.9}
   $$
2. **Base-$2$ nonnormality and positive lower extreme discrepancy of $T_2$:** For **every** fixed word length $L \ge 1$, the full-length binary truncated prime-block constant $T_2 = \sum_{p \in \mathbb{P}} B_2(p) 2^{-(p + 2 k_2(p) - 1)}$ satisfies
   $$
   \liminf_{N \to \infty} f_N(T_2; 0^L) \;\ge\; \underline{\delta}_2^{\mathrm{uncov}} \;\ge\; c_{\mathrm{DLZ}} \;>\; 0, \qquad
   D^-(T_2; 2) := \liminf_{N \to \infty} D_N(T_2; 2) \;\ge\; \underline{\delta}_2^{\mathrm{uncov}} \;\ge\; c_{\mathrm{DLZ}} \;>\; 0. \tag{4.10}
   $$
   In particular, choosing $L \ge 1$ with $2^{-L} < c_{\mathrm{DLZ}}$ yields $\liminf_{N \to \infty} f_N(T_2; 0^L) > 2^{-L}$, so **$T_2$ is nonnormal in base $2$** *(note: simple nonnormality at $L = 1$ would require $c_{\mathrm{DLZ}} > 1/2$ and is **not** claimed here)*.
3. **Nonvacuous symmetric conditional transfer on the original full-length binary pair $(P_2, R_2)$:** If **one** member $x \in \{P_2, R_2\}$ of $P_2 = \sum_{p \in \mathbb{P}} \frac{1}{p 2^p} = T_2 + R_2$ is normal in base $2$, then the **other** member $y$ is disjunctive in base $2$, satisfies $D^+(y; 2) \le 1 - \underline{\delta}_2^{\mathrm{uncov}} \le 1 - c_{\mathrm{DLZ}} < 1$ (hence $y \notin K_2$), and satisfies for every half-open interval $[u, v) \subseteq [0, 1)$ and every binary word $w \in \{0, 1\}^L$ ($L \ge 1$):
   $$
   c_{\mathrm{DLZ}} (v - u) \;\le\; \liminf_{N \to \infty} f_N\bigl(y; [u, v)\bigr) \;\le\; \limsup_{N \to \infty} f_N\bigl(y; [u, v)\bigr) \;\le\; 1 - c_{\mathrm{DLZ}} + c_{\mathrm{DLZ}} (v - u), \tag{4.11}
   $$
   $$
   c_{\mathrm{DLZ}} \, 2^{-L} \;\le\; \liminf_{N \to \infty} f_N(y; w) \;\le\; \limsup_{N \to \infty} f_N(y; w) \;\le\; 1 - c_{\mathrm{DLZ}} + c_{\mathrm{DLZ}} \, 2^{-L}. \tag{4.12}
   $$

*Proof.*
(1) Let $X \ge \max(2 Y_2, 128)$ be real, and set $Y := X / 2 \ge \max(Y_2, 64)$. Applying Ding–Li–Zhang Theorem 1.4 at $(C, Y) = (2, X/2)$ produces a set $\mathcal{Q}(X) \subseteq \mathbb{P} \cap (X/2, X]$ of cardinality $|\mathcal{Q}(X)| \ge c(2) \frac{X/2}{\log(X/2)}$ such that every $p_m \in \mathcal{Q}(X)$ satisfies $d_m := p_{m+1} - p_m > 2 \log p_m$. Because $k_2(p_m) + 1 = 2 + \lfloor \log_2 p_m \rfloor \le 2 + \frac{\log p_m}{\log 2}$ and $p_m > X / 2 \ge 64 = 2^6$, each $p_m \in \mathcal{Q}(X)$ satisfies
$$
(d_m - k_2(p_m) - 1)_+ \;\ge\; d_m - \frac{\log p_m}{\log 2} - 2 \;>\; \left(2 - \frac{1}{\log 2}\right) \log(X / 2) - 2 \;\ge\; 12 \log 2 - 8 \;>\; 0.317766 \;>\; 0.
$$
Every $p_m \in \mathcal{Q}(X)$ has $p_m \le X$ and is therefore included in the first sum $\sum_{p_m \le X}$ of (4.4) *(or, in the completed-gap sum $\sum_{p_{m+1} \le X}$ of (4.4), at most the single straddling prime $p_{\pi(X)}$ can have $p_m \le X < p_{m+1}$, leaving at least $|\mathcal{Q}(X)| - 1$ primes)*. Summing over $p_m \in \mathcal{Q}(X)$ gives
$$
\frac{1}{X} \sum_{p_m \le X} \Bigl((p_{m+1} - p_m) - \bigl(k_2(p_m) + 1\bigr)\Bigr)_+
\;\ge\; \frac{c(2)}{2 \log(X / 2)} \left[\left(2 - \frac{1}{\log 2}\right) \log(X / 2) - 2\right]
= c_{\mathrm{DLZ}} - \frac{c(2)}{\log(X / 2)}.
$$
Taking $\liminf_{X \to \infty}$ via (4.4) yields $\underline{\delta}_2^{\mathrm{uncov}} \ge c_{\mathrm{DLZ}} > 0$ (where $2 - \frac{1}{\log 2} \in (\frac{557304959}{10^9}, \frac{557304960}{10^9})$ by (4.6b)).

(2) By [Phase 78 Lemma 3.2(4)](../../phase78/Primes/README.md#L431) (`Phase78PrimeBlocks.uncovered_zero_run_card_ge`), for every fixed $L \ge 1$ and every $N \ge 1$, $N f_N(T_2; 0^L) \ge |G_N(2)| - (L - 1)(\pi(N) + 1)$. Dividing by $N$ and using $\pi(N) / N \to 0$ (PNT) gives $\liminf_{N \to \infty} f_N(T_2; 0^L) \ge \underline{\delta}_2^{\mathrm{uncov}} \ge c_{\mathrm{DLZ}}$. Since $T_2$ never terminates in $1^\infty$, $\{2^n T_2\} \in [0, 2^{-L})$ iff $d_{n+1}(T_2)\cdots d_{n+L}(T_2) = 0^L$, so $D_N(T_2; 2) \ge f_N(T_2; 0^L) - 2^{-L}$ for every $N, L \ge 1$; taking $\liminf_{N \to \infty}$ and letting $L \to \infty$ gives $D^-(T_2; 2) \ge \underline{\delta}_2^{\mathrm{uncov}} \ge c_{\mathrm{DLZ}} > 0$.

(3) By [Phase 79 Lemma 3.1(2)–(4)](../../phase79/Tails/README.md#L276), at every fixed integer margin $m \ge 1$ the trimmed uncovered start set $A_m(2)$ preserves the true lower density $\underline{d}(A_m(2)) = \underline{\delta}_2^{\mathrm{uncov}} \ge c_{\mathrm{DLZ}} > 0$, has boundary count $B_N(A_m(2)) \le 2(\pi(N) + 1) = o(N)$, and satisfies $2^n P_2 - 2^n R_2 = M_n + \eta_{n+1}$ with $M_n \in \mathbb{Z}$ and $0 \le \eta_{n+1} < \varepsilon_m = 2^{-(m+1)} \to 0$ for all $n \in A_m(2)$. Applying [Phase 79 Theorem 3.2 and Corollary 3.3](../../phase79/Tails/README.md#L315) with $\delta = c_{\mathrm{DLZ}} > 0$ yields (4.11), (4.12), disjunctivity, and $D^+(y; 2) \le 1 - c_{\mathrm{DLZ}} < 1$. $\square$

**Diagnostic finite measurements vs. conditional preprint input (strict evidence boundary):**
In Check 6 of [`check_prime_order.py`](check_prime_order.py), exact evaluation of (4.1) at $b = 2$ yields $|G_{1000}(2)| = 63$ ($6.30\%$), $|G_{10000}(2)| = 1{,}061$ ($10.61\%$), $|G_{50000}(2)| = 6{,}158$ ($12.316\%$, including final clipped gap $12$), and $|G_{100000}(2)| = 12{,}769$ ($12.769\%$, from $1{,}669$ positive-excess gaps, pure excess $12{,}760$, length-jump $\Delta_2^{\mathrm{len}} = 7 \le 16 = \lfloor \log_2 10^5 \rfloor$). Per [evidence rules](../../../docs/research-objectives.md#evidence-labels), these finite figures are **strictly diagnostic measurements** and establish no asymptotic density. Conversely, Theorem 4.4 is strictly separated as **`Conditional`** on the unrefereed preprint `arXiv:2612.11137v2` (Theorem 1.4), claims no unconditional peer-reviewed proof, leaves base-$2$ normality of $P_2$ and $R_2$ `Open`, and alters zero benchmark statuses.

---

## 5. Wave 3 Lean 4 formalization candidates and Hail replay record

### 5.1 Lean 4 formalization candidates for Wave 3 (`NormalityChecker/Phase80PrimeOrder.lean`)

Per [dispatch §Review and formalization](../../../docs/phase80-dispatch.md#review-and-formalization) (*"Start with A's finite window, C's branching bound and F's offset transfer... One owner per new NormalityChecker module. Reuse existing interfaces"*), no `.lean` file is edited in this package note. Below are the repaired self-contained finite statements over `ℕ`, `ℤ`, and `ℚ` (zero analytic axioms, reusing `NormalityChecker.Phase78PrimeBlocks.blockLen`) ready for Wave 3 kernel formalization; all statements below are **Wave 3 formalization specifications (not yet kernel-verified)**:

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
    for pairwise distinct primes (`tail.Nodup`), with `τ = 1 + 1/b^2` when `b ∈ tail`
    and `τ = 1` otherwise. -/
theorem finite_continuing_tail_bounds (b S_j : ℕ) (hb : 2 ≤ b)
    (tail : List ℕ) (hne : tail ≠ []) (hprime : ∀ q ∈ tail, Nat.Prime q)
    (hnodup : tail.Nodup) :
    let T : ℚ := ((List.range tail.length).map fun i =>
      let qi := tail[i]!
      let ki := blockLen b qi
      let Si := S_j + cumLen b (tail.take i)
      ((b : ℚ) ^ (ki - 1)) / ((qi : ℚ) * (b : ℚ) ^ Si)).sum
    let τ : ℚ := if b ∈ tail then 1 + 1 / (b : ℚ) ^ 2 else 1
    (1 / (b : ℚ)) * (1 / (b : ℚ) ^ S_j) < T ∧ T < τ * (1 / (b : ℚ) ^ S_j) := by
  sorry

/-- 3a. (C2) Finite reciprocal-arc prime span bound: if `b^(k-1) ≤ p₁ < p₂ < b^k` and
    `b^(k-1)/(p₁ * b^S_prev) - b^(k-1)/(p₂ * b^S_prev) < L`, then
    `(p₂ - p₁ : ℚ) < b^(S_prev + k + 1) * L`. -/
theorem reciprocal_arc_span_lt {b k S_prev p₁ p₂ : ℕ} {L : ℚ}
    (hb : 2 ≤ b) (hk : 1 ≤ k) (h1 : b ^ (k - 1) ≤ p₁) (h12 : p₁ < p₂) (h2 : p₂ < b ^ k)
    (hdiff : ((b : ℚ) ^ (k - 1)) / ((p₁ : ℚ) * (b : ℚ) ^ S_prev) -
             ((b : ℚ) ^ (k - 1)) / ((p₂ : ℚ) * (b : ℚ) ^ S_prev) < L) :
    ((p₂ - p₁ : ℕ) : ℚ) < (b : ℚ) ^ (S_prev + k + 1) * L := by
  sorry

/-- 3b. (C2) Circle-to-`ℝ` single-translate lifting (Lemma 2.2 Step 1): an interval `(e_lo, e_hi]`
    of length `≤ 1/4` cannot meet two distinct integer translates of an open interval `(A, A + L)`
    of length `0 < L < 3/4`. -/
theorem unique_int_translate_on_short_interval {e_lo e_hi A L y₁ y₂ : ℚ} {z₁ z₂ : ℤ}
    (hdiam : e_hi - e_lo ≤ (1 : ℚ) / 4) (hL0 : 0 < L) (hL : L < (3 : ℚ) / 4)
    (hy₁ : e_lo < y₁ ∧ y₁ ≤ e_hi) (hy₂ : e_lo < y₂ ∧ y₂ ≤ e_hi)
    (hz₁ : A + (z₁ : ℚ) < y₁ ∧ y₁ < A + L + (z₁ : ℚ))
    (hz₂ : A + (z₂ : ℚ) < y₂ ∧ y₂ < A + L + (z₂ : ℚ)) :
    z₁ = z₂ := by
  sorry

/-- 3c. (C2) Odd-integer finite-set cardinality from pairwise span `≤ W`. -/
theorem odd_finset_card_le_of_diam (S : Finset ℕ) (W : ℕ)
    (hodd : ∀ p ∈ S, p % 2 = 1)
    (hspan : ∀ p₁ ∈ S, ∀ p₂ ∈ S, p₁ ≤ p₂ → p₂ - p₁ ≤ W) :
    S.card ≤ W / 2 + 1 := by
  sorry

/-- 3d. (C2) Full slot-level compatible-prime cap over arbitrary offset `α : ℚ` (Lemma 2.2(1)–(2)),
    combining single-translate lifting (`3b`), reciprocal span (`3a`), and odd-prime counting (`3c`)
    for both completed slots (`S_prev + k < n`) and unfinished final slots (`S_prev < n`). -/
theorem compatible_prime_arc_card_le (b k S_prev n : ℕ) (u α : ℚ) (R : Finset ℕ)
    (hb : 2 ≤ b) (hk : 1 ≤ k) (hn : S_prev < n)
    (hslot : if b = 2 then k ≤ 2 ∨ 2 ≤ S_prev else k = 1 ∨ 1 ≤ S_prev)
    (hR : ∀ p ∈ R, Nat.Prime p ∧ b ^ (k - 1) ≤ p ∧ p < b ^ k) :
    let S_j := S_prev + k
    let m_jn := min n S_j - S_prev
    let τ : ℚ := if Nat.Prime b ∧ k = 2 then 1 + 1 / (b : ℚ) ^ 2 else 1
    let L : ℚ := 1 / (b : ℚ) ^ n + (τ - 1 / (b : ℚ)) / (b : ℚ) ^ S_j
    let A : ℚ := u - α - τ / (b : ℚ) ^ S_j
    let Comp := R.filter fun p => ∃ z : ℤ,
      A + (z : ℚ) < ((b : ℚ) ^ (k - 1)) / ((p : ℚ) * (b : ℚ) ^ S_prev) ∧
      ((b : ℚ) ^ (k - 1)) / ((p : ℚ) * (b : ℚ) ^ S_prev) < A + L + (z : ℚ)
    Comp.card ≤ min R.card (b ^ (k - m_jn + 1)) ∧
      (S_j < n → Comp.card ≤ min R.card (if b = 2 ∧ 3 ≤ k then 1 else b)) := by
  sorry

/-- 4. (C2) Pure `ℕ` falling-factorial lower bound `m^R * R! ≤ R^R * m.descFactorial R`. -/
theorem pow_mul_factorial_le_pow_mul_descFactorial (m R : ℕ) (hR : R ≤ m) :
    m ^ R * Nat.factorial R ≤ R ^ R * Nat.descFactorial m R := by
  sorry

/-- 5a. (C3) Comparable-resolution two-cell radix cover (Lemma 3.1(1)): when `b^n ≤ g^m < b^(n+1)`,
    every interval `[u, u + g^(-m)) ⊆ [0, 1)` is covered by the at-most-two aligned base-`b`
    length-`n` cells starting at `c = ⌊b^n * u⌋₊`. -/
theorem two_cell_radix_cover (b g m n : ℕ) (u : ℚ)
    (hb : 2 ≤ b) (hg : 2 ≤ g) (hlo : b ^ n ≤ g ^ m) (hhi : g ^ m < b ^ (n + 1))
    (hu0 : 0 ≤ u) (hu1 : u + 1 / (g : ℚ) ^ m ≤ 1) :
    let c : ℕ := ⌊(b : ℚ) ^ n * u⌋₊
    (c : ℚ) / (b : ℚ) ^ n ≤ u ∧
      u + 1 / (g : ℚ) ^ m ≤ min 1 (((c + 2 : ℕ) : ℚ) / (b : ℚ) ^ n) := by
  sorry

/-- 5b. (C3) Exact multinomial entropy-loss bound `m! ≤ card(U)^m * ∏_{u ∈ U} (c u)!`
    (including empty `U` via `0^0 = 1` and empty/singleton buckets). -/
theorem multinomial_entropy_loss_le_pow {α : Type*} [DecidableEq α]
    (U : Finset α) (c : α → ℕ) :
    Nat.factorial (∑ u ∈ U, c u) ≤ U.card ^ (∑ u ∈ U, c u) * ∏ u ∈ U, Nat.factorial (c u) := by
  sorry

/-- 6. (C4) Exact all-`N` uncovered site identity for any family of `M ≥ 1` closed intervals
    `[lo m, hi m]` with strictly increasing left and right endpoints and all `M` intervals active
    in `[1, N]` (`lo (M - 1) ≤ N`). -/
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

*(Implementation notes for Wave 3 kernel formalization:*
1. *In Target 2, `tail.Nodup` (or `tail.count b ≤ 1`) prevents repeated copies of `b` such as `b = 2, S_j = 0, tail = [2, 2]` where `T = 5/4 = τ`; finite telescoping leaves strict slack `b^{-(S_j + cumLen b tail)} > 0` even on singleton `[b]`, while the infinite limit in Lemma 2.1 retains the fixed positive margin $\delta_{i_0} > 0$ of the first ordinary prime $p_{i_0} \ne b$.*
2. *In Target 6, `ℕ` truncated subtraction `(lo (m + 1) - 1) - hi m` and `N - hi (M - 1)` matches `(·)_+` identically because `1 ≤ lo m` for all `m < M`; the inactive regime `M = 0` (`N < lo 0`) is handled separately by `(Finset.Icc 1 N \ ∅).card = N`, and when connecting Target 6 to `Phase78PrimeBlocks.uncovered_zero_run_card_ge`, clip right endpoints to `hi' m := min (hi m) N` so `U ⊆ Finset.Icc 1 N` and `U.card = N - ((Finset.Icc 1 N) \ U).card`.)*

---

### 5.2 Local and Hail replay commands and outcomes

From the repository root (or inside an isolated `/tmp/` directory containing `inputs.json`, `check_prime_order.py`, and `expected_output.txt`):

```sh
python3 -I -B notes/phase80/Primes/check_prime_order.py
python3 -I -B -O notes/phase80/Primes/check_prime_order.py
```

Both plain and `-O` runs exit with status `0` and produce `2916`-byte LF output matching [`expected_output.txt`](expected_output.txt) byte for byte (`SHA-256: 771212ceb01bb782f297f9a7b23b07b7beffe21d8a1b80c5268a24f4368edee4`), replayed on `Hail` (`Linux Hail 7.0.0-43-generic x86_64`, `Python 3.14.4`) over `ssh -o BatchMode=yes hail` inside a private `mktemp -d /tmp/p80C-w3-XXXXXXXX` workspace cleaned via `trap 'rm -rf -- "$d"' EXIT`:
- **Check 1:** Exact reduced denominators across $b \in \{2, 3, 4, 5, 6, 10, 12, 30\}$ ($864$ cuts including $J = 0$, $13{,}849$ prime-residue checks), $p = b$ and $p \mid b$ witnesses, duplicate-prime cancellation controls $W_2([3, 3]) = 40/3$ and $W_2([3, 3, 3]) = 56/1$, and four-series primorial match ($U_b, C_b^{\mathrm{rec}}, P_b, R_b$) at $X = 60$.
- **Check 2:** Exhaustive small-pool enumeration using open tail enclosures and modular cell deduplication (**upper bounds** on aligned cylinder hits) over $960$ binary histories ($k \in \{2, 3, 4, 5\}$, $S_{11} = 43$, $1 \le n \le 30$) and $720$ ternary histories ($k \in \{1, 2, 3\}$, $S_9 = 22$, $1 \le n \le 16$), direct enclosure-width $< b^{-n}$ and cell-index difference $\le 1$ guards, binary wrap witness ($p_1 = 2 \implies 7/6 < U_2 < 5/4$), repaired two-sided $p_1 = 3$ bounds ($206249/215040 < U_2 < 104521/107520 < 1$, including the $(3, 2, 7, 5)$ regression $U_2 < 103177/107520 < 29/30$), $p_1 = 3, p_2 = 2$ tail-exceedance witness ($1/4 < 163/560 < \mathrm{Tail}_1 < 5/16$), $U_3 < 47/54 < 1$, and $3{,}075$ `Nodup` finite-tail evaluations (plus the `[2, 2]` duplicate control $T = 5/4 = \tau$).
- **Check 3:** Exact uncountable-offset sliding-arc maximum on $\mathbb{T}$ across $329$ $(b, k, r, n)$ configurations using the full class pool $\mathcal{P}_k(b)$ at draws $1$ and (where $m_k \ge 2$) $2$, completed extras $1, 2$, and every $1 \le \ell \le k$ — exact for the Lemma 2.2 real-arc envelope (potentially conservative relative to extendible histories).
- **Check 4:** $223{,}364$ comparable-resolution cylinder covers ($\le 2$ cells, exhaustive for $m \le 5$ and sampled at $7$ boundary/interior indices for $6 \le m \le 12$) across six radix pairs, plus $42$ $(b, k)$ $\lfloor \sqrt{k} \rfloor$-prefix bucket partitions (including the empty-class edge case $(b, k) = (2, 1)$ where $0 \le \Delta H_2(1) = 0 \le 0$) and $150{,}650$ partial-multinomial cuts across $5$ bucket orderings (numerical, reverse-numerical, nondecreasing size / empty-and-singleton-first, nonincreasing size, and odd-before-even), verifying the finite multinomial ingredients of (3.8)–(3.9) (without claiming to test asymptotic rates).
- **Check 5:** $75$ natural-order incoming-offset modular identities and local cancellation checks across $b \in \{2, 3, 10\}$, the $(b, k) = (5, 3)$ adversarial fixed-offset span witness ($6 > 5 = b$ primes in $[0, 5^{-2})$ within $b^2 = 25$, vs. $\le 3 \le 5$ at $k$-digit resolution), the binary natural-order orbit-inconsistency identity $4 y_1 - y_2 = 2/3 \notin \mathbb{Z}$, and certified first digit divergences between $U_b^{\mathrm{nat}}$ and $C_b^{\mathrm{rec}}$ ($b = 2$: place $4$; $b = 3$: place $1$; $b = 10$: place $3$).
- **Check 6:** Exact all-$N$ gap-excess identity (4.1) and repaired $\le 2 k_b(N)$ sandwich (4.3) across $N = 1..5000$ and $b \in \{2, 3, 4, 10\}$, binary finite diagnostic checkpoints up to $X = 10^5$ (strictly non-asymptotic), and certified nine-decimal outward rational brackets for $1/\log 2$, Ding–Li–Zhang's $C = 2$ gap-excess multiplier $2 - 1/\log 2$ (plus positivity for $X \ge 128$), Cheer–Goldston ($1977/1727$), and `arXiv:0809.2967v1` Theorem 3 eq. (12) witnesses (unconditional vs. conditional $k$-tuple).

---

## 6. Wave 3 repair disposition against `reviews/phase80/C-review.md`

| Review item (`C-review.md`) | Finding summary | Wave 3 repair in `notes/phase80/Primes/` |
| --- | --- | --- |
| **C1** (lines 9, 46–52) | Restrict strict $\log_b D_J < S_J$ in ledger to $J \ge 1$; avoid empty previous class $b = K = 2$ at line 111; align `GF-33` log-size $\Theta(\log N)$ at line 25; delete unsupported `"Period ... exceeds shift"` at line 131. | Ledger C-1 restricts strict `< S_J` to $J \ge 1$ ($D_0 = 1, \log_b D_0 = 0 = S_0$); Prop. 1.2(2) takes $K \ge K_0(b)$ so $S_J \asymp_b b^K$ and $J \le M_K = O_b(S_J/\log S_J)$ even at the first slot of class $K$; Prior-work (2) states $\Theta_{b,p}(\log N)$; Table row for $U_b$ deletes the period claim. |
| **C2** (lines 10, 54–69) | Prefix $(3, 2, 7, 5)$ gives $U_2 < 103177/107520 < 29/30$ (and all $3$-first orders satisfy $U_2 < 1$); define arbitrary-offset compatibility explicitly at 205–207; replace $n = S_{j-1} + m_j(n)$ by $\ge$ at 232; justify $b \ge 3$ bound on $L$ at 247 since $1 - 1/b + 1/b^2$ increases with $b$. | Deleted false $29/30$ lower bound and restated failure of multiplier $1$ as uniform failure while $2 \notin \{p_1, \dots, p_j\}$, proving $\frac{206249}{215040} < U_2 < \frac{104521}{107520} < 1$ on $p_1 = 3$ and $U_2 < \frac{103177}{107520}$ on $(3, 2, 7, 5)$ (certified in Check 2); defined $\mathrm{Comp}_j(\mathcal{C}; \alpha, \mathbf{p}_{<j}, \mathcal{R})$ explicitly for $\alpha \in \mathbb{R}$; used $n \ge \min(n, S_j) = S_{j-1} + m_j(n)$ at 232; split $b = 3$ ($34/243$) vs. $b \ge 4$ ($< b^{-2} + b^{-3} \le 5/64 < 34/243$) at 247. |
| **C3a** (lines 11, 73) | First Borel–Cantelli gives eventual $\le 1/q$, hence $\limsup \le 1/q$ at 370 before intersecting over $q$. | Replaced $\lim_{M \to \infty}$ by $\limsup_{M \to \infty}$ in $\tilde{\Omega}_{g, L, q}$ and deduced existence of the zero limit after intersecting over $q \in \mathbb{Z}_{\ge 1}$. |
| **C3b** (lines 12, 75–77) | Strict $< m_k \lfloor \sqrt{k} \rfloor$ in (3.4) fails at $(b, k) = (2, 1)$ ($m_1 = 0$); clarify hostile bucket orders in (3.9); define sublinear max over $\lfloor K/2 \rfloor \le k \le K$, use $\max(1, \lfloor \theta k \rfloor)$ for linear schedules, and note arbitrary bucket order at $\theta = 1$. | Changed (3.4) to $\le m_k \lfloor \sqrt{k} \rfloor$ with strictness for $m_k \ge 1$ (tested at $(2, 1)$ and across $5$ bucket orders in Check 4); noted order-independence of (3.9); defined max over $\lfloor K/2 \rfloor \le k \le K$, used $s_k = \max(1, \lfloor \theta k \rfloor)$, and distinguished general fixed bucket order at $\theta = 1$ from canonical increasing order. |
| **C3c** (lines 13, 79–81) | Line 49 overstated open bases for `BC-48`; line 470 used false cap $b$ at $k - 1$ digits (counterexample $b = 5, k = 3$ with $6 > 5$ primes in $[0, 1/25)$); clarify artificial digit string, binary orbit inconsistency $4 y_1 = 2/3 + y_2$, and slot-by-slot scope. | Replaced $g \ne 10$ for `BC-48` by $g$ multiplicatively independent of $10$; repaired Prop. 3.4(2)–(3) with the $b^2$ cap for $k - 1$ digits vs. $b$ cap for $k$ digits, included the $(5, 3)$ six-prime counterexample and binary orbit defect $4 y_1 - y_2 = 2/3 \notin \mathbb{Z}$ (both verified in Check 5), and narrowed the control's scope to decoupled slot-by-slot arguments. |
| **C4** (lines 14, 18–45) | Incorporate Ding–Li–Zhang (`arXiv:2612.11137v2`, 14 Dec 2026, Theorem 1.4) with strict `External input` / `Conditional` hygiene; fix sandwich proof at 531; prove equality **at** $\lambda = 1/\log 2$; fix BLZ eqs. (6)–(10), (12)–(13) & (18), witness endpoint semantics, Cheer–Goldston attribution, and heuristic $e^{-1/\log 2} \approx 0.236290$; fix Prop. 4.3 ($K G_{\max} = o(X)$, no big-$O$ from lower bounds, $(\log_3 X)^2$ in Maynard/FGKT vs. $\log_3 X$ in FGKMT, Iwaniec pp. 225–232 & $H/X$ handling for single class, Merikoski `arXiv:1811.03008v3` & limit-point scope). | Repaired (4.3) to $\le 2 k_b(N)$ via signed-difference Lipschitzness; proved $||G_{\lfloor X \rfloor}(2)| - |\mathcal{B}_1(\log_2 X)|| = o(X)$ and full three-way equivalence at $\lambda = 1/\log 2$; corrected all BLZ citations, witness semantics, Cheer–Goldston attribution, $e^{-1/\log 2} \approx 0.236290$, and all three clauses of Prop. 4.3; added §4.4 Theorem 4.4 (`Conditional` on `External input` `arXiv:2612.11137v2` Theorem 1.4, unrefereed preprint) proving $\underline{\delta}_2^{\mathrm{uncov}} \ge \frac{c(2)}{2}(2 - \frac{1}{\log 2}) > 0$, base-$2$ nonnormality of $T_2$, and nonvacuous conditional transfer on $(P_2, R_2)$ with full source-verification limitations and zero benchmark changes. |
| **Lean targets** (lines 15, 85–95) | Target 2 rejected without `Nodup` (`[2, 2]` hits $\tau$); Target 3 docstring had $\le$ and lacked circle lifting / odd count / slot caps; Target 5 docstring claimed two-cell cover without stating it; Target 6 comment said `lo 0 ≤ N` instead of `lo (M - 1) ≤ N`. | Added `(hnodup : tail.Nodup)` to Target 2 (tested in Check 2); fixed Target 3a docstring and added `3b` (`unique_int_translate_on_short_interval`), `3c` (`odd_finset_card_le_of_diam`), and `3d` (`compatible_prime_arc_card_le`); split Target 5 into `5a` (`two_cell_radix_cover`) and `5b` (`multinomial_entropy_loss_le_pow`); updated Target 6 comment and added `M = 0` + interval-clipping notes. |
| **C5 checker** (lines 16, 98–106) | Check width $< b^{-n}$ / cell diff $\le 1$ at 395; test repaired $p_1 = 3$ lower bound & $(3, 2, 7, 5)$ regression and rename `max exact/bound`; narrow Check 2–5 scope descriptions; fix BLZ eq. references in Check 6. | Updated `check_prime_order.py` (0 `assert`, 0 `float`) with direct width/cell guards, $(3, 2, 7, 5)$ & two-sided $p_1 = 3$ bounds, `Nodup` tail checks, $(2, 1)$ & $5$ bucket orders, $(5, 3)$ span & orbit-defect checks, $\le 2 k_b(N)$ sandwich, $2 - 1/\log 2$ bracket, and BLZ eqs. (6)–(10), (12)–(13); regenerated LF `expected_output.txt` and replayed on Hail under `python3 -I -B` and `python3 -I -B -O`. |
