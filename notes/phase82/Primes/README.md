# Phase 82 · Package E: Prime-order entropy and deterministic correlations

*Research and proof note for Phase 82, Wave 1, Package E ([dispatch](../../../docs/phase82-dispatch.md#e--prime-order-entropy-and-deterministic-correlations), [Phase 81 baseline `GF-600` §5](../../phase81/Primes/README.md#5-strongest-adversarial-objection-and-next-decisive-test), [barrier `BA-321`](../../../docs/barriers.md#ba-321), [Phase 80 natural-order control `GF-595`](../../phase80/Primes/README.md), [finite Lean core](../../../NormalityChecker/Phase80PrimeOrder.lean)). Cross-model review is internal and is not independent human peer review. Finite prime-pool conditional Fourier enclosures, decoupled/Haar offset counts, and mixed Weyl evaluations below verify finite instances only and never serve as asymptotic evidence ([evidence rules](../../../docs/research-objectives.md#evidence-labels)). Zero benchmark statuses change.*

**Companion verification files in this folder:**
- [`.gitattributes`](.gitattributes) — LF enforcement for all files in `notes/phase82/Primes/` (`14` bytes, LF, SHA-256 `a79691a93b46e49ce460c26ef22afcc03d6eca1e63bf2edbc20e96159510f6c9`).
- [`inputs.json`](inputs.json) — deterministic finite verification parameters (`1605` bytes, LF, SHA-256 `e95b13e3758906390222c51723c7e49de39f4d926dbd84f74ba6c4646bb22317`).
- [`check_prime_entropy_correlations.py`](check_prime_entropy_correlations.py) — pure Python standard-library exact `int` and `fractions.Fraction` checker (`0` `assert` statements, `0` floating-point literals, `0` `float(...)` calls, `0` `ast.Div` `/` operations; executes byte-identically under `python3 -I -B` and `python3 -I -B -O`; `54196` bytes, `1174` lines, LF, SHA-256 `1a4826cb8b4e53b4824d0c30ba6af7da946a92846d4d6728bca61ba18302d764`).
- [`expected_output.txt`](expected_output.txt) — byte-for-byte reference output (`1803` bytes, LF, SHA-256 `efd922e6f8107be96ecef953c82ad3f5242c8b849ad9d1893b529f593f38afcf`).

---

## Summary of definitions, quantifier order, prior comparison, verdicts, and evidence labels

Fix construction radix $b = 2$ and prefix fraction $\alpha = 1/2$ (with comparison across $\alpha \in \{0, 1/2, 1\}$ in §3). Throughout, $\log$ denotes the natural logarithm, $\{t\} := t - \lfloor t \rfloor \in [0, 1)$, $\|t\|_{\mathbb{T}} := \min(\{t\}, 1 - \{t\}) \in [0, 1/2]$, $e(t) := \exp(2 \pi i t)$, $\mathbb{T} := \mathbb{R}/\mathbb{Z}$ with canonical projection $\pi : \mathbb{R} \to \mathbb{T}$ and Haar measure $\lambda_{\mathbb{T}}$, $T_g(x) := \{g x\}$ on $[0, 1)$, and $\Sigma_2 := \{0, 1\}$. Partition the rational primes $\mathbb{P} = \{2, 3, 5, \dots\}$ into binary digit-length classes ($k_2(n) := 1 + \lfloor \log_2 n \rfloor$):
$$
\mathcal{P}_k(2) := \bigl\{p \in \mathbb{P} : 2^{k-1} \le p < 2^k\bigr\}, \qquad m_k := \bigl|\mathcal{P}_k(2)\bigr|, \qquad M_K := \sum_{k = 1}^{K} m_k = \pi(2^K - 1) \quad (\mathcal{P}_1(2) = \emptyset,\ M_0 = M_1 = 0).
$$
At prefix fraction $\alpha = 1/2$, put $s_k := \lfloor k / 2 \rfloor$ and $y_k := 2^{k - s_k} = 2^{\lceil k / 2 \rceil}$. For each $k \ge 2$ ($s_k \ge 1$), partition $\mathcal{P}_k(2)$ into $Q_k := 2^{s_k - 1}$ consecutive $\lfloor k / 2 \rfloor$-prefix pools ($Q_k y_k = 2^{k - 1}$):
$$
\mathcal{U}_k^{1/2}(2) := \bigl[2^{s_k - 1},\, 2^{s_k}\bigr) \cap \mathbb{Z}, \qquad
\mathcal{P}_{k, u} := \mathcal{P}_k(2) \cap \bigl[u \, y_k,\; (u + 1) \, y_k\bigr), \qquad
m_{k, u} := \bigl|\mathcal{P}_{k, u}\bigr|.
$$
Equip $\Omega_{1/2} := \prod_{k = 2}^{\infty} \prod_{u \in \mathcal{U}_k^{1/2}(2)} \mathfrak{S}(\mathcal{P}_{k, u})$ with the product uniform measure $\mathbb{P}_{1/2} := \bigotimes_{k = 2}^{\infty} \bigotimes_{u \in \mathcal{U}_k^{1/2}(2)} \mathrm{Unif}\bigl(\mathfrak{S}(\mathcal{P}_{k, u})\bigr)$, traversing pools $(k, u)$ in increasing lexicographical order. Every $\boldsymbol{\sigma} \in \Omega_{1/2}$ induces an enumeration $(p_j(\boldsymbol{\sigma}))_{j \ge 1}$ of $\mathbb{P}$ with deterministic slot lengths $k_j = k_2(p_j)$ and cumulative digit offsets $S_j := \sum_{i = 1}^{j} k_i$ ($S_0 := 0$), defining the continuing reciprocal-prime sum, generating measure, compact support, and slot incoming offsets:
$$
U_2(\boldsymbol{\sigma}) := \sum_{j = 1}^{\infty} 2^{-S_{j - 1}} \frac{2^{k_j - 1}}{p_j(\boldsymbol{\sigma})}, \qquad
\mu_{1/2} := \mathrm{Law}_{\mathbb{P}_{1/2}}\bigl(\{U_2\}\bigr), \qquad
K_{1/2} := \mathrm{supp}(\mu_{1/2}) = \{U_2(\Omega_{1/2})\} \subset (0, 1),
$$
$$
\Phi_{j - 1}(\boldsymbol{\sigma}) := \bigl\{2^{S_{j - 1}} \alpha_{j - 1}(\boldsymbol{\sigma})\bigr\} = \left\{\sum_{i = 1}^{j - 1} \frac{2^{S_{j - 1} - S_{i - 1} + k_i - 1} \bmod p_i(\boldsymbol{\sigma})}{p_i(\boldsymbol{\sigma})}\right\} \in [0, 1) \cap \mathbb{Q} \qquad (\Phi_0 := 0).
$$

**Prior baseline entering Phase 82:**
1. **Exact $1 - \alpha$ ensemble dimension collapse vs. multi-radix $\dim_{\mathrm{FS}} \ge 1 - \alpha$ ([`GF-600`](../../phase81/Primes/README.md), [`BA-321`](../../../docs/barriers.md#ba-321)):** At $\alpha = 1/2$ and $b = 2$, Phase 81 proved $\underline{\dim}_H(\mu_{1/2}) = \overline{\dim}_H(\mu_{1/2}) = \underline{\dim}_P(\mu_{1/2}) = \overline{\dim}_P(\mu_{1/2}) = \dim_H(K_{1/2}) = \dim_P(K_{1/2}) = \underline{\dim}_B(K_{1/2}) = \overline{\dim}_B(K_{1/2}) = 1/2$, while $\mathbb{P}_{1/2}$-almost surely $U_2(\boldsymbol{\sigma}) \notin \mathbb{Q}$ and $1/2 \le \underline{h}_{\mathrm{blk}}(U_2(\boldsymbol{\sigma}); g) = \dim_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); g) \le \mathrm{Dim}_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); g) \le 1$ across all integer radices $g \ge 2$. `GF-600` §5 posed the central question investigated here: whether conditional post-pool Fourier decay over a bounded/growing frequency range on the Brun–Titchmarsh positive proportion of large pools lifts $\dim_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2)$ strictly above $1/2$.
2. **Full/sublinear permutation normality vs. natural-order decoupled controls ([`GF-595`](../../phase80/Primes/README.md), [`BA-316`](../../../docs/barriers.md#ba-316), [`GF-590`](../../phase78/Primes/README.md)):** Full intra-class permutations ($\alpha = 0$) and sublinear schedules $s_k = o(k)$ give $\mathbb{P}$-a.s. absolute normality ($\dim_{\mathrm{FS}} = 1$), truncated reciprocals $C_2^{\mathrm{rec}}$ are deterministically base-$2$ normal ($\dim_{\mathrm{FS}} = 1$) across all $\alpha \in [0, 1]$ despite $\overline{\dim}_B(\mathrm{supp}\,\nu_{1/2}^{\mathrm{rec}}) = 1/2$, and natural increasing prime order $U_2^{\mathrm{nat}}$ ($\alpha = 1$) reduces modulo $O_h(1/\log N)$ to the all-shift tail-free coupled Weyl average $\widetilde{\mathcal{W}}_N(h; U_2^{\mathrm{nat}})$ while remaining `Open`.

### Central question and separate verdicts across E1, E2, and E3

- **Central question ($b = 2, \alpha = 1/2$):** *Does the $\mathbb{P}_{1/2}$-typical continuing reciprocal-prime sum $U_2(\boldsymbol{\sigma})$ satisfy $\dim_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2) > 1/2$ strictly?*
  **Unconditional status:** **`Open`** ($\frac{1}{2} \le \dim_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2) \le 1$ $\mathbb{P}_{1/2}$-a.s., strictly separated from $\dim_H(\mu_{1/2}) = \overline{\dim}_B(K_{1/2}) = 1/2$).
  **What Phase 82 resolves unconditionally (`Paper proof`):**
  1. **(E1 proved):** Every nonempty pool $(k, u)$ factors conditionally as $\mathbb{E}_{\mathbb{P}_{1/2}}[e(h \Phi_{\mathrm{end}(k, u)}) \mid \mathcal{F}_{< (k, u)}] = e(h 2^{m_{k, u} k} \Phi_{\mathrm{start}(k, u)}) \Psi_{k, u}(h)$, where finite rational support in $\frac{1}{D_{k, u}}\mathbb{Z}/\mathbb{Z}$ forces exact $D_{k, u}$-periodicity $\Psi_{k, u}(q D_{k, u}) = 1$ and Parseval floor $\ge 1/m_{k, u}!$. Without any short-interval prime assumption, at least a positive constant fraction of pools in $\mathcal{U}_k^{1/2}(2)$ satisfy $m_{k, u} \asymp y_k / k$, and on **every** such large pool an inline 2-step Weyl-difference + Kusmin–Landau + Fejér proof establishes the explicit conditional Fourier contraction $|\Psi_{k, u}(h)| \le 1 - \frac{1}{484}(m_{k, u}/y_k)^2 \le 1 - c_1 / k^2$ across the **exponentially growing bandwidth** $1 \le |h| \le H_k := 2^{\lfloor k / 4 \rfloor}$ (a fortiori across every bounded frequency range).
  2. **(E2 obstruction & controls proved):** Bounded-frequency (and even sub-doubly-exponential-bandwidth) outgoing-pool-offset Fourier decay **cannot by itself** imply $\dim_{\mathrm{FS}} > 1/2$, all-cut shift entropy $> 1/2$, or binary digit balance. Specifically: (i) shift-$0$ ensemble all-cut Shannon entropy is capped at $\frac{1}{2} + O(1/\log n)$, while $T_2$-invariance caps $\mathrm{Dim}_{\mathrm{FS}} \le \overline{\dim}_B(K)$ only when $T_2(K) \subseteq K$ (which $K_{1/2}$ escapes already at shift $t = 1$); (ii) pool starts ($O(\sqrt{(\log N)/N})$) and slot starts ($O(1/\log N)$) have density zero, while intra-pool draw $q$ and internal shift $r$ dilate incoming pool frequencies to $h \cdot 2^{(q - 1) k + r}$; (iii) an explicit pool-boundary-uniform / intra-pool prefix-cancelling countermodel (**Control A2**) achieves **exact zero** pool-boundary Fourier modes across $0 < |h| < D$ while locking $\lfloor k/2 \rfloor - 2$ leading bits of every intra-pool slot $q \ge 2$ to `0` across all shifts and partial pools, pinning $\dim_{\mathrm{FS}} = \mathrm{Dim}_{\mathrm{FS}} = 1/2$; and (iv) the classwise-uniform rational control $\Phi^{\mathrm{haar}}$ (**Control B**) preserves its $2/3 \ne 1/2$ midpoint pool-cut skew and $100\%$ slot-start `0` bits deterministically on **every** realization $\boldsymbol{\sigma} \in \Omega_{1/2}$ (unlike $\alpha = 0$).
  3. **(E2 positive all-shift bridge proved):** Keeping **all shifts, partial pools, and partial classes**, an inline Fejér convolution + exact aligned-to-sliding min-entropy bridge proves that finite-bandwidth all-shift coupled Weyl control bounds $|f_N(U_2; 1) - 1/2|$ (nontrivially already at $H_0 = 8$) and every word frequency $|f_N(U_2; w) - 2^{-L}|$ with explicit spatial uncertainty $\frac{\sqrt{2}}{\sqrt{H_0 + 1}}$, scale-by-scale bandwidth $H(L) = \lceil 8 \cdot 4^{\beta L} \rceil$ forces $\dim_{\mathrm{FS}}(U_2; 2) \ge \beta > 1/2$, and extending E1's polynomial per-pool gap $1 - c_*/k^A$ to arbitrary coprime frequencies $\gcd(\xi, D_{k, u}) = 1$ (**Hypothesis $(\mathrm{UDG}_A)$**) forces $\mathbb{P}_{1/2}$-a.s. base-$2$ normality and **$\dim_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2) = \mathrm{Dim}_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2) = 1 > 1/2$**.
  4. **(E3 proved):** Isolating the retained-phase coupled mixed Weyl term $\mathcal{T}_{2, k, m}(h, r; \boldsymbol{\sigma})$ cleanly separates $\alpha = 0$ (exponential single-slot top-half shift decay $|\mathcal{K}_{2, k, 1}^{(0)}(h, r)| \le \frac{2}{\pi |h| 2^{r - 1}} + o_k(1)$ independent of $\Phi_{M_{k - 1}}$), $\alpha = 1/2$ (frozen top-half single-slot kernel $|\mathcal{K}_{2, k, 1}^{(1/2)}(h, r)| = 1 - O(|h| 2^{r - s_k}) \to 1$ for $0 \le r < s_k$, shifting cancellation entirely onto cross-pool history products), and $\alpha = 1$ (unit-modulus deterministic terms in $\mathcal{M}_{2, k}^{\mathrm{nat}}(h; r)$, where any finite-lag truncation of the incoming deterministic phase leaves a non-vanishing rational remainder of exact primorial denominator $\prod_{2 \le i \le j - d_0 - 1} p_i$).

| Sub-assignment | Verdict | Evidence label | Exact scope & first remaining gap |
| --- | --- | --- | --- |
| **E1 · Conditional outgoing-pool-offset Fourier law** ($b = 2, \alpha = 1/2$) | **Exact conditional factorization, $D_{k, u}$-periodicity / Parseval barrier, unconditional large-pool abundance, and explicit contraction $\|\Psi_{k, u}(h)\| \le 1 - \frac{1}{484}(m_{k, u}/y_k)^2 \le 1 - c_1/k^2$ for $1 \le \|h\| \le 2^{\lfloor k/4 \rfloor}$ PROVED** | `Paper proof` (+ `External input` Montgomery–Vaughan 1973 Brun–Titchmarsh per-pool upper bound) | Zero short-interval prime assumptions used. Elementary all-$k \ge 2$ Erdős binomial class lower bound $m_k \ge \frac{2^{k-1}}{3 k}$ proved inline; reverse-Markov gives $\ge \frac{\log 2}{24 - \log 2} > \frac{1}{35}$ large pools $\forall k \ge 3$ ($\ge 1/9$ asymptotically via PNT). Exact bandwidth $H_k = 2^{\lfloor k/4 \rfloor}$, spatial Fejér uncertainty $\frac{\sqrt{2}}{\sqrt{H + 1}}$, and degree-$2r$ Taylor horizon $2r \ll \sqrt{k/\log k}$ recorded. |
| **E2 · Implication and obstruction to all-cut entropy, $\dim_{\mathrm{FS}} > 1/2$, and named digit statistics** | **Shift-invariance dichotomy, dyadic-dilation obstruction, decoupled & classwise-uniform countermodels (`Control A2` pinning $\dim_{\mathrm{FS}} = 1/2$ despite zero pool-boundary modes; `Control B` invariant $2/3$ skew), AND positive all-shift Fejér / $(\mathrm{UDG}_A) \implies \dim_{\mathrm{FS}} = 1$ bridge PROVED** | `Paper proof` (obstructions, controls, & conditional bridge; `External input` BHV 2005 / Case–Lutz 2021 Thm. 4.9 for $\dim_{\mathrm{FS}} = \underline{h}_{\mathrm{blk}}$); unconditional $\dim_{\mathrm{FS}}(U_2; 2) > 1/2$ remains **`Open`** | Shift-$0$ ensemble all-cut Shannon entropy $= \frac{1}{2} + O(\frac{\log \log n}{\log n})$, whereas $T_2(K_{1/2}) \not\subseteq K_{1/2}$ at $t = 1$. Bounded-bandwidth pool-offset control + slot-start bounds fail to lift $\dim_{\mathrm{FS}} > 1/2$ (Control A2). Conversely, $(\mathrm{UDG}_A)$ across coprime $\gcd(\xi, D_{k, u}) = 1$ implies $\mathbb{P}_{1/2}$-a.s. base-$2$ normality and $\dim_{\mathrm{FS}} = 1$. *First remaining gap:* proving $(\mathrm{UDG}_A)$ for arbitrary dyadic exponents $2^R \bmod D_{k, u}$. |
| **E3 · Deterministic increasing order & retained-phase coupled mixed Weyl term** | **Exact retained-phase factorization across $\alpha \in \{0, 1/2, 1\}$, top-half frozen-kernel separation, and finite-lag primorial truncation barrier PROVED**; normality of $U_b^{\mathrm{nat}}$ remains **`Open`** | `Paper proof` (mixed-term comparison & lag barrier); `Open` (normality/irrationality of $U_b^{\mathrm{nat}}$) | $\alpha = 0$ achieves single-slot shift decay $O(\|h\|^{-1} 2^{-r})$ uniformly in $\Phi_{M_{k-1}}$; $\alpha = 1/2$ freezes top-half single-slot modulus to $1 - O(\|h\| 2^{r - s_k})$; $\alpha = 1$ requires all-shift deterministic cancellation of $\widetilde{\mathcal{W}}_N(h; U_2^{\mathrm{nat}})$ with full history retained. `BC-48` (base-$10$ normal; transcendence separate `Open`) kept strictly separate. |

### Claim-by-claim ledger

| ID | Claim | Evidence label | Exact domain & quantifier order | External inputs |
| --- | --- | --- | --- | --- |
| **E82-1** | Conditional outgoing-pool-offset recurrence $\Phi_{\mathrm{end}(k, u)} = \{2^{m k} \Phi_{\mathrm{start}(k, u)} + Z_{k, u}(\sigma_{k, u})\}$, exact factorization $\mathbb{E}_{\mathbb{P}_{1/2}}[e(h \Phi_{\mathrm{end}(k, u)}) \mid \mathcal{F}_{< (k, u)}] = e(h 2^{m k} \Phi_{\mathrm{start}(k, u)}) \Psi_{k, u}(h)$ with incoming-phase-invariant modulus $|\Psi_{k, u}(h)|$, exact $D_{k, u}$-periodicity $\Psi_{k, u}(h + D_{k, u}) = \Psi_{k, u}(h)$, $\Psi_{k, u}(q D_{k, u}) = 1$, and Cauchy–Schwarz Parseval floor $\frac{1}{D_{k, u}} \sum_{h = 0}^{D_{k, u} - 1} |\Psi_{k, u}(h)|^2 \ge \frac{1}{m_{k, u}!}$ precluding $\ell^1 / \ell^2 / c_0(\mathbb{Z})$ decay (Lemma 1.1). | `Paper proof` | $\forall k \in \mathbb{Z}_{\ge 2},\ \forall u \in \mathcal{U}_k^{1/2}(2),\ \forall h \in \mathbb{Z}$ | None |
| **E82-2** | Self-contained all-$k \ge 2$ Erdős central-binomial class prime lower bound $m_k \ge \frac{2^{k - 1}}{3 k}$, unconditional reverse-Markov large-pool abundance $\frac{|\mathcal{L}_k(\tau_k)|}{Q_k} \ge \frac{\log 2}{24 - \log 2} > \frac{1}{35}$ ($\forall k \ge 3$ at $\tau_k = \frac{y_k}{6 k}$, sharpening via PNT to $\ge \frac{1}{9}$ for $k \ge k_0$ at $\tau_k = \frac{2}{5 \log 2} \frac{y_k}{k}$), and inline 2-step Weyl-difference + Kusmin–Landau + Fejér proof that $|\Psi_{k, u}(h)| \le 1 - \frac{1}{484}(m_{k, u}/y_k)^2 \le 1 - c_1 / k^2$ uniformly across $1 \le |h| \le H_k := 2^{\lfloor k / 4 \rfloor}$ on all $u \in \mathcal{L}_k$, with explicit Taylor-degree horizon audit (Proposition 1.2, Theorem 1.3). | `Paper proof` | $\forall k \in \mathbb{Z}_{\ge 3}$ (abundance); $\forall k \ge k_1,\ \forall u \in \mathcal{L}_k,\ \forall 1 \le |h| \le 2^{\lfloor k / 4 \rfloor}$ (spectral gap) | Montgomery & Vaughan (1973, *Mathematika* **20**, Thm. 2, eq. (1.12), p. 121) for $m_{k, u} < \frac{2 y_k}{\log y_k}$; Montgomery & Vaughan (2007, Thm. 6.9, p. 179) only for asymptotic $1/9$ constant |
| **E82-3** | Exact shift-$0$ ensemble all-cut Shannon entropy rate $\frac{1}{n} H_2(U_2 \upharpoonright_n^{(2)}) = \frac{1}{2} + O(\frac{\log \log n}{\log n})$, universal shift-invariant upper cap $T_g(K) \subseteq K \implies \mathrm{Dim}_{\mathrm{FS}}(x; g) \le \overline{\dim}_B(K)$ ($\forall x \in K$) contrasted with $T_2(K_{1/2}) \not\subseteq K_{1/2}$ at shift $t = 1$, exact intra-pool dyadic frequency dilation $\xi(q, r; h) = h \cdot 2^{(q - 1) k + r}$, zero-density invariance of slot/pool starts, decoupled pool-prefix countermodel **Control A2** ($\dim_{\mathrm{FS}} = \mathrm{Dim}_{\mathrm{FS}} = 1/2$ across all cuts and partial pools despite exact zero pool-boundary modes $0 < |h| < D$), and $\Omega_{1/2}$-invariant midpoint pool-cut skew $\to 2/3 \ne 1/2$ of **Control B** ($\Phi^{\mathrm{haar}}$) vs. $\alpha = 0$ balance (Proposition 2.1, Theorem 2.2). | `Paper proof` | $\forall g \ge 2,\ \forall T_g\text{-invariant } K \subseteq [0, 1)$; $\forall \boldsymbol{\sigma} \in \Omega_{1/2}$ (Control B skew & bit-0 lock); $\mathbb{P}_{1/2}$-a.s. (Control A2 $\dim_{\mathrm{FS}} = 1/2$) | `GF-600` Theorems 1.2–1.3 & 2.2; BHV (2005, §5, Thms. 5.4 & 5.10) / Case–Lutz (`arXiv:2109.14574v1`, §4, Thm. 4.9) for $\dim_{\mathrm{FS}} = \underline{h}_{\mathrm{blk}}$, $\mathrm{Dim}_{\mathrm{FS}} = \overline{h}_{\mathrm{blk}}$ |
| **E82-4** | Inline all-shift Fejér convolution word-frequency bridge $|f_N(U_2; w) - 2^{-L}| \le \frac{\sqrt{2}}{\sqrt{H_0 + 1}} + \sum_{h = 1}^{H_0} \frac{2}{\pi h}(1 - \frac{h}{H_0 + 1}) |\widetilde{\mathcal{W}}_N(h; U_2)| + O_{H_0}(\frac{1}{\log N})$ (valid across all shifts, partial pools, and partial classes, giving non-trivial digit-`1` bounds already at $H_0 = 8$), exact finite min-entropy bridge $\frac{c_w^{\mathrm{al}}(v)}{q} \le L \frac{c_w^{\mathrm{sl}}(v)}{M}$ yielding $\dim_{\mathrm{FS}}(U_2; 2) \ge \beta > 1/2$ from scale-by-scale bandwidth $H(L) = \lceil 8 \cdot 4^{\beta L} \rceil$, and proof that **Hypothesis $(\mathrm{UDG}_A)$** ($\forall \gcd(\xi, D_{k, v}) = 1,\ |\Psi_{k, v}(\xi)| \le 1 - c_*/k^A$ on $v \in \mathcal{L}_k$) implies $\mathbb{P}_{1/2}$-a.s. base-$2$ normality and $\dim_{\mathrm{FS}}(U_2; 2) = \mathrm{Dim}_{\mathrm{FS}}(U_2; 2) = 1$ (Theorem 2.3). | `Paper proof` (unconditional proof of the bridge theorems and of the conditional implication $(\mathrm{UDG}_A) \implies \dim_{\mathrm{FS}} = 1$; $(\mathrm{UDG}_A)$ itself remains `Open`) | $\forall H_0 \ge 1,\ \forall L \ge 1,\ \forall w \in \Sigma_2^L,\ \forall N \ge 1$ (Fejér bridge); $\forall A, c_* > 0,\ (\mathrm{UDG}_A) \implies \mathbb{P}_{1/2}(D_N(U_2; 2) \to 0 \land \dim_{\mathrm{FS}}(U_2; 2) = 1) = 1$ | `GF-600` Thm. 2.2(2) ($\mathbb{P}_{1/2}(U_2 \notin \mathbb{Q}) = 1$) & Thm. 3.1(2) (uniform tail error); PNT via Prop. 1.2; BHV 2005 for $\dim_{\mathrm{FS}} = \underline{h}_{\mathrm{blk}}$ |
| **E82-5** | Retained-phase coupled mixed Weyl factorization $\mathbb{E}_{\mathbb{P}_\alpha}[\mathcal{T}_{2, k, m}(h, r) \mid \mathcal{F}_{< k}] = e(h 2^{(m - 1) k + r} \Phi_{M_{k - 1}}) \mathcal{K}_{2, k, m}^{(\alpha)}(h, r)$ comparing $\alpha = 0$ ($|\mathcal{K}_{2, k, 1}^{(0)}(h, r)| \le \frac{2}{\pi |h| 2^{r - 1}} + o_k(1)$), $\alpha = 1/2$ ($|\mathcal{K}_{2, k, 1}^{(1/2)}(h, r)| = 1 - O(|h| 2^{r - s_k})$ for $0 \le r < s_k$), and $\alpha = 1$ ($|\mathcal{K}_{2, k, m}^{(1)}(h, r)| = 1$), exact primorial-denominator barrier against any finite-lag truncation of $\Phi_{j - 1}^{\mathrm{nat}}$ in $U_2^{\mathrm{nat}}$, and zero-float, zero-assert, zero-`Div` checker [`check_prime_entropy_correlations.py`](check_prime_entropy_correlations.py) replayed byte-identically on Hail (Theorem 3.1, §4). | `Paper proof` (Theorem 3.1); `Finite certificate` (Checks 1–5); `Open` ($U_b^{\mathrm{nat}}$) | $\forall h \in \mathbb{Z} \setminus \{0\},\ \forall k \ge 2,\ \forall 1 \le m \le m_k,\ \forall 0 \le r < k$; finite checks over bounded ranges in [`inputs.json`](inputs.json) | PNT partial summation (`GF-600` Prop. 3.2(1)) for $k \to \infty$ limit of $\mathcal{K}_{2, k, 1}^{(0)}(h, r)$; Copeland & Erdős (1946) cited only for benchmark separation of `BC-48` |

---

## 1. Bounded-frequency conditional Fourier law of outgoing pool offsets (E1: E82-1, E82-2)

### 1.1 Exact conditional outgoing-offset factorization and finite rational-support periodicity barrier

Fix $k \ge 2$ and a pool $u \in \mathcal{U}_k^{1/2}(2)$ of cardinality $m := m_{k, u} \ge 0$, occupying consecutive global prime slots $j_{\mathrm{start}(k, u)}, \dots, j_{\mathrm{end}(k, u)}$ (when $m \ge 1$; when $m = 0$, the empty pool occupies zero slots and $\Phi_{\mathrm{end}(k, u)} := \Phi_{\mathrm{start}(k, u)}$). Write $\mathcal{F}_{< (k, u)}$ for the finite $\sigma$-algebra generated by all independent pool permutations $\sigma_{k', u'}$ preceding $(k, u)$ in lexicographical order; in particular, $\Phi_{\mathrm{start}(k, u)} := \Phi_{j_{\mathrm{start}(k, u)} - 1}$ is $\mathcal{F}_{< (k, u)}$-measurable, while $\sigma_{k, u} = (\pi_1, \dots, \pi_m) \sim \mathrm{Unif}(\mathfrak{S}(\mathcal{P}_{k, u}))$ is independent of $\mathcal{F}_{< (k, u)}$.

#### Lemma 1.1 (Exact conditional outgoing-pool-offset Fourier factorization and torsion periodicity floor)
*Evidence label: `Paper proof` (elementary modular arithmetic and finite harmonic analysis, zero external inputs; verified across $456$ incoming-offset factorizations, $83$ $(k, u, h)$ conditional norms, and exact $D_{7, 4} = 27{,}433{,}619$ periodicity in Check 2 of [`check_prime_entropy_correlations.py`](check_prime_entropy_correlations.py)).*

Fix $k \ge 2$ and $u \in \mathcal{U}_k^{1/2}(2)$ with $m = m_{k, u}$.
1. **Closed-form pool transition and conditional Fourier factorization:** If $m = 0$, $\Phi_{\mathrm{end}(k, u)} = \Phi_{\mathrm{start}(k, u)}$. If $m \ge 1$, iterating $\Phi_j = \{2^k(\Phi_{j - 1} + 2^{k - 1}/p_j)\}$ across the $m$ draws $\sigma_{k, u} = (\pi_1, \dots, \pi_m) \in \mathfrak{S}(\mathcal{P}_{k, u})$ yields
   $$
   \Phi_{\mathrm{end}(k, u)} = \left\{ 2^{m k} \, \Phi_{\mathrm{start}(k, u)} + Z_{k, u}(\sigma_{k, u}) \right\}, \qquad
   Z_{k, u}(\sigma) := \sum_{t = 1}^{m} \frac{2^{(m - t + 2) k - 1}}{\sigma(t)}. \tag{1.1}
   $$
   Consequently, for **every** integer frequency $h \in \mathbb{Z}$,
   $$
   \mathbb{E}_{\mathbb{P}_{1/2}}\Bigl[ e\bigl(h \, \Phi_{\mathrm{end}(k, u)}\bigr) \;\Big|\; \mathcal{F}_{< (k, u)} \Bigr]
   = \mathbb{E}_{\mathbb{P}_{1/2}}\Bigl[ e\bigl(h \, \Phi_{\mathrm{end}(k, u)}\bigr) \;\Big|\; \Phi_{\mathrm{start}(k, u)} \Bigr]
   = e\Bigl(h \, 2^{m k} \, \Phi_{\mathrm{start}(k, u)}\Bigr) \, \Psi_{k, u}(h), \tag{1.2}
   $$
   where
   $$
   \Psi_{k, u}(h) := \frac{1}{m!} \sum_{\sigma \in \mathfrak{S}(\mathcal{P}_{k, u})} e\bigl(h \, Z_{k, u}(\sigma)\bigr) \qquad (\Psi_{k, u}(h) := 1 \text{ when } m = 0) \tag{1.3}
   $$
   has conditional modulus $\bigl|\mathbb{E}_{\mathbb{P}_{1/2}}[e(h \Phi_{\mathrm{end}(k, u)}) \mid \Phi_{\mathrm{start}(k, u)}]\bigr| = \bigl|\Psi_{k, u}(h)\bigr|$ **independent of $\Phi_{\mathrm{start}(k, u)}$** (equal to $1$ whenever $m \in \{0, 1\}$).
2. **Finite rational support precludes full Fourier decay:** Define the odd pool denominator $D_{k, u} := \prod_{p \in \mathcal{P}_{k, u},\, p \ne 2} p \in \mathbb{Z}_{\ge 1}$ (so $D_{2, 1} = 3$, and $D_{k, u} = \prod_{p \in \mathcal{P}_{k, u}} p < 2^{k m}$ is odd for all $k \ge 3$). Every realization $\{Z_{k, u}(\sigma)\}$ lies in the finite torsion subgroup $\frac{1}{D_{k, u}}\mathbb{Z} \cap [0, 1)$ of order $D_{k, u}$, with support size $1 \le |\mathrm{supp}(\{Z_{k, u}\})| \le m!$. Hence:
   - $h \mapsto \Psi_{k, u}(h)$ is **periodic of period $D_{k, u}$** ($\Psi_{k, u}(h + D_{k, u}) = \Psi_{k, u}(h)$ for all $h \in \mathbb{Z}$), and **$\Psi_{k, u}(q D_{k, u}) = 1$ for every $q \in \mathbb{Z}$**;
   - Over every complete period of length $D_{k, u}$, Parseval's identity and Cauchy–Schwarz give
     $$
     \frac{1}{D_{k, u}} \sum_{h = 0}^{D_{k, u} - 1} \bigl|\Psi_{k, u}(h)\bigr|^2
     = \sum_{x \in \frac{1}{D_{k, u}}\mathbb{Z} \cap [0, 1)} \mathbb{P}_{1/2}\bigl(\{Z_{k, u}\} = x\bigr)^2
     \;\ge\; \frac{1}{\bigl|\mathrm{supp}(\{Z_{k, u}\})\bigr|} \;\ge\; \frac{1}{m!} > 0. \tag{1.4}
     $$
   In particular, $\lim_{|h| \to \infty} \Psi_{k, u}(h) = 0$ and $\sum_{h \in \mathbb{Z} \setminus \{0\}} |\Psi_{k, u}(h)|^p < \infty$ ($p < \infty$) fail identically for every finite pool.

*Proof.* (1) At $m = 0$ there are no draws. For $m \ge 1$, because $2^k \in \mathbb{Z}$ satisfies $\{2^k \{x\} + y\} = \{2^k x + y\}$ for all $x, y \in \mathbb{R}$, induction on $t = 1, \dots, m$ from $\Phi_0' := \Phi_{\mathrm{start}(k, u)}$ and $\Phi_t' = \{2^k \Phi_{t - 1}' + 2^{2k - 1}/\pi_t\}$ yields $\Phi_m' = \{2^{m k} \Phi_0' + \sum_{t = 1}^m 2^{(m - t) k} \cdot 2^{2k - 1}/\pi_t\} = \{2^{m k} \Phi_{\mathrm{start}(k, u)} + Z_{k, u}(\sigma_{k, u})\}$, proving (1.1). Since $\Phi_{\mathrm{start}(k, u)}$ is $\mathcal{F}_{< (k, u)}$-measurable and $\sigma_{k, u}$ is independent of $\mathcal{F}_{< (k, u)}$, $e(h \Phi_{\mathrm{end}(k, u)}) = e(h 2^{m k} \Phi_{\mathrm{start}(k, u)}) e(h Z_{k, u}(\sigma_{k, u}))$ integrates over $\sigma_{k, u}$ to (1.2), and $|e(h 2^{m k} \Phi_{\mathrm{start}(k, u)})| = 1$. When $m = 1$, $|\mathfrak{S}(\mathcal{P}_{k, u})| = 1$ gives $|\Psi_{k, u}(h)| = 1$.

(2) In (1.1), every exponent $(m - t + 2) k - 1 \ge 2 k - 1 \ge 3$ ($k \ge 2$), so any term with $\sigma(t) = 2$ (only at $k = 2$) equals $2^{(m - t + 2) \cdot 2 - 2} \in \mathbb{Z}$ and vanishes modulo $1$, while multiplying every odd-prime term $\sigma(t) \mid D_{k, u}$ by $D_{k, u}$ clears its denominator in $\mathbb{Z}$. Thus $D_{k, u} Z_{k, u}(\sigma) \in \mathbb{Z}$ for all $\sigma$, giving $\Psi_{k, u}(h + D_{k, u}) = \Psi_{k, u}(h)$ and $\Psi_{k, u}(q D_{k, u}) = 1$. Orthogonality $\frac{1}{D} \sum_{h = 0}^{D - 1} e(h(a - b)/D) = \mathbf{1}_{a \equiv b \pmod D}$ on $\mathbb{Z}/D_{k, u}\mathbb{Z}$ gives the first equality in (1.4), and $1 = \bigl(\sum_{x \in \mathrm{supp}} p_x\bigr)^2 \le |\mathrm{supp}| \sum_{x \in \mathrm{supp}} p_x^2$ with $|\mathrm{supp}| \le |\mathfrak{S}(\mathcal{P}_{k, u})| = m!$ completes (1.4). $\square$

---

### 1.2 Proven abundance of large pools without short-interval prime assumptions

Note why short-interval prime asymptotics **must not** be assumed on individual pools $\mathcal{P}_{k, u}$: at $x = u y_k \in [2^{k - 1}, 2^k)$, the pool width is $y_k = 2^{\lceil k / 2 \rceil} \asymp x^{1/2}$, where even under the Generalized Riemann Hypothesis the classical error term $O(x^{1/2} \log x)$ exceeds the expected main term $y_k / \log x \asymp x^{1/2} / \log x$ (and small/singleton pools genuinely occur at finite $k$, e.g. $m_{6, 4} = m_{6, 6} = 1$ at $k = 6$ and $m_{8, 13} = 2$ with $|\Psi_{8, 13}(1)| \in [0.999958, 0.999959]$ in Check 2). Instead, we establish unconditional abundance of large pools across $\mathcal{U}_k^{1/2}(2)$ from full-dyadic-interval prime counts plus Brun–Titchmarsh's upper bound.

#### Proposition 1.2 (Self-contained dyadic class lower bound and unconditional reverse-Markov abundance of large pools)
*Evidence label: `Paper proof` (clause (1) and the reverse-Markov identity in (2) use zero external inputs; the per-pool upper cap in (2) cites Montgomery & Vaughan 1973, Theorem 2, eq. (1.12), p. 121 as `External input`, with PNT used only for the asymptotic $1/9$ sharpening; verified across $2 \le k \le 18$ and $765$ pools in Check 1 of [`check_prime_entropy_correlations.py`](check_prime_entropy_correlations.py)).*

1. **Elementary all-$k \ge 2$ dyadic prime lower bound:** For **every** integer $k \ge 2$, the full binary class $\mathcal{P}_k(2) = [2^{k - 1}, 2^k) \cap \mathbb{P}$ satisfies
   $$
   m_k \;\ge\; \frac{2^k}{6 \, k} = \frac{1}{3} \, \frac{2^{k - 1}}{k}, \qquad \text{so the mean pool size } \overline{m}_k := \frac{m_k}{Q_k} = \frac{m_k}{2^{k - 1}} \, y_k \;\ge\; \frac{y_k}{3 \, k}. \tag{1.5}
   $$
2. **Unconditional positive proportion of large pools ($\forall k \ge 3$ and $k \to \infty$):** For every $k \ge 3$ and every $u \in \mathcal{U}_k^{1/2}(2)$, the pool $\mathcal{P}_{k, u}$ satisfies
   $$
   m_{k, u} \;<\; \frac{2 \, y_k}{\log y_k} = \frac{2 \, y_k}{(k - s_k) \log 2} \;\le\; \frac{4}{\log 2} \, \frac{y_k}{k}. \tag{1.6}
   $$
   Defining the large-pool set $\mathcal{L}_k(\tau) := \bigl\{u \in \mathcal{U}_k^{1/2}(2) : m_{k, u} \ge \tau\bigr\}$, **every** $k \ge 3$ satisfies at threshold $\tau_k^{(0)} := \frac{y_k}{6 k}$:
   $$
   \frac{\bigl|\mathcal{L}_k(\tau_k^{(0)})\bigr|}{Q_k} \;\ge\; \frac{\frac{1}{3} - \frac{1}{6}}{\frac{4}{\log 2} - \frac{1}{6}} = \frac{\log 2}{24 - \log 2} \;>\; \frac{1}{35} \;>\; 0. \tag{1.7}
   $$
   Moreover, by the Prime Number Theorem on the full dyadic interval $[2^{k - 1}, 2^k)$ ($m_k = \frac{2^{k - 1}}{k \log 2}(1 + o(1))$), there exists $k_0 \ge 3$ such that for all $k \ge k_0$, setting $\tau_k := \frac{2}{5 \log 2} \frac{y_k}{k}$ gives $\overline{m}_k \ge 2 \tau_k$ and
   $$
   \frac{\bigl|\mathcal{L}_k(\tau_k)\bigr|}{Q_k} \;\ge\; \frac{\frac{4}{5 \log 2} - \frac{2}{5 \log 2}}{\frac{4}{\log 2} - \frac{2}{5 \log 2}} = \frac{1}{9}. \tag{1.8}
   $$

*Proof.*
(1) First verify Erdős–Kalmár's primorial bound $\prod_{p \le X} p \le 4^{X - 1}$ for all integers $X \ge 2$ by induction on $X$: it holds at $X = 2$ ($2 \le 4^1$) and passes from $X - 1$ to even $X \ge 4$ trivially ($X \notin \mathbb{P}$); for odd $X = 2 r + 1 \ge 3$, every prime in $(r + 1, 2 r + 1]$ divides $\binom{2 r + 1}{r} = \binom{2 r + 1}{r + 1} \le \frac{1}{2} 2^{2 r + 1} = 4^r$, so $\prod_{p \le 2 r + 1} p \le (\prod_{p \le r + 1} p) 4^r \le 4^r \cdot 4^r = 4^{2 r}$.

Now let $k \ge 13$ and put $N := 2^{k - 1} \ge 4096$ ($2 N = 2^k$ is composite). Since $\sum_{j = 0}^{2 N} \binom{2 N}{j} = 4^N$ has $2 N + 1$ summands maximized at $j = N$ (with $\binom{2N}{0} + \binom{2N}{2N} = 2 < \binom{2N}{N}$), we have $\binom{2 N}{N} \ge \frac{4^N}{2 N} = 2^{2^k - k}$. In the prime factorization of $\binom{2 N}{N}$:
- By Legendre's formula $\nu_p\bigl(\binom{2 N}{N}\bigr) = \sum_{i \ge 1} \bigl(\lfloor 2 N / p^i \rfloor - 2 \lfloor N / p^i \rfloor\bigr)$ with each summand in $\{0, 1\}$ vanishing for $p^i > 2 N$, every prime $p \le 2 N$ satisfies $p^{\nu_p(\binom{2 N}{N})} \le 2 N = 2^k$.
- Every prime $p > \sqrt{2 N}$ has $p^2 > 2 N$, so $\nu_p\bigl(\binom{2 N}{N}\bigr) \in \{0, 1\}$.
- Every prime $p \in \bigl(\frac{2}{3} N, N\bigr]$ satisfies $2 \le \frac{2 N}{p} < 3$ and $1 \le \frac{N}{p} < \frac{3}{2}$, so $\lfloor 2 N / p \rfloor - 2 \lfloor N / p \rfloor = 2 - 2 = 0$, contributing factor $1$.

Splitting primes dividing $\binom{2 N}{N}$ into $p \le \sqrt{2 N}$ (at most $\sqrt{2 N} = 2^{k/2}$ primes, each contributing $\le 2^k$), $\sqrt{2 N} < p \le \frac{2}{3} N$ (product $\le \prod_{p \le \lfloor 2 N / 3 \rfloor} p \le 4^{2 N / 3} = 2^{\frac{2}{3} \cdot 2^k}$), and $N < p < 2 N$ (at most $m_k$ primes, each $< 2^k$) gives
$$
2^{2^k - k} \;\le\; \binom{2 N}{N} \;\le\; (2^k)^{2^{k / 2}} \cdot 2^{\frac{2}{3} \cdot 2^k} \cdot (2^k)^{m_k}
\;\implies\; k \, m_k \;\ge\; \frac{1}{3} 2^k - k \, 2^{k / 2} - k.
$$
For $k \ge 13$, $(2^k - 6 k)^2 \ge 36 k^2 2^k$ holds (at $k = 13$, $(8192 - 78)^2 = 65{,}836{,}996 > 49{,}836{,}032 = 36 \cdot 169 \cdot 8192$, and for $k \ge 13$ dividing by $2^{2k}$ gives $(1 - 6 k 2^{-k})^2$ increasing while $36 k^2 2^{-k}$ decreases), so $\frac{1}{3} 2^k - k 2^{k/2} - k \ge \frac{1}{6} 2^k$. For $2 \le k \le 12$, direct finite inspection (certified in Check 1 across $2 \le k \le 18$) gives $k m_k \ge 2^{k - 1} > \frac{1}{6} 2^k$ in every class (e.g. $k = 2: 4 \ge 2$; $k = 4: 8 \ge 8$; $k = 12: 12 \cdot 255 = 3060 \ge 2048$). Since $Q_k y_k = 2^{k - 1}$, $\overline{m}_k = m_k / Q_k \ge \frac{y_k}{3 k}$, proving (1.5).

(2) For $k \ge 3$ and $u \in \mathcal{U}_k^{1/2}(2) = [2^{s_k - 1}, 2^{s_k})$, put $x_{k, u} := u y_k - 1 \ge 2^{k - 1} - 1 \ge 3 > 0$; since $y_k = 2^{\lceil k/2 \rceil} \ge 4 > 1$ and $\mathcal{P}_{k, u} = (x_{k, u}, x_{k, u} + y_k] \cap \mathbb{P}$, Montgomery & Vaughan (1973, *Mathematika* **20**, 119–134, Theorem 2, eq. (1.12), p. 121) together with $k - s_k = \lceil k/2 \rceil \ge k / 2$ give (1.6). For any real cap $M_k \ge \max_u m_{k, u}$ and threshold $0 < \tau < \overline{m}_k$,
$$
\overline{m}_k = \frac{1}{Q_k} \sum_{u \notin \mathcal{L}_k(\tau)} m_{k, u} + \frac{1}{Q_k} \sum_{u \in \mathcal{L}_k(\tau)} m_{k, u}
\;\le\; \tau \left(1 - \frac{|\mathcal{L}_k(\tau)|}{Q_k}\right) + M_k \frac{|\mathcal{L}_k(\tau)|}{Q_k}
\;\implies\; \frac{|\mathcal{L}_k(\tau)|}{Q_k} \;\ge\; \frac{\overline{m}_k - \tau}{M_k - \tau}.
$$
Taking $M_k = \frac{4}{\log 2} \frac{y_k}{k}$ and $\overline{m}_k \ge \frac{y_k}{3 k}, \tau = \frac{y_k}{6 k}$ gives (1.7) (since $\log 2 > 0.693 \implies \frac{24 - \log 2}{\log 2} < \frac{23.31}{0.693} < 35$); by PNT (Montgomery & Vaughan 2007, Theorem 6.9, p. 179), $\overline{m}_k \sim \frac{1}{\log 2} \frac{y_k}{k} > \frac{4}{5 \log 2} \frac{y_k}{k}$ for $k \ge k_0$, yielding (1.8). $\square$

---

### 1.3 Self-contained quantitative conditional Fourier bound, exact bandwidth, and Taylor horizon

We now bound $|\Psi_{k, u}(h)|$ on every large pool $u \in \mathcal{L}_k$ across $1 \le |h| \le H_k := 2^{\lfloor k / 4 \rfloor}$ with every exponential-sum and discrepancy constant proved inline.

#### Theorem 1.3 (Quantitative conditional Fourier contraction on large pools across $1 \le |h| \le 2^{\lfloor k / 4 \rfloor}$)
*Evidence label: `Paper proof` (self-contained proof of (1.9)–(1.13) requiring zero external exponential-sum inputs; clause (4) combines (1.12) with Proposition 1.2; component inequalities verified in Check 2 of [`check_prime_entropy_correlations.py`](check_prime_entropy_correlations.py)).*

Fix $k \ge 3$, put $N_k := 2^{2k - 1}(2^k - 1)$ and $g_k(x) := \frac{N_k}{x}$, and let $u \in \mathcal{U}_k^{1/2}(2)$ be any pool of size $m = m_{k, u} \ge 2$ inside $I_{k, u} := [u y_k, (u + 1) y_k) \cap \mathbb{Z}$ ($|I_{k, u}| = y_k = 2^{\lceil k/2 \rceil}$).
1. **Last-pair transposition and quadratic-mean reduction:** For every $h \in \mathbb{Z}$, putting $\zeta_{k, u}(h) := \frac{1}{m} \sum_{p \in \mathcal{P}_{k, u}} e\bigl(h g_k(p)\bigr)$,
   $$
   \bigl|\Psi_{k, u}(h)\bigr|
   \;\le\; \frac{1}{m(m - 1)} \sum_{\substack{p, q \in \mathcal{P}_{k, u} \\ p \ne q}} \Bigl|\cos\Bigl(\pi \, h \, \bigl(g_k(p) - g_k(q)\bigr)\Bigr)\Bigr|
   \;\le\; \frac{3}{4} + \frac{1}{4} \bigl|\zeta_{k, u}(h)\bigr|^2. \tag{1.9}
   $$
2. **Fejér arc-majorant reduction to full-interval exponential sums:** Put $S_{k, u}(\xi) := \sum_{n = u y_k}^{(u + 1) y_k - 1} e\bigl(\xi g_k(n)\bigr)$ for $\xi \in \mathbb{Z} \setminus \{0\}$, and set $M := \bigl\lceil \frac{10 y_k}{m} \bigr\rceil \ge 20$. Whenever
   $$
   \max_{1 \le \ell \le M - 1} \frac{\bigl|S_{k, u}(\ell |h|)\bigr|}{y_k} \;\le\; \frac{m}{20 \, y_k}, \tag{1.10}
   $$
   at most $m / 2$ elements of $\mathcal{P}_{k, u}$ can lie in any open circle arc of length $\frac{1}{M}$, and consequently
   $$
   \bigl|\Psi_{k, u}(h)\bigr| \;\le\; 1 - \frac{1}{4 M^2} \;\le\; 1 - \frac{1}{484} \left(\frac{m_{k, u}}{y_k}\right)^2. \tag{1.11}
   $$
3. **Explicit self-contained 2-step Weyl-difference + Kusmin–Landau bound on $S_{k, u}(\xi)$:** For every $k \ge 12$, every $u \in \mathcal{U}_k^{1/2}(2)$, and every integer frequency $1 \le \xi \le 2^{\lfloor k / 2 \rfloor}$,
   $$
   \frac{\bigl|S_{k, u}(\xi)\bigr|}{y_k} \;\le\; 30 \, \sqrt{k} \, 2^{-k / 24} \, \xi^{1 / 24}. \tag{1.12}
   $$
4. **Uniform spectral gap across bandwidth $1 \le |h| \le H_k := 2^{\lfloor k / 4 \rfloor}$, error, uncertainty, and Taylor horizon:**
   - Using Proposition 1.2(2), there exist explicit constants $k_1 \ge 12$ and $c_1 > 0$ (specifically $c_1 := \frac{1}{484 \cdot 36} = \frac{1}{17424}$ on $\mathcal{L}_k(\tau_k^{(0)})$, sharpening to $c_1' := \frac{1}{3025 (\log 2)^2}$ on $\mathcal{L}_k(\tau_k)$ for $k \ge \max(k_0, k_1)$) such that for **all** $k \ge k_1$, **every** large pool $u \in \mathcal{L}_k(\tau_k^{(0)})$, **every** frequency $1 \le |h| \le H_k = 2^{\lfloor k / 4 \rfloor}$, and **every** pre-pool history,
     $$
     \Bigl|\mathbb{E}_{\mathbb{P}_{1/2}}\Bigl[e\bigl(h \, \Phi_{\mathrm{end}(k, u)}\bigr) \;\Big|\; \mathcal{F}_{< (k, u)}\Bigr]\Bigr|
     = \bigl|\Psi_{k, u}(h)\bigr| \;\le\; 1 - \frac{c_1}{k^2}. \tag{1.13}
     $$
   - **Bandwidth and spatial uncertainty:** Truncating Fourier testing of $\Phi_{\mathrm{end}(k, u)} \bmod 1$ at any finite bandwidth $H \le H_k$ via degree-$H$ Fejér kernels (§2.3, Theorem 2.3(1)) leaves an explicit spatial uncertainty floor $\frac{\sqrt{2}}{\sqrt{H + 1}}$ ($\ge \sqrt{2} \cdot 2^{-\lfloor k/4 \rfloor / 2}$ at $H = H_k$), whereas extending $H \ge D_{k, u}$ hits the exact torsion spikes $\Psi_{k, u}(q D_{k, u}) = 1$ of Lemma 1.1(2).
   - **Analytic horizon on a single pool without short-interval prime inputs:** Repeating the disjoint-pair decomposition across the last $R_0$ pairs $(m - 2r + 1, m - 2r + 2)$ ($1 \le r \le R_0$) gives phase functions $g_{k, r}(x) = \frac{2^{2 r k - 1}(2^k - 1)}{x}$ whose $(2r + 1)$-st derivative on $[u y_k, (u + 1) y_k)$ is $\Theta_r(|h| 2^{-k})$. Because $y_k = 2^{\lceil k/2 \rceil}$, classical van der Corput $(2r + 1)$-st derivative bounds beat density $1/k$ only for $2r + 1 \le \log_2 k - O(\log \log k)$ (giving gap $\Omega(\frac{\log k}{k^2})$), and even Vinogradov's Mean Value Theorem ($O(1/r^2)$ exponent) beats $1/k$ only for $r \ll \sqrt{k / \log k}$ (giving gap $\Omega(k^{-3/2} (\log k)^{-1/2})$, still $1 - o(1)$ rather than $o(1)$).

*Proof.*
(1) Let $\tilde{\sigma} := \sigma \circ (m - 1\;\; m)$ swap the last two entries of $\sigma = (\pi_1, \dots, \pi_m) \in \mathfrak{S}(\mathcal{P}_{k, u})$. In (1.1), slots $1 \le t \le m - 2$ cancel in $Z_{k, u}(\sigma) - Z_{k, u}(\tilde{\sigma})$, leaving $(2^{3k - 1} - 2^{2k - 1})(\frac{1}{\pi_{m - 1}} - \frac{1}{\pi_m}) = g_k(\pi_{m - 1}) - g_k(\pi_m)$. Since $\sigma \mapsto \tilde{\sigma}$ is a bijection on $\mathfrak{S}(\mathcal{P}_{k, u})$, $\bigl|\frac{e(a) + e(b)}{2}\bigr| = |\cos(\pi(a - b))|$, and $(\pi_{m - 1}, \pi_m)$ is uniform on ordered distinct pairs in $\mathcal{P}_{k, u}$, the first inequality of (1.9) holds. Writing $S := \sum_{p \ne q} |\cos(\pi h(g_k(p) - g_k(q)))| \le m(m - 1)$, we have $m S - (m - 1)(S + m) = S - m(m - 1) \le 0$, so $\frac{S}{m(m - 1)} \le \frac{S + m}{m^2} = \frac{1}{m^2} \sum_{p, q \in \mathcal{P}_{k, u}} |\cos(\pi h(g_k(p) - g_k(q)))|$. Finally, for every $u \in \mathbb{R}$, $\frac{1 + \cos^2(\pi u)}{2} - |\cos(\pi u)| = \frac{(1 - |\cos(\pi u)|)^2}{2} \ge 0$ gives $|\cos(\pi u)| \le \frac{3}{4} + \frac{1}{4} \cos(2 \pi u)$, and averaging $\cos(2 \pi h(g_k(p) - g_k(q))) = \mathrm{Re}\bigl(e(h g_k(p)) \overline{e(h g_k(q))}\bigr)$ over $(p, q) \in \mathcal{P}_{k, u}^2$ yields $\frac{3}{4} + \frac{1}{4} |\zeta_{k, u}(h)|^2$.

(2) Since $k \ge 3$, every prime in $\mathcal{P}_{k, u}$ is odd, so $2 \le m \le y_k / 2$ and $20 \le M = \lceil \frac{10 y_k}{m} \rceil < \frac{10 y_k}{m} + 1 \le \frac{11 y_k}{m}$. Set $\delta := \frac{1}{2 M} \in (0, \frac{1}{40}]$ (so $M \delta = \frac{1}{2}$). For any $\theta_0 \in \mathbb{T}$, consider $J_\delta(\theta_0) := \{\theta \in \mathbb{T} : \|\theta - \theta_0\|_{\mathbb{T}} < \delta\}$ and Fejér's nonnegative kernel $K_M(t) := \sum_{|\ell| < M} (1 - \frac{|\ell|}{M}) e(\ell t) = \frac{\sin^2(\pi M t)}{M \sin^2(\pi t)} \ge 0$ ($K_M(0) = M$). On $0 < \|t\|_{\mathbb{T}} < \delta = \frac{1}{2 M}$, Jordan's inequality $\sin(\pi M \|t\|_{\mathbb{T}}) \ge 2 M \|t\|_{\mathbb{T}}$ and $\sin(\pi \|t\|_{\mathbb{T}}) \le \pi \|t\|_{\mathbb{T}}$ give $K_M(t) \ge \frac{4}{\pi^2} M > \frac{2}{5} M$ (as $2 \pi^2 < 20$); hence $\mathbf{1}_{J_\delta(\theta_0)}(t) \le \frac{5}{2 M} K_M(t - \theta_0)$ for **all** $t \in \mathbb{T}$. Summing over $n \in I_{k, u}$ ($\theta(n) := \{h g_k(n)\}$, noticing $|S_{k, u}(-\ell h)| = |S_{k, u}(\ell |h|)|$) and using (1.10) gives
$$
\#\bigl\{p \in \mathcal{P}_{k, u} : \theta(p) \in J_\delta(\theta_0)\bigr\}
\;\le\; \#\bigl\{n \in I_{k, u} : \theta(n) \in J_\delta(\theta_0)\bigr\}
\;\le\; \frac{5}{2 M} y_k + \frac{5}{M} \sum_{\ell = 1}^{M - 1} \left(1 - \frac{\ell}{M}\right) \bigl|S_{k, u}(\ell |h|)\bigr|
\;\le\; \frac{m}{4} + 5 \cdot \frac{m}{20} = \frac{m}{2}.
$$
Choosing $\theta_0 \in \mathbb{T}$ with $\zeta_{k, u}(h) = |\zeta_{k, u}(h)| e(\theta_0)$, at least $m / 2$ primes $p \in \mathcal{P}_{k, u}$ satisfy $\|\theta(p) - \theta_0\|_{\mathbb{T}} \ge \delta$, where $\cos(2 \pi(\theta(p) - \theta_0)) = 1 - 2 \sin^2(\pi \|\theta(p) - \theta_0\|_{\mathbb{T}}) \le 1 - 8 \delta^2$ (again by $\sin(\pi v) \ge 2 v$ on $[0, 1/2]$). Thus $|\zeta_{k, u}(h)| = \frac{1}{m} \sum_p \cos(2 \pi(\theta(p) - \theta_0)) \le \frac{1}{2} \cdot 1 + \frac{1}{2}(1 - 8 \delta^2) = 1 - 4 \delta^2$; since $0 < 4 \delta^2 \le 1$, $|\zeta_{k, u}(h)|^2 \le 1 - 4 \delta^2$, and substituting into (1.9) yields $|\Psi_{k, u}(h)| \le 1 - \delta^2 = 1 - \frac{1}{4 M^2} \le 1 - \frac{1}{484}(m / y_k)^2$.

(3) Write $X := u y_k \ge 2^{k - 1}$, $Y := y_k = 2^{\lceil k/2 \rceil} \ge 2^{k/2}$ ($X + Y \le 2^k$), and $f(x) := \xi g_k(x) = \frac{\xi N_k}{x}$.
- *Elementary Weyl-difference step:* For any complex sequence $(z_n)_{n = A}^{A + L - 1}$ with $|z_n| \le 1$ (setting $z_n := 0$ outside $[A, A + L)$) and any integer $1 \le H_* \le L$, rewriting $H_* \sum_n z_n = \sum_{n = A - H_* + 1}^{A + L - 1} \sum_{a = 0}^{H_* - 1} z_{n + a}$ and applying Cauchy–Schwarz over the $L + H_* - 1 < 2 L$ outer indices $n$ gives
  $$
  \left|\sum_{n = A}^{A + L - 1} z_n\right|^2
  \;\le\; \frac{2 L}{H_*^2} \left(H_* L + 2 \sum_{d = 1}^{H_* - 1} (H_* - d) \left|\sum_{n = A}^{A + L - 1 - d} z_{n + d} \overline{z_n}\right|\right)
  \;\le\; \frac{2 L^2}{H_*} + \frac{4 L}{H_*} \sum_{d = 1}^{H_* - 1} \left|\sum_{n = A}^{A + L - 1 - d} z_{n + d} \overline{z_n}\right|. \tag{1.14}
  $$
- *Kusmin–Landau cotangent telescoping on the second difference:* Choose $H_* := \bigl\lfloor \frac{1}{10} 2^{k / 3} \xi^{-1 / 6} \bigr\rfloor$. For $k \ge 12$ and $1 \le \xi \le 2^{\lfloor k/2 \rfloor} \le 2^{k/2}$, if $H_* < 2$ then $\frac{1}{10} 2^{k/3} \xi^{-1/6} < 2$ forces $2^{-k/24} \xi^{1/24} > 20^{-1/4} > \frac{2}{5}$, so $30 \sqrt{k} \, 2^{-k/24} \xi^{1/24} > 12 \sqrt{12} > 1 \ge |S_{k, u}(\xi)| / y_k$ holds trivially. Assume therefore **$H_* \ge 2$**, and note $H_* < \frac{1}{10} 2^{k/3} < 2^{k/2} \le Y$ and $96 \xi H_*^2 \le \frac{96}{100} \xi^{2/3} 2^{2k/3} \le \frac{96}{100} 2^k < 2^k$. Fix $1 \le d_1, d_2 \le H_* - 1$, put $L_2 := Y - d_1 - d_2$ (if $L_2 \le 0$ the inner sum is $0$), and consider $\psi(x) := f(x + d_1 + d_2) - f(x + d_1) - f(x + d_2) + f(x) = \int_0^{d_1} \int_0^{d_2} f''(x + v_1 + v_2) \, dv_2 \, dv_1$ on $[X, X + L_2]$. Since $f'''(t) = -\frac{6 \xi N_k}{t^4} < 0$ and $f^{(4)}(t) = \frac{24 \xi N_k}{t^5} > 0$, for every $X \le n \le X + L_2 - 1$ the Mean Value Theorem gives $\delta_n := \psi(n + 1) - \psi(n) = \psi'(\xi_n)$ ($n < \xi_n < n + 1$), where every evaluation point satisfies $2^{k - 1} \le X < \xi_n + v_1 + v_2 < X + L_2 + d_1 + d_2 = X + Y \le 2^k$. Thus $\delta_X < \delta_{X + 1} < \cdots < \delta_{X + L_2 - 1} < 0$ is strictly increasing with
  $$
  \Lambda_- := 2 \, \xi \, d_1 d_2 \, 2^{-k} \;\le\; 3(1 - 2^{-k}) \, \xi \, d_1 d_2 \, 2^{-k} \;\le\; |\delta_n| \;<\; 48 \, \xi \, d_1 d_2 \, 2^{-k} < 48 \, \xi H_*^2 2^{-k} < \frac{1}{2}.
  $$
  Writing $e(\psi(n)) = c_n(e(\psi(n + 1)) - e(\psi(n)))$ with $c_n := \frac{1}{e(\delta_n) - 1} = -\frac{1}{2} + \frac{i}{2} \cot(\pi |\delta_n|)$, summation by parts and strict monotonicity of $\cot(\pi |\delta_n|)$ on $(0, 1/2)$ give
  $$
  \left|\sum_{n = X}^{X + L_2 - 1} e(\psi(n))\right|
  \;\le\; |c_{X + L_2 - 1}| + |c_X| + \frac{1}{2}\Bigl(\cot(\pi |\delta_{X + L_2 - 1}|) - \cot(\pi |\delta_X|)\Bigr)
  = \frac{1}{2} \cot\!\left(\frac{\pi |\delta_{X + L_2 - 1}|}{2}\right) + \frac{1}{2} \tan\!\left(\frac{\pi |\delta_X|}{2}\right)
  \;<\; \frac{1}{\pi \Lambda_-} + \frac{1}{2} \;\le\; \frac{1}{\Lambda_-} = \frac{2^k}{2 \, \xi \, d_1 d_2}.
  $$
- *Combining the two differences:* Applying (1.14) first to $T(d_1) := \sum_{n = X}^{X + Y - 1 - d_1} e(f(n + d_1) - f(n))$ ($L_1 = Y - d_1 \le Y$) with shift $H_*$ (or trivially $|T(d_1)| \le L_1 < H_*$ if $L_1 < H_*$, covered by the $2 Y^2 / H_*$ term since $H_* < Y$) gives
  $$
  |T(d_1)|^2 \;\le\; \frac{2 Y^2}{H_*} + \frac{4 Y}{H_*} \sum_{d_2 = 1}^{H_* - 1} \frac{2^k}{2 \, \xi \, d_1 d_2}
  \;\le\; \frac{2 Y^2}{H_*} + \frac{2 Y \cdot 2^k (1 + \log H_*)}{\xi \, d_1 H_*}.
  $$
  Using $\sqrt{a + b} \le \sqrt{a} + \sqrt{b}$, $\sum_{d_1 = 1}^{H_* - 1} d_1^{-1/2} < 2 \sqrt{H_*}$, and $1 + \log H_* < k$ (for $k \ge 12$), a second application of (1.14) yields
  $$
  \frac{|S_{k, u}(\xi)|^2}{Y^2}
  \;\le\; \frac{2}{H_*} + \frac{4 \sqrt{2}}{\sqrt{H_*}} + \frac{8 \sqrt{2} \sqrt{k} \, 2^{k / 2}}{\sqrt{\xi \, Y} \, H_*}.
  $$
  Since $H_* \ge 2$ satisfies $H_* > \frac{1}{20} 2^{k/3} \xi^{-1/6}$ and $Y \ge 2^{k/2}$, we have $\frac{2}{H_*} + \frac{4\sqrt{2}}{\sqrt{H_*}} \le \frac{1 + 4\sqrt{2}}{\sqrt{H_*}} < 30 \, 2^{-k/6} \xi^{1/12} \le 30 \, 2^{-k/12} \xi^{1/12}$ and $\frac{8\sqrt{2} \sqrt{k} \, 2^{k/2}}{\sqrt{\xi Y} H_*} \le 160\sqrt{2} \sqrt{k} \, 2^{-k/12} \xi^{-1/3} < 230 k \, 2^{-k/12} \xi^{1/12}$; thus $\frac{|S_{k, u}(\xi)|^2}{Y^2} < 900 k \, 2^{-k/12} \xi^{1/12}$, proving (1.12).

(4) For $u \in \mathcal{L}_k(\tau_k^{(0)})$, $m / y_k \ge \frac{1}{6 k}$, so $M = \lceil \frac{10 y_k}{m} \rceil \le 60 k + 1$. For $1 \le |h| \le H_k = 2^{\lfloor k/4 \rfloor}$ and $1 \le \ell < M$, $\xi = \ell |h| \le 61 k \, 2^{k/4} \le 2^{\lfloor k/2 \rfloor}$ for all $k \ge k_1$ ($61 k \le 2^{k/4 - 1}$ holds for all $k \ge 44$), and (1.12) gives $\frac{|S_{k, u}(\ell |h|)|}{y_k} \le 30 \sqrt{k} \, 2^{-k/24} (61 k \, 2^{k/4})^{1/24} \ll k^{13/24} 2^{-k/32}$, which falls below $\frac{1}{120 k} \le \frac{m}{20 y_k}$ for all $k \ge k_1$, verifying (1.10) and yielding (1.13) via (1.11) and Lemma 1.1(1). The Fejér spatial uncertainty and Taylor-degree statements follow from Theorem 2.3(1) below and differentiating $g_{k, r}(x) = 2^{2 r k - 1}(2^k - 1)/x$ $(2r + 1)$ times on $[2^{k-1}, 2^k)$. $\square$

---

## 2. Implication and obstructions to all-cut entropy, strict $\dim_{\mathrm{FS}} > 1/2$, and named digit statistics (E2: E82-3, E82-4)

### 2.1 Shift-invariance cap theorem vs. $T_2$-escape of $K_{1/2}$ and shift-$0$ ensemble all-cut entropy

Before testing whether E1 lifts $\dim_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2)$ above $1/2$, we settle a foundational geometric distinction: why $\overline{\dim}_B(K_{1/2}) = 1/2$ caps shift-$0$ ensemble all-cut Shannon entropy at $1/2 + o(1)$, **would** cap $\mathrm{Dim}_{\mathrm{FS}}(x; 2) \le 1/2$ for *every* $x \in K$ if $K$ were forward shift-invariant under $T_2$, yet **does not** cap $\dim_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2)$ because $K_{1/2}$ escapes itself under $T_2$ already at shift $t = 1$.

#### Proposition 2.1 (Shift-$0$ ensemble all-cut Shannon entropy $= 1/2$, shift-invariant support cap, and $T_2$-escape of $K_{1/2}$)
*Evidence label: `Paper proof` (relying on `GF-600` Theorems 1.2–1.3 and Case–Lutz 2021 Theorem 4.9 / BHV 2005 Theorems 5.4 & 5.10 for $\dim_{\mathrm{FS}}, \mathrm{Dim}_{\mathrm{FS}}$; $T_2$-escape certified in Check 3 of [`check_prime_entropy_correlations.py`](check_prime_entropy_correlations.py)).*

1. **Exact shift-$0$ ensemble all-cut Shannon entropy rate $= 1/2$:** For every cut $n \ge 3$ (including mid-pool cuts and partial active slots), the Shannon entropy $H_2\bigl(U_2 \upharpoonright_n^{(2)}\bigr) := -\sum_{w \in \Sigma_2^n} p_n(w) \log_2 p_n(w)$ ($p_n(w) := \mathbb{P}_{1/2}(\{U_2\} \in I_w^{(2)})$) satisfies
   $$
   \frac{1}{2} - O\!\left(\frac{\log \log n}{\log n}\right) \;\le\; \frac{1}{n} H_2\Bigl(U_2 \upharpoonright_n^{(2)}\Bigr) \;\le\; \frac{1}{2} + O\!\left(\frac{1}{\log n}\right), \qquad
   \lim_{n \to \infty} \frac{1}{n} H_2\Bigl(U_2 \upharpoonright_n^{(2)}\Bigr) = \frac{1}{2}. \tag{2.1}
   $$
2. **Universal finite-state dimension cap on forward shift-invariant sets:** Fix any integer radix $g \ge 2$ and any nonempty subset $K \subseteq [0, 1)$ satisfying **$T_g(K) \subseteq K$** (where $T_g(x) := \{g x\}$). Then **every** point $x \in K$ satisfies
   $$
   \dim_{\mathrm{FS}}(x; g) \;\le\; \mathrm{Dim}_{\mathrm{FS}}(x; g) \;\le\; \overline{\dim}_B(K). \tag{2.2}
   $$
3. **Shift-$1$ escape $T_2(K_{1/2}) \not\subseteq K_{1/2}$:** For $U_2$ under $\mathbb{P}_{1/2}$, every $\boldsymbol{\sigma} \in \Omega_{1/2}$ extending the admissible prefix $(p_1, p_2, p_3, p_4) = (2, 3, 5, 7)$ satisfies $\{U_2(\boldsymbol{\sigma})\} \in \bigl(\frac{47657}{215040},\, \frac{23881}{107520}\bigr) \subset K_{1/2} \subset \bigl(\frac{1}{6},\, \frac{1}{4}\bigr) \sqcup \bigl(\frac{91}{96},\, \frac{47}{48}\bigr)$, whereas its single-bit binary shift satisfies
   $$
   T_2\bigl(\{U_2(\boldsymbol{\sigma})\}\bigr) \;\in\; \left(\frac{47657}{107520},\; \frac{23881}{53760}\right) \;\subset\; \left(\frac{1}{4},\; \frac{91}{96}\right) \;\subset\; [0, 1) \setminus K_{1/2}. \tag{2.3}
   $$
   Hence $T_2(K_{1/2}) \not\subseteq K_{1/2}$, so $\overline{\dim}_B(K_{1/2}) = 1/2$ imposes no upper bound on $\dim_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2)$ via (2.2) (mirroring `GF-600` Prop. 2.3(1), where $C_2^{\mathrm{rec}}$ has $\overline{\dim}_B(\mathrm{supp}\,\nu_{1/2}^{\mathrm{rec}}) = 1/2$ yet $\dim_{\mathrm{FS}}(C_2^{\mathrm{rec}}(\boldsymbol{\sigma}); 2) = 1$ for all $\boldsymbol{\sigma} \in \Omega_{1/2}$).

*Proof.*
(1) By `GF-600` Theorem 1.2(2), $\max_{w \in \Sigma_2^n} p_n(w) \le 2^{-n/2 + O(n \log \log n / \log n)}$, so $H_2(U_2 \upharpoonright_n^{(2)}) \ge -\log_2 \max_w p_n(w) \ge \frac{1}{2} n - O(\frac{n \log \log n}{\log n})$. Conversely, by the proof of `GF-600` Theorem 1.3(1)–(2), $\{w \in \Sigma_2^n : p_n(w) > 0\}$ has cardinality $|\mathcal{W}_n| \le 2 |\mathcal{H}_{J(n)}^{1/2}| \le 2^{n/2 + O(n / \log n)}$, so Jensen's inequality gives $H_2(U_2 \upharpoonright_n^{(2)}) \le \log_2 |\mathcal{W}_n| \le \frac{1}{2} n + O(\frac{n}{\log n})$.

(2) Let $x \in K$. If $x$ is a $g$-adic rational ($g^m x \in \mathbb{Z}$ for some $m \ge 0$), its greedy base-$g$ expansion ends in $0^\omega$, so $\mathrm{Dim}_{\mathrm{FS}}(x; g) = \overline{h}_{\mathrm{blk}}(x; g) = 0 \le \overline{\dim}_B(K)$. Assume $x$ is **not** a $g$-adic rational. Fix any block length $L \ge 1$. For every $t \ge 1$, the $t$-th aligned $L$-block $B_t = d_{(t - 1) L + 1}^{(g)}(x) \cdots d_{t L}^{(g)}(x) \in \Sigma_g^L$ of $\{x\}$ is the unique length-$L$ greedy prefix of $y_{t - 1} := T_g^{(t - 1) L}(x)$ (since $x$ is not a $g$-adic rational, no tail of $g - 1$'s occurs), so $y_{t - 1} \in I_{B_t}^{(g)} = [\mathrm{val}_g(B_t) g^{-L}, (\mathrm{val}_g(B_t) + 1) g^{-L})$. Because $T_g(K) \subseteq K$, induction gives $y_{t - 1} \in K$, so $I_{B_t}^{(g)} \cap K \ne \emptyset$. Covering $K$ by $N_{g^{-L}}(K)$ closed intervals of length $g^{-L}$ — each of which can intersect at most $2$ pairwise disjoint half-open aligned cells $I_w^{(g)}$ — shows that $\#\{w \in \Sigma_g^L : I_w^{(g)} \cap K \ne \emptyset\} \le 2 N_{g^{-L}}(K)$. Thus every prefix $x \upharpoonright_m^{(g)}$ uses at most $2 N_{g^{-L}}(K)$ distinct aligned $L$-blocks, whence $h_{g, L}^{\mathrm{al}}(x \upharpoonright_m^{(g)}) \le \frac{\log_g(2 N_{g^{-L}}(K))}{L}$ for all $m \ge L$. Taking $\limsup_{m \to \infty}$ and then $\liminf_{L \to \infty}$ gives $\mathrm{Dim}_{\mathrm{FS}}(x; g) = \overline{h}_{\mathrm{blk}}(x; g) \le \liminf_{L \to \infty} \frac{\log_g N_{g^{-L}}(K)}{L} \le \overline{\dim}_B(K)$.

(3) At $\alpha = 1/2$, $\mathcal{P}_2(2) = \{2, 3\}$ ($s_2 = 1$) and $\mathcal{P}_3(2) = \{5, 7\}$ ($s_3 = 1$) are single pools, so $(2, 3, 5, 7) \in \mathcal{H}_4^{1/2}$ is admissible ($S_1 = 2, S_2 = 4, S_3 = 7, S_4 = 10$). Direct rational arithmetic gives $\alpha_4(2, 3, 5, 7) = 1 + \frac{1}{6} + \frac{1}{20} + \frac{1}{224} = \frac{407}{336}$, and `GF-595` Lemma 2.1(1) ($\tau_4 = 1$ since $2 \in \{p_1, \dots, p_4\}$) gives $\mathrm{Tail}_4(\boldsymbol{\sigma}) \in (2^{-11}, 2^{-10})$ on every completion, placing $\{U_2(\boldsymbol{\sigma})\} = U_2(\boldsymbol{\sigma}) - 1 \in \bigl(\frac{71}{336} + \frac{1}{2048},\, \frac{71}{336} + \frac{1}{1024}\bigr) = \bigl(\frac{47657}{215040},\, \frac{23881}{107520}\bigr) \subset (\frac{1}{6}, \frac{1}{4})$. Multiplying by $2$ gives (2.3), disjoint from $K_{1/2} \subset (\frac{1}{6}, \frac{1}{4}) \sqcup (\frac{91}{96}, \frac{47}{48})$ (`GF-600` Theorem 2.1(1)). $\square$

---

### 2.2 Exact mathematical obstructions separating E1 and slot-start bounds from $\dim_{\mathrm{FS}} > 1/2$, and control tests

We now test directly whether E1's bounded/exponential-bandwidth outgoing-pool-offset control (or any slot-start bound) suffices to force $\dim_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2) > 1/2$ or any global binary digit frequency.

#### Theorem 2.2 (Intra-pool dyadic frequency blowup, zero-density slot-start insufficiency, and decoupled / classwise-uniform countermodels)
*Evidence label: `Paper proof` (finite instances across $43$ all-shift expansions, $560$ pool-prefix primes in Control A2, and $k \in \{6, 8, 10, 12, 16\}$ in Control B certified in Check 3 of [`check_prime_entropy_correlations.py`](check_prime_entropy_correlations.py)).*

1. **All-shift intra-pool phase identity and dyadic frequency blowup:** Decompose any shift $t \ge 0$ as $t = S_{j - 1} + r$ ($0 \le r < k := k_j$), where slot $j$ belongs to pool $(k, u)$ ($u \in \mathcal{U}_k^{1/2}(2)$) at intra-pool draw index $q \in \{1, \dots, m_{k, u}\}$ with realized pool prefix $(\pi_1, \dots, \pi_q)$. Then
   $$
   \bigl\{2^t U_2(\boldsymbol{\sigma})\bigr\}
   = \left\{ 2^{(q - 1) k + r} \, \Phi_{\mathrm{start}(k, u)}(\boldsymbol{\sigma}) + \sum_{i = 1}^{q - 1} \frac{2^{(q - i + 1) k - 1 + r}}{\pi_i} + \frac{2^{k - 1 + r}}{\pi_q} + 2^r \eta_j(\boldsymbol{\sigma}) \right\}, \tag{2.4}
   $$
   and inside the top half $0 \le r < s_k = \lfloor k/2 \rfloor$ of slot $j$, every $p \in \mathcal{P}_{k, u}$ decomposes as
   $$
   \frac{2^{k - 1}}{p} = \frac{2^{s_k - 1}}{u} - \varepsilon(p), \qquad
   0 \;\le\; \varepsilon(p) := \frac{2^{s_k - 1}(p - u y_k)}{u \, p} \;<\; 2^{-(s_k - 1)} \qquad \bigl(\varepsilon(p) > 0 \text{ for all } k \ge 3\bigr). \tag{2.5}
   $$
   Consequently:
   - Testing Fourier mode $h \in \mathbb{Z} \setminus \{0\}$ of $\{2^t U_2(\boldsymbol{\sigma})\}$ evaluates $\Phi_{\mathrm{start}(k, u)} = \Phi_{\mathrm{end}(k_{\mathrm{prev}}, u_{\mathrm{prev}})}$ at the dilated frequency **$\xi(q, r; h) := h \cdot 2^{(q - 1) k + r}$**, which reaches $|h| 2^{s_k - 1} \asymp |h| 2^{k/2}$ already across the frozen top half of $q = 1$, exceeds $2^k > H_k = 2^{\lfloor k/4 \rfloor}$ on **every** draw $q \ge 2$, and reaches $|h| 2^{m_{k, u} k - 1} = 2^{\Theta(2^{k/2})}$ (doubly exponential in $k$) on large pools.
   - **Insufficiency of pool-start and slot-start bounds:** Across any prefix $N \ge 3$, pool starts ($q = 1, r = 0$) occupy at most $\sum_{k \le K(N)} Q_k = O(\sqrt{N \log N})$ bit indices and **all** slot starts ($r = 0$, $1 \le j \le J(N)$) occupy $J(N) = O(N / \log N)$ bit indices. Modifying an arbitrary binary sequence on any set of $o(N)$ bit positions changes every sliding/aligned $L$-word count by $o_L(N)$, leaving **every** limiting word frequency, discrepancy $D^\pm$, and both $\dim_{\mathrm{FS}}(x; 2)$ and $\mathrm{Dim}_{\mathrm{FS}}(x; 2)$ **identically unchanged**.
2. **Decoupled pool-prefix countermodels on $\Omega_{1/2}$ (Controls A1 & A2 — refuting E1 $\implies \dim_{\mathrm{FS}} > 1/2$):**
   - **Control A1 (Full slot-by-slot decoupled cancellation, `BA-316` on $\Omega_{1/2}$):** Replacing $\Phi_{j - 1}(\boldsymbol{\sigma})$ by $\tilde{\Phi}_{j - 1}(\boldsymbol{\sigma}) := \{-2^{k_j - 1}/p_j(\boldsymbol{\sigma})\}$ forces $\tilde{y}_j := \{\tilde{\Phi}_{j - 1} + 2^{k_j - 1}/p_j + \eta_j\} = \eta_j < \frac{5}{4} 2^{-k_j} < 2^{-(k_j - 1)}$ ($k_j \ge 2$), giving $\ge k_j - 1$ leading `0` bits per $k_j$-bit slot and concatenated digit string of **$\dim_{\mathrm{FS}} = \mathrm{Dim}_{\mathrm{FS}} = 0 < 1/2$** for every $\boldsymbol{\sigma} \in \Omega_{1/2}$ (while violating orbit consistency: $4 \tilde{y}_1 - \tilde{y}_2 = 2/3 \notin \mathbb{Z}$ on $(p_1, p_2) = (2, 3)$).
   - **Control A2 (Pool-boundary-uniform / intra-pool prefix-cancelling countermodel at $\alpha = 1/2$):** Let $(D_{k, u}^*)_{k \ge 2, u}$ be any sequence of integers $\ge 2$ (for instance $D_{k, u}^* = D_{k, u}$). At every pool-start slot ($q = 1$ of every nonempty pool $(k, u)$), draw an independent uniform torsion offset $\Phi_{\mathrm{start}}^{\mathrm{ctrl}}(k, u) \sim \mathrm{Unif}\bigl(\frac{1}{D_{k, u}^*}\mathbb{Z} \cap [0, 1)\bigr)$; at every subsequent intra-pool slot ($2 \le q \le m_{k, u}$, $k \ge 4$), set the **pool-only** deterministic offset
     $$
     \Phi_{j - 1}^{\mathrm{half}} := \left\{ 2^{-(s_k - 1)} - \frac{2^{s_k - 1}}{u} \right\} \in [0, 1) \cap \mathbb{Q} \tag{2.6}
     $$
     (which depends **only** on $(k, u)$, retaining the full intra-pool permutation randomness $\sigma_{k, u} \sim \mathrm{Unif}(\mathfrak{S}(\mathcal{P}_{k, u}))$ in $2^{k - 1}/p_j + \eta_j(\boldsymbol{\sigma})$), and concatenate the first $k_j$ binary digits of $y_j^{\mathrm{ctrl}}(\boldsymbol{\sigma}) := \bigl\{\Phi_{j - 1}^{\mathrm{ctrl}} + \frac{2^{k_j - 1}}{p_j(\boldsymbol{\sigma})} + \eta_j(\boldsymbol{\sigma})\bigr\}$ across $j = 1, 2, \dots$ to form $W^{\mathrm{ctrl}}(\boldsymbol{\sigma}) \in \Sigma_2^\omega$. Then:
     - **(i) Perfect bounded-frequency pool-boundary Fourier vanishing (stronger than E1):** At every pool boundary $(k, u)$, $\mathbb{E}\bigl[e(h \Phi_{\mathrm{start}}^{\mathrm{ctrl}}(k, u))\bigr] = 0$ identically for **all** $1 \le |h| \le D_{k, u}^* - 1$;
     - **(ii) Deterministic top-half zero-run lock on all intra-pool draws $q \ge 2$:** For every $k \ge 4$, every $u \in \mathcal{U}_k^{1/2}(2)$, every $p \in \mathcal{P}_{k, u}$, and every future tail $0 < \eta_j \le 2^{-k}$,
       $$
       0 \;<\; 2^{-(s_k - 1)} - \varepsilon(p) + \eta_j = \left\{ \Phi_{j - 1}^{\mathrm{half}} + \frac{2^{k - 1}}{p} + \eta_j \right\} \;<\; 2^{-(s_k - 1)} + 2^{-k} \;<\; 2^{-(s_k - 2)}, \tag{2.7}
       $$
       forcing the first **$s_k - 2 = \lfloor k/2 \rfloor - 2$ bits** of every slot $q \ge 2$ in class $k$ to be **`00...0`**;
     - **(iii) Exact finite-state dimension collapse to $1/2$ across all cuts and partial pools:** Across **every** realization $(\boldsymbol{\sigma}, \boldsymbol{\Phi}_{\mathrm{start}}^{\mathrm{ctrl}})$ (including across all mid-pool and partial-class prefix cuts $N \to \infty$), $\underline{f}\bigl(W^{\mathrm{ctrl}}; 0\bigr) \ge \frac{1}{2}$ and
       $$
       \dim_{\mathrm{FS}}\bigl(W^{\mathrm{ctrl}}; 2\bigr) \;\le\; \mathrm{Dim}_{\mathrm{FS}}\bigl(W^{\mathrm{ctrl}}; 2\bigr) \;\le\; \frac{1}{2} \qquad \Bigl(\text{with } \dim_{\mathrm{FS}}(W^{\mathrm{ctrl}}; 2) = \mathrm{Dim}_{\mathrm{FS}}(W^{\mathrm{ctrl}}; 2) = \frac{1}{2}\text{ a.s.}\Bigr). \tag{2.8}
       $$
3. **Classwise-uniform rational offset control on $\Omega_{1/2}$ vs. $\Omega_0$ (Control B):** Set $\Phi_{j - 1}^{\mathrm{haar}}(\boldsymbol{\sigma}) := \frac{p_j(\boldsymbol{\sigma}) - 2^{k_j - 1}}{2^{k_j - 1}} \in [0, 1) \cap \mathbb{Q}$.
   - Over every **complete** class $\mathcal{P}_k(2)$, the multiset $\{\Phi_{j - 1}^{\mathrm{haar}}(\boldsymbol{\sigma}) : M_{k - 1} < j \le M_k\}$ is permutation-invariant, so $\lim_{k \to \infty} \frac{1}{m_k} \sum_{j = M_{k - 1} + 1}^{M_k} e(h \Phi_{j - 1}^{\mathrm{haar}}(\boldsymbol{\sigma})) = 0$ ($\forall h \ne 0$) and **$100\%$ of slot-start bits ($r = 0, k \ge 3$) equal `0`** with $\lim_{k \to \infty} \mathrm{Im}\,\mathcal{M}_{2, k}(1, 0; \boldsymbol{\Phi}^{\mathrm{haar}}(\boldsymbol{\sigma})) \ge \frac{3}{16} > 0$ for **every** $\boldsymbol{\sigma} \in \Omega_0$.
   - **Sharp $\alpha = 1/2$ vs. $\alpha = 0$ separation at partial-class midpoint cuts:** For every $k \ge 4$ ($s_k \ge 2$), $u_{\mathrm{mid}} := 3 \cdot 2^{s_k - 2} \in \mathcal{U}_k^{1/2}(2)$ satisfies $u_{\mathrm{mid}} y_k = 3 \cdot 2^{k - 2}$ (an **exact pool boundary**). At the midpoint pool-boundary slot cut $J_k^{\mathrm{mid}} := \pi(3 \cdot 2^{k - 2} - 1) = M_{k - 1} + \sum_{u < u_{\mathrm{mid}}} m_{k, u}$:
     - Under **$\alpha = 1/2$**, because $\Omega_{1/2}$ preserves pool order, **every** realization $\boldsymbol{\sigma} \in \Omega_{1/2}$ deterministically draws the exact set $\mathbb{P} \cap [2, 3 \cdot 2^{k - 2})$ in its first $J_k^{\mathrm{mid}}$ slots, forcing
       $$
       \lim_{k \to \infty} \frac{\#\bigl\{1 \le j \le J_k^{\mathrm{mid}} : \Phi_{j - 1}^{\mathrm{haar}}(\boldsymbol{\sigma}) < 1/2\bigr\}}{J_k^{\mathrm{mid}}} = \frac{2}{3} \ne \frac{1}{2} \qquad \bigl(\forall \boldsymbol{\sigma} \in \Omega_{1/2}\text{ deterministically}\bigr). \tag{2.9}
       $$
     - Under **$\alpha = 0$**, a uniform permutation $\sigma_k \in \mathfrak{S}(\mathcal{P}_k(2))$ samples $R_k^{\mathrm{mid}} := J_k^{\mathrm{mid}} - M_{k - 1}$ primes uniformly without replacement from $\mathcal{P}_k(2)$, so $\mathbb{E}_{\mathbb{P}_0}\bigl[\frac{1}{J_k^{\mathrm{mid}}} \#\{1 \le j \le J_k^{\mathrm{mid}} : \Phi_{j - 1}^{\mathrm{haar}} < 1/2\}\bigr] \to \frac{1}{2}$ (and converges to $\frac{1}{2}$ $\mathbb{P}_0$-a.s. by Hoeffding's sampling inequality + Borel–Cantelli).

*Proof.*
(1) Iterating $\Phi_{j_q - 1} = \{2^k(\Phi_{j_{q - 1} - 1} + 2^{k - 1}/\pi_{q - 1})\}$ across $1 \le i \le q - 1$ inside pool $(k, u)$ and substituting into $\{2^{S_{j_q - 1} + r} U_2\} = \{2^r(\Phi_{j_q - 1} + 2^{k - 1}/\pi_q + \eta_{j_q})\}$ gives (2.4). Writing $p = u y_k + \delta$ with $0 \le \delta < y_k = 2^{k - s_k}$ (and $\delta \ge 1$ for odd $p$ when $k \ge 3$) gives $\frac{2^{s_k - 1}}{u} - \frac{2^{k - 1}}{p} = \frac{2^{s_k - 1} \delta}{u p} < \frac{2^{s_k - 1} \cdot 2^{k - s_k}}{2^{s_k - 1} \cdot 2^{k - 1}} = 2^{-(s_k - 1)}$, proving (2.5). For pool/slot starts, $Q_k = 2^{\lfloor k/2 \rfloor - 1}$ sums over $2 \le k \le K(N) = O(\log N)$ to $O(2^{K(N)/2}) = O(\sqrt{N \log N})$ (as $N \gg 2^{K(N) - 1}$) and $J(N) \le M_{K(N)} = O(N / \log N)$ (`GF-600` Thm. 1.3(2)). Changing at most $B(m) = o(m)$ digits in $v \in \Sigma_2^m$ alters at most $B(m)$ of the $q = \lfloor m / L \rfloor$ aligned $L$-blocks (shifting empirical $L$-block distribution $\hat{P}_L^{\mathrm{al}}$ in $\ell^1$ by $\le 2 L B(m) / (m - L) \to 0$, hence changing $\liminf h_{2, L}^{\mathrm{al}}$ and $\limsup h_{2, L}^{\mathrm{al}}$ by $0$ by continuity of Shannon entropy on $\Delta(\Sigma_2^L)$) and at most $L B(m) = o_L(m)$ sliding $L$-windows.

(2) Control A1 follows directly from `GF-595` Proposition 3.4(2). For Control A2:
- (i) For $1 \le |h| < D_{k, u}^*$, $e(h / D_{k, u}^*) \ne 1$ and $\sum_{a = 0}^{D_{k, u}^* - 1} e(h a / D_{k, u}^*) = \frac{e(h) - 1}{e(h / D_{k, u}^*) - 1} = 0$.
- (ii) For $k \ge 4$, $s_k = \lfloor k / 2 \rfloor \ge 2$ satisfies $s_k - 1 < k$. By (2.5), $0 < \varepsilon(p) < 2^{-(s_k - 1)}$, so $2^{-(s_k - 1)} - \varepsilon(p) + \eta_j > \eta_j > 0$ and $2^{-(s_k - 1)} - \varepsilon(p) + \eta_j < 2^{-(s_k - 1)} + 2^{-k} \le 2^{-(s_k - 1)} + \frac{1}{2} 2^{-(s_k - 1)} < 2^{-(s_k - 2)} \le 1$, so no reduction modulo $1$ wraps across $0$ or $1$ and (2.7) holds, forcing the first $s_k - 2$ binary digits of $y_j^{\mathrm{ctrl}}$ to equal `0`.
- (iii) Fix any aligned block width $L \ge 1$ and any cut $N \ge L$ ($q_{\mathrm{al}} := \lfloor N / L \rfloor$, active class $K = K(N) \asymp \log_2 N$, active draws $R = J(N) - M_{K - 1} \in \{1, \dots, m_K\}$). Partition the $N$ prefix positions into:
  - early classes $2 \le k < k_L := \max(4, 2 L + 6)$ ($O_L(1)$ digits total);
  - pool-start slots ($q = 1$) across $k_L \le k \le K$: at most $\sum_{k = k_L}^K k Q_k \ll K 2^{K/2} = O(\sqrt{N} (\log N)^{3/2})$ digits total;
  - intra-pool slots ($q \ge 2$) across $k_L \le k \le K$ (including any partial final pool in class $K$ and the unfinished slot $J(N)$!).
  In every intra-pool slot $j$ ($q \ge 2$) of class $k \ge k_L$, the first $\min(s_k - 2, N - S_{j - 1})$ digits observed before cut $N$ are all `0`. Notice that for *every* slot (complete of length $k$, or the single unfinished final slot $J(N)$ of observed length $\ell \le K$, contributing at most $K = O(\log N)$ digits), inside each completed slot $j$ ($q \ge 2, k \ge k_L$), the zero prefix `[S_{j-1} + 1, S_{j-1} + s_k - 2]` has length $s_k - 2 \ge \frac{k - 5}{2}$, which contains at least $\bigl\lfloor \frac{s_k - 2}{L} \bigr\rfloor - 1 \ge \frac{k}{2 L} - \frac{7}{2 L} - 2$ **complete aligned $L$-blocks equal to $0^L$**! Summing over all completed slots $j$ through $J(N) - 1$ (where completed slots cover $\ge N - K$ digits and $q = 1$ slots plus $k < k_L$ slots cover $O_L(\sqrt{N} (\log N)^{3/2})$ digits, while $\sum_{k_L \le k \le K} J_k / N \le J(N)/N = O(1/\log N)$ bounds the $-(\frac{7}{2L} + 2)$ per-slot rounding losses by $O_L(1/\log N)$) shows that the empirical aligned $L$-block frequency of $0^L$ satisfies
  $$
  p_N(0^L) := \frac{c_{0^L}^{\mathrm{al}}\bigl(W^{\mathrm{ctrl}} \upharpoonright_N\bigr)}{\lfloor N / L \rfloor} \;\ge\; \frac{1}{2} - O_L\!\left(\frac{1}{\log N}\right) \qquad (N \to \infty).
  $$
  Hence $\liminf_{N \to \infty} p_N(0^L) \ge 1/2$ (giving $\underline{f}(W^{\mathrm{ctrl}}; 0) \ge 1/2$ at $L = 1$). Grouping $0^L$ against the remaining $2^L - 1$ words in $\Sigma_2^L$ via chain-rule concavity of Shannon entropy gives, for all large $N$ where $p_N(0^L) \ge \frac{1}{2} - \varepsilon$,
  $$
  h_{2, L}^{\mathrm{al}}\bigl(W^{\mathrm{ctrl}} \upharpoonright_N\bigr)
  \;\le\; \frac{1}{L}\Bigl(h_2\bigl(p_N(0^L)\bigr) + \bigl(1 - p_N(0^L)\bigr) \log_2(2^L - 1)\Bigr)
  \;<\; \frac{1}{L} + \bigl(1 - p_N(0^L)\bigr),
  $$
  so $\limsup_{N \to \infty} h_{2, L}^{\mathrm{al}}(W^{\mathrm{ctrl}} \upharpoonright_N) \le \frac{1}{2} + \frac{1}{L}$ for **every** $L \ge 1$. Taking $\inf_{L \ge 1}$ gives $\mathrm{Dim}_{\mathrm{FS}}(W^{\mathrm{ctrl}}; 2) \le \frac{1}{2}$ deterministically across all realizations. Conversely, fixing any realization of $\boldsymbol{\Phi}_{\mathrm{start}}^{\mathrm{ctrl}}$, at every cut $N$ each intra-pool draw $p_j$ ($1 \le j \le J(N)$) still has circle preimage multiplicity $\le 2$ on completed slots and $\le 2^{K - \ell + 1}$ on slot $J(N)$ (`GF-595` Lemma 2.2(1), valid for arbitrary real incoming offsets!), so conditional on $\boldsymbol{\Phi}_{\mathrm{start}}^{\mathrm{ctrl}}$ the identical falling-factorial upper bound `GF-600` (1.8)–(1.9) and method-of-types union bound `GF-600` Theorem 2.2(2) give $\dim_{\mathrm{FS}}(W^{\mathrm{ctrl}}; 2) \ge 1/2$ a.s., establishing (2.8).

(3) Complete-class permutation invariance and the $100\%$ slot-start `0` lock follow from `GF-600` Theorem 3.3(2). For $k \ge 4$, $u < 3 \cdot 2^{s_k - 2} \iff p < (3 \cdot 2^{s_k - 2}) 2^{k - s_k} = 3 \cdot 2^{k - 2} \iff \Phi_{j - 1}^{\mathrm{haar}} < 1/2$; since every $\boldsymbol{\sigma} \in \Omega_{1/2}$ maps $\{1, \dots, J_k^{\mathrm{mid}}\}$ bijectively onto $\mathbb{P} \cap [2, 3 \cdot 2^{k - 2})$, the midpoint count equals `GF-600` Theorem 3.3(2)'s natural-order count identically for every $\boldsymbol{\sigma} \in \Omega_{1/2}$, giving limit $\frac{2 \cdot (1/2)}{1 + 1/2} = \frac{2}{3}$. Under $\mathbb{P}_0$, each of the $R_k^{\mathrm{mid}}$ draws in class $k$ has marginal probability $\frac{R_k^{\mathrm{mid}}}{m_k} = \frac{1}{2} + o(1)$ of satisfying $\Phi^{\mathrm{haar}} < 1/2$ (and Hoeffding's inequality for sampling without replacement, Hoeffding 1963 §6 Theorem 4, gives deviation $> \varepsilon$ probability $\le 2 \exp(-2 \varepsilon^2 R_k^{\mathrm{mid}})$, summable over $k \ge 4$). $\square$

---

### 2.3 Positive all-shift Fejér digit/dimension bridge and conditional $\dim_{\mathrm{FS}} = 1$ theorem

Having proved why bounded-frequency pool-boundary decay alone cannot cross $1/2$, we now establish the **exact positive transfer theorems** (keeping **all shifts, partial pools, and partial classes**) connecting finite-bandwidth all-shift coupled Weyl bounds and uniform coprime dyadic-dilation pool gaps to named digit statistics, strict $\dim_{\mathrm{FS}}(U_2; 2) > 1/2$, and full base-$2$ normality.

For **any** $\boldsymbol{\sigma} \in \Omega_0$, prefix $N \ge 1$, and $h \in \mathbb{Z} \setminus \{0\}$, define the true and tail-free base-$2$ Weyl averages (`GF-600` eq. (3.4)):
$$
\mathcal{W}_N\bigl(h; U_2(\boldsymbol{\sigma})\bigr) := \frac{1}{N} \sum_{t = 0}^{N - 1} e\bigl(h \, 2^t U_2(\boldsymbol{\sigma})\bigr), \qquad
\widetilde{\mathcal{W}}_N\bigl(h; U_2(\boldsymbol{\sigma})\bigr) := \frac{1}{N} \sum_{t = 0}^{N - 1} e\!\left(h \, 2^{r(t)} \left(\Phi_{j(t) - 1}(\boldsymbol{\sigma}) + \frac{2^{k_{j(t)} - 1}}{p_{j(t)}(\boldsymbol{\sigma})}\right)\right). \tag{2.10}
$$

#### Theorem 2.3 (All-shift finite-bandwidth Fejér bridge to named digit statistics and $\dim_{\mathrm{FS}} > 1/2$, and conditional base-$2$ normality under $(\mathrm{UDG}_A)$)
*Evidence label: `Paper proof` (unconditional proof of clauses (1)–(3), including the conditional implication $(\mathrm{UDG}_A) \implies \text{a.s. base-2 normality and } \dim_{\mathrm{FS}} = 1$; whether $(\mathrm{UDG}_A)$ holds unconditionally for $U_2$ at $\alpha = 1/2$ remains `Open`; finite inequalities verified in Check 3 of [`check_prime_entropy_correlations.py`](check_prime_entropy_correlations.py)).*

1. **Uniform all-shift finite-bandwidth Fejér bridge to named binary digit/word frequencies:** For **every** $\boldsymbol{\sigma} \in \Omega_0$ with $U_2(\boldsymbol{\sigma}) \notin \mathbb{Q}$ (which holds $\mathbb{P}_{1/2}$-almost surely by `GF-600` Theorem 2.2(2)), **every** finite bandwidth $H_0 \in \mathbb{Z}_{\ge 1}$, **every** word length $L \ge 1$ and word $w \in \Sigma_2^L$, and **every** cut $N \ge 1$ (across all shifts, mid-pool cuts, and partial classes), the empirical sliding word frequency $f_N(U_2(\boldsymbol{\sigma}); w)$ satisfies
   $$
   \Bigl|f_N\bigl(U_2(\boldsymbol{\sigma}); w\bigr) - 2^{-L}\Bigr|
   \;\le\; \underbrace{\frac{\sqrt{2}}{\sqrt{H_0 + 1}}}_{\text{bandwidth uncertainty}}
   + \sum_{h = 1}^{H_0} \frac{2}{\pi h} \left(1 - \frac{h}{H_0 + 1}\right) \Bigl|\widetilde{\mathcal{W}}_N\bigl(h; U_2(\boldsymbol{\sigma})\bigr)\Bigr|
   + \frac{J(N)}{N} \, C_2(H_0), \tag{2.11}
   $$
   where $C_2(H_0) := \sum_{h = 1}^{H_0} \frac{2}{\pi h}\bigl(2 \log_2(\frac{5 \pi h}{4}) + 4\bigr) = O(\log H_0 \cdot \log \log(H_0 + 3))$ and $\frac{J(N)}{N} = O\bigl(\frac{1}{\log N}\bigr)$ is deterministic and independent of $\boldsymbol{\sigma}$.
   - *Named digit statistic specialization ($L = 1, w = 1$, binary digit-`1` frequency $f_N(U_2(\boldsymbol{\sigma}); 1)$):* Already at **finite bandwidth $H_0 = 8$**, the uncertainty term is $\frac{\sqrt{2}}{3} < 0.47141 < \frac{1}{2}$, so any bound $\limsup_{N \to \infty} \max_{1 \le h \le 8} |\widetilde{\mathcal{W}}_N(h; U_2(\boldsymbol{\sigma}))| \le \eta < \frac{3 - 2\sqrt{2}}{6 c_8}$ ($c_8 := \sum_{h = 1}^8 \frac{2}{\pi h}(1 - \frac{h}{9}) < 1.24$) forces strictly positive lower density of both `0` and `1` ($0 < \underline{f}(U_2; 1) \le \overline{f}(U_2; 1) < 1$, hence $D^+(U_2; 2) < 1$).
2. **Scale-by-scale finite-bandwidth bridge to strict $\dim_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2) \ge \beta > 1/2$:** For every finite string $v \in \Sigma_2^m$, block length $L \ge 1$ with $m \ge L$ ($q := \lfloor m / L \rfloor \ge 1$, $M := m - L + 1$), and word $w \in \Sigma_2^L$, the aligned and sliding empirical probabilities obey the exact finite inequality
   $$
   \frac{c_w^{\mathrm{al}}(v)}{q} \;\le\; L \, \frac{c_w^{\mathrm{sl}}(v)}{M}. \tag{2.12}
   $$
   Consequently, fix any target dimension $\beta \in \bigl(\frac{1}{2},\, 1\bigr]$ and set $H(L) := \bigl\lceil 8 \cdot 4^{\beta L} \bigr\rceil$ for each $L \ge 1$. If a realization $\boldsymbol{\sigma} \in \Omega_{1/2}$ with $U_2(\boldsymbol{\sigma}) \notin \mathbb{Q}$ satisfies, for some constant $A_0 < \infty$ independent of $L$,
   $$
   \limsup_{N \to \infty} \sum_{h = 1}^{H(L)} \frac{2}{\pi h} \left(1 - \frac{h}{H(L) + 1}\right) \Bigl|\widetilde{\mathcal{W}}_N\bigl(h; U_2(\boldsymbol{\sigma})\bigr)\Bigr| \;\le\; A_0 \, 2^{-\beta L} \qquad (\forall L \in \mathbb{Z}_{\ge 1}), \tag{2.13}
   $$
   then $\limsup_{N \to \infty} \max_{w \in \Sigma_2^L} f_N(U_2(\boldsymbol{\sigma}); w) \le (A_0 + \frac{3}{2}) 2^{-\beta L}$ for every $L \ge 1$, and
   $$
   \dim_{\mathrm{FS}}\bigl(U_2(\boldsymbol{\sigma}); 2\bigr) = \underline{h}_{\mathrm{blk}}\bigl(U_2(\boldsymbol{\sigma}); 2\bigr) \;\ge\; \beta \;>\; \frac{1}{2}. \tag{2.14}
   $$
3. **Conditional promotion to base-$2$ normality and $\dim_{\mathrm{FS}} = \mathrm{Dim}_{\mathrm{FS}} = 1$ under uniform coprime dyadic-dilation pool gap $(\mathrm{UDG}_A)$:** Formulate:
   > **Hypothesis $(\mathrm{UDG}_A)$:** *There exist constants $A > 0$, $c_* > 0$, and $k_* \ge 4$ such that for every class $k \ge k_*$, every large pool $v \in \mathcal{L}_k(\tau_k^{(0)})$ (Proposition 1.2(2)), and every integer frequency $\xi \in \mathbb{Z}$ **coprime to the pool denominator** ($\gcd(\xi, D_{k, v}) = 1$), $|\Psi_{k, v}(\xi)| \le 1 - c_* / k^A$.* *(Note that Theorem 1.3(4) unconditionally establishes $(\mathrm{UDG}_2)$ for $1 \le |\xi| \le 2^{\lfloor k/4 \rfloor}$, where $|\xi| < 2^{k - 1} \le \min \mathcal{P}_{k, v}$ automatically forces $\gcd(\xi, D_{k, v}) = 1$, while Lemma 1.1(2) shows $\gcd(\xi, D_{k, v}) = 1$ cannot be dropped completely since $\Psi_{k, v}(q D_{k, v}) = 1$.)*

   **If Hypothesis $(\mathrm{UDG}_A)$ holds**, then $\mathbb{P}_{1/2}$-almost surely $U_2(\boldsymbol{\sigma})$ is **normal in base $2$** ($D_N(U_2(\boldsymbol{\sigma}); 2) \to 0$ across **all** cuts $N \to \infty$, including partial pools and partial classes) and satisfies
   $$
   \dim_{\mathrm{FS}}\bigl(U_2(\boldsymbol{\sigma}); 2\bigr) = \mathrm{Dim}_{\mathrm{FS}}\bigl(U_2(\boldsymbol{\sigma}); 2\bigr) = 1 \;>\; \frac{1}{2} = \overline{\dim}_B(K_{1/2}). \tag{2.15}
   $$

*Proof.*
(1) Put $M := H_0 + 1 \ge 2$ and let $I := I_w^{(2)} = [a, b) \subset [0, 1)$ ($\lambda := b - a = 2^{-L} \in (0, 1/2]$). First note that the proof of `GF-600` Theorem 3.1(2) uses only deterministic $(k_j, S_j)$ and the universal tail cap $0 < \eta_j(\boldsymbol{\sigma}) < \frac{5}{4} 2^{-k_j}$ (`GF-595` Lemma 2.1(1)), so $|\mathcal{W}_N(h; U_2(\boldsymbol{\sigma})) - \widetilde{\mathcal{W}}_N(h; U_2(\boldsymbol{\sigma}))| < \frac{J(N)}{N}\bigl(2 \log_2(\frac{5 \pi |h|}{4}) + 4\bigr)$ holds **uniformly for every $\boldsymbol{\sigma} \in \Omega_0$**. Let $\delta := \frac{1}{2 \sqrt{2 M}} \in (0, \frac{1}{4}]$. On $\mathbb{T}$, Fejér's kernel $K_M(u) = \sum_{|h| < M} (1 - \frac{|h|}{M}) e(h u) \ge 0$ satisfies $\int_{\mathbb{T}} K_M(u) \, du = 1$ and (using $-\frac{d}{du}\cot(\pi u) = \frac{\pi}{\sin^2(\pi u)}$, $\tan(\pi \delta) > \pi \delta$, and $\pi^2 > 8$)
$$
\int_{\|u\|_{\mathbb{T}} \ge \delta} K_M(u) \, du
\;\le\; \frac{2}{M} \int_{\delta}^{1 / 2} \frac{du}{\sin^2(\pi u)}
= \frac{2 \cot(\pi \delta)}{\pi M}
\;<\; \frac{2}{\pi^2 M \delta}
\;<\; \frac{1}{4 M \delta}.
$$
- *Minorant $P_M^-(x) \le \mathbf{1}_I(x)$:*
  - If $\lambda \le 2 \delta$, $\mathbf{1}_I(x) \ge 0 \ge \lambda - 2 \delta - \frac{1}{4 M \delta} = \lambda - \frac{\sqrt{2}}{\sqrt{M}}$ trivially (with zero $h \ne 0$ modes).
  - If $\lambda > 2 \delta$, put $g_-(x) := (\mathbf{1}_{[a + \delta, b - \delta]} * K_M)(x) \ge 0$. For $x \notin I$, $\|x - y\|_{\mathbb{T}} \ge \delta$ for all $y \in [a + \delta, b - \delta]$, so $g_-(x) \le \int_{\|u\| \ge \delta} K_M(u) \, du \le \frac{1}{4 M \delta}$; for $x \in I$, $g_-(x) - \frac{1}{4 M \delta} \le 1 - \frac{1}{4 M \delta} < 1 = \mathbf{1}_I(x)$. Thus $P_M^-(x) := g_-(x) - \frac{1}{4 M \delta} \le \mathbf{1}_I(x)$ for **all** $x \in \mathbb{T}$, with $\widehat{P_M^-}(0) = \lambda - 2 \delta - \frac{1}{4 M \delta} = \lambda - \frac{\sqrt{2}}{\sqrt{M}}$ and $|\widehat{P_M^-}(h)| = (1 - \frac{|h|}{M}) \bigl|\int_{a + \delta}^{b - \delta} e(-h y) \, dy\bigr| \le (1 - \frac{|h|}{M}) \frac{1}{\pi |h|}$ ($1 \le |h| \le H_0$).
- *Majorant $P_M^+(x) \ge \mathbf{1}_I(x)$:* Apply the minorant construction to the complementary arc $\mathbb{T} \setminus I$ of length $1 - \lambda > 1/2 > 2 \delta$, obtaining $Q_M^-(x) \le 1 - \mathbf{1}_I(x)$, and set $P_M^+(x) := 1 - Q_M^-(x) \ge \mathbf{1}_I(x)$; then $\widehat{P_M^+}(0) = \lambda + \frac{\sqrt{2}}{\sqrt{M}}$ and $|\widehat{P_M^+}(h)| = |\widehat{Q_M^-}(h)| \le (1 - \frac{|h|}{M}) \frac{1}{\pi |h|}$ ($1 \le |h| \le H_0$).

Since $U_2(\boldsymbol{\sigma}) \notin \mathbb{Q}$, `GF-595` Lemma 3.1(2) identifies $f_N(U_2(\boldsymbol{\sigma}); w) = \frac{1}{N} \sum_{t = 0}^{N - 1} \mathbf{1}_I(\{2^t U_2(\boldsymbol{\sigma})\})$. Averaging $P_M^-(\{2^t U_2\}) \le \mathbf{1}_I(\{2^t U_2\}) \le P_M^+(\{2^t U_2\})$ over $0 \le t < N$, pairing $\pm h$ ($1 \le h \le H_0$), and substituting $|\mathcal{W}_N(h) - \widetilde{\mathcal{W}}_N(h)|$ yields (2.11).

(2) Write $m = q L + r_{\mathrm{rem}}$ with $0 \le r_{\mathrm{rem}} \le L - 1$. Then $M = m - L + 1 = q L - (L - 1 - r_{\mathrm{rem}}) \le q L$, while every aligned block $v_{(t - 1) L + 1} \cdots v_{t L}$ ($1 \le t \le q$) is one of the $M$ sliding windows $v_i \cdots v_{i + L - 1}$ ($i = (t - 1) L + 1 \le (q - 1) L + 1 \le M$), so $c_w^{\mathrm{al}}(v) \le c_w^{\mathrm{sl}}(v)$ and $\frac{c_w^{\mathrm{al}}(v)}{q} = \frac{L c_w^{\mathrm{al}}(v)}{q L} \le \frac{L c_w^{\mathrm{sl}}(v)}{M}$, proving (2.12). Under (2.13) with $H(L) = \lceil 8 \cdot 4^{\beta L} \rceil$ ($\frac{\sqrt{2}}{\sqrt{H(L) + 1}} < \frac{1}{2} 2^{-\beta L}$) and $\beta \le 1 \implies 2^{-L} \le 2^{-\beta L}$, (2.11) gives $\limsup_{N \to \infty} \max_{w \in \Sigma_2^L} f_N(U_2(\boldsymbol{\sigma}); w) \le (A_0 + \frac{3}{2}) 2^{-\beta L}$. Applying (2.12) to $v = U_2(\boldsymbol{\sigma}) \upharpoonright_m^{(2)}$ ($M = m - L + 1$, where $c_w^{\mathrm{sl}}(v) / M = f_M(U_2(\boldsymbol{\sigma}); w)$ by `GF-595` Lemma 3.1(2)) gives $\limsup_{m \to \infty} \max_{w \in \Sigma_2^L} \frac{c_w^{\mathrm{al}}(U_2 \upharpoonright_m^{(2)})}{\lfloor m / L \rfloor} \le L(A_0 + \frac{3}{2}) 2^{-\beta L}$. Since Shannon entropy dominates min-entropy ($\sum_w p_w \log_2(1/p_w) \ge \log_2(1/\max_w p_w)$), $\liminf_{m \to \infty} h_{2, L}^{\mathrm{al}}(U_2 \upharpoonright_m^{(2)}) \ge \beta - \frac{\log_2(L(A_0 + 3/2))}{L}$ for every $L \ge 1$; letting $L \to \infty$ via `GF-600` Theorem 2.2(3) gives (2.14).

(3) Assume $(\mathrm{UDG}_A)$ and fix any $h \in \mathbb{Z} \setminus \{0\}$. Set $z_t := e\bigl(h 2^{r(t)}(\Phi_{j(t) - 1}(\boldsymbol{\sigma}) + 2^{k_{j(t)} - 1}/p_{j(t)}(\boldsymbol{\sigma}))\bigr)$ ($|z_t| = 1$) so $\widetilde{\mathcal{W}}_N(h; U_2) = \frac{1}{N} \sum_{t = 0}^{N - 1} z_t$. For large $N$, apply the elementary Weyl-difference inequality (1.14) on $[0, N)$ with window $W := \bigl\lfloor (\log_2 N)^3 \bigr\rfloor \ge 2$:
$$
\mathbb{E}_{\mathbb{P}_{1/2}}\Bigl[\bigl|\widetilde{\mathcal{W}}_N(h; U_2)\bigr|^2\Bigr]
\;\le\; \frac{2}{W} + \frac{4}{N W} \sum_{d = 1}^{W - 1} \sum_{t = 0}^{N - 1 - d} \Bigl|\mathbb{E}_{\mathbb{P}_{1/2}}\bigl[z_{t + d} \overline{z_t}\bigr]\Bigr|. \tag{2.16}
$$
Discard the initial $t < \sqrt{N}$ ($\le \sqrt{N}$ terms per $d$) and all shifts $t$ where $[t, t + d]$ straddles a class boundary $S_{M_k}$ ($\le K(N) W = O((\log N)^4)$ terms per $d$); together they contribute $O(N^{-1/2})$ to (2.16). For every remaining $t \in [\sqrt{N}, N - 1 - d]$, both $t$ and $t + d$ lie strictly inside the **same** digit-length class $k = k(t)$, where $S_{M_k} > \sqrt{N}$ implies $k \cdot 2^k \ge \sqrt{N}$, hence $k - 1 \ge \frac{1}{2} \log_2 N - \log_2 \log_2 N - O(1) \ge \max(k_*, 4)$ for large $N$. Writing $A_t := t - S_{M_{k - 1}} \ge 0$, iterating $\Phi_j = \{2^k(\Phi_{j - 1} + 2^{k - 1}/p_j)\}$ from the start of class $k$ expresses the phase of $z_{t + d} \overline{z_t}$ modulo $1$ as
$$
h \bigl(2^{A_t + d} - 2^{A_t}\bigr) \Phi_{M_{k - 1}}(\boldsymbol{\sigma}) + R_{t, d}(\boldsymbol{\sigma}_k)
= h (2^d - 1) 2^{A_t} \, \Phi_{M_{k - 1}}(\boldsymbol{\sigma}) + R_{t, d}(\boldsymbol{\sigma}_k),
$$
where $R_{t, d}(\boldsymbol{\sigma}_k)$ depends **only** on the class-$k$ pool permutations $\boldsymbol{\sigma}_k$, which are independent of $\mathcal{F}_{\le k - 1}$. Conditioning on $\boldsymbol{\sigma}_k$ and $\mathcal{F}_{< k - 1}$ and applying Lemma 1.1(1) sequentially backward across **all** pools $v \in \mathcal{U}_{k - 1}^{1/2}(2)$ of the **completed** preceding class $k - 1$ yields
$$
\Bigl|\mathbb{E}_{\mathbb{P}_{1/2}}\bigl[z_{t + d} \overline{z_t}\bigr]\Bigr|
\;\le\; \prod_{v \in \mathcal{U}_{k - 1}^{1/2}(2)} \Bigl|\Psi_{k - 1, v}\Bigl(h (2^d - 1) 2^{A_t + E_v}\Bigr)\Bigr|, \tag{2.17}
$$
where $E_v := (k - 1) \sum_{w \in \mathcal{U}_{k - 1}^{1/2}(2),\, w > v} m_{k - 1, w} \in \mathbb{N}$. Because $k - 1 \ge 4$, every prime $p \in \mathcal{P}_{k - 1}(2)$ is **odd** and satisfies $p \ge 2^{k - 2}$, so $p \mid h(2^d - 1) 2^{A_t + E_v} \iff p \mid |h|(2^d - 1)$. Since $1 \le |h|(2^d - 1) < |h| 2^W$, the number of distinct primes $p \ge 2^{k - 2}$ dividing $|h|(2^d - 1)$ is strictly less than $\frac{W + \log_2 |h|}{k - 2} = O_h((\log N)^2)$. As the pools $\mathcal{P}_{k - 1, v}$ are pairwise disjoint, at most $O_h((\log N)^2)$ pools $v \in \mathcal{L}_{k - 1}(\tau_{k - 1}^{(0)})$ contain a prime factor of $|h|(2^d - 1)$; on every remaining large pool $v$ — of which Proposition 1.2(2) guarantees at least $\frac{1}{35} Q_{k - 1} - O_h((\log N)^2) \gg \frac{N^{1/4}}{\sqrt{\log N}}$ — we have $\gcd\bigl(h(2^d - 1) 2^{A_t + E_v},\, D_{k - 1, v}\bigr) = 1$, so $(\mathrm{UDG}_A)$ bounds its factor in (2.17) by $1 - c_* / (k - 1)^A$. Multiplying over those $\gg N^{1/4} / \sqrt{\log N}$ pools bounds $|\mathbb{E}[z_{t + d} \overline{z_t}]| \le \exp\bigl(-c' N^{1/4} (\log N)^{-A - 1/2}\bigr)$, so (2.16) gives $\mathbb{E}_{\mathbb{P}_{1/2}}\bigl[|\widetilde{\mathcal{W}}_N(h; U_2)|^2\bigr] \ll_h W^{-1} = O_h\bigl((\log N)^{-3}\bigr)$.

Along $N_m := \lfloor \exp(m^{3/4}) \rfloor$ ($m \ge 1$), Markov's inequality gives $\sum_{m = 1}^\infty \mathbb{P}_{1/2}\bigl(|\widetilde{\mathcal{W}}_{N_m}(h; U_2)| > m^{-1/4}\bigr) \ll_h \sum_{m = 1}^\infty m^{1/2} m^{-9/4} = \sum_{m = 1}^\infty m^{-7/4} < \infty$, so $\widetilde{\mathcal{W}}_{N_m}(h; U_2) \to 0$ $\mathbb{P}_{1/2}$-a.s. by First Borel–Cantelli. For every $N \in [N_m, N_{m + 1}]$, $|N \widetilde{\mathcal{W}}_N - N_m \widetilde{\mathcal{W}}_{N_m}| \le N - N_m \le N_{m + 1} - N_m = O(m^{-1/4} N_m)$ gives $|\widetilde{\mathcal{W}}_N(h; U_2)| \le |\widetilde{\mathcal{W}}_{N_m}(h; U_2)| + \frac{2(N_{m + 1} - N_m)}{N_m} \to 0$ across **all** $N \to \infty$, whence $\mathcal{W}_N(h; U_2) \to 0$ by uniform tail elimination. Intersecting over countable $h \in \mathbb{Z} \setminus \{0\}$ gives $\mathbb{P}_{1/2}$-a.s. base-$2$ normality by Weyl's criterion, and every base-$2$ normal number has $\dim_{\mathrm{FS}}(x; 2) = \mathrm{Dim}_{\mathrm{FS}}(x; 2) = 1$ (since $f_N(x; w) \to 2^{-L}$ forces $h_{2, L}^{\mathrm{al}}(x \upharpoonright_m^{(2)}) \to 1$ for every $L \ge 1$). $\square$

---

## 3. Deterministic increasing order, retained-phase coupled mixed Weyl term, and $\alpha \in \{0, 1/2, 1\}$ comparison (E3: E82-5)

### 3.1 Isolation of the retained-phase coupled mixed Weyl term and three-regime comparison

Decompose the tail-free base-$2$ Weyl sum (2.10) across completed classes $2 \le k < K(N)$ and the partial active class $K(N)$:
$$
\widetilde{\mathcal{W}}_N\bigl(h; U_2(\boldsymbol{\sigma})\bigr)
= \sum_{k = 2}^{K(N) - 1} \frac{k \, m_k}{N} \left(\frac{1}{k} \sum_{r = 0}^{k - 1} \mathcal{M}_{2, k}(h, r; \boldsymbol{\sigma})\right) + \frac{\mathcal{R}_{2, K(N)}(h; N, \boldsymbol{\sigma})}{N}, \qquad
\mathcal{M}_{2, k}(h, r; \boldsymbol{\sigma}) := \frac{1}{m_k} \sum_{m = 1}^{m_k} \mathcal{T}_{2, k, m}(h, r; \boldsymbol{\sigma}), \tag{3.1}
$$
where, expanding $\Phi_{M_{k - 1} + m - 1}(\boldsymbol{\sigma})$ from the **pre-class incoming phase $\Phi_{M_{k - 1}}(\boldsymbol{\sigma})$** (`GF-600` eq. (3.3), valid for every $\boldsymbol{\sigma} \in \Omega_0$), each individual $(k, m, r)$ coupled mixed Weyl term ($1 \le m \le m_k$, $0 \le r < k$) is
$$
\mathcal{T}_{2, k, m}(h, r; \boldsymbol{\sigma})
:= \underbrace{e\Bigl(h \, 2^{(m - 1) k + r} \, \Phi_{M_{k - 1}}(\boldsymbol{\sigma})\Bigr)}_{\text{retained incoming history phase}}
\cdot \underbrace{\left(\prod_{i = 1}^{m - 1} e\!\left(\frac{h \, 2^{(m - i + 1) k - 1 + r} \bmod p_{M_{k - 1} + i}(\boldsymbol{\sigma})}{p_{M_{k - 1} + i}(\boldsymbol{\sigma})}\right)\right)}_{\text{intra-class lag coupling}}
\cdot \underbrace{e\!\left(\frac{h \, 2^{k - 1 + r}}{p_{M_{k - 1} + m}(\boldsymbol{\sigma})}\right)}_{\text{current-slot reciprocal phase}}. \tag{3.2}
$$

#### Theorem 3.1 (Retained-phase mixed Weyl comparison across $\alpha \in \{0, 1/2, 1\}$ and finite-lag incoming-phase truncation barrier for $U_2^{\mathrm{nat}}$)
*Evidence label: `Paper proof` (finite comparisons at $k = 5$ and $k = 10$, multi-shift natural-order evaluations $\mathcal{M}_{2, 10}^{\mathrm{nat}}(1; r)$, and $57$ primorial lag-truncation denominators verified in Check 4 of [`check_prime_entropy_correlations.py`](check_prime_entropy_correlations.py); normality of $U_b^{\mathrm{nat}}$ remains `Open`).*

1. **Exact conditional factorization retaining the pre-class incoming phase ($\forall \alpha \in [0, 1]$):** Let $\mathcal{F}_{< k}$ denote the $\sigma$-algebra of classes $2 \le k' \le k - 1$ (which determines $\Phi_{M_{k - 1}}$ deterministically; at $\alpha = 1$, $\Phi_{M_{k - 1}} = \Phi_{M_{k - 1}}^{\mathrm{nat}}$ is unconditionally deterministic). For every $\alpha \in [0, 1]$, $h \in \mathbb{Z} \setminus \{0\}$, $k \ge 2$, $1 \le m \le m_k$, and $0 \le r < k$,
   $$
   \mathbb{E}_{\mathbb{P}_\alpha}\Bigl[\mathcal{T}_{2, k, m}(h, r; \boldsymbol{\sigma}) \;\Big|\; \mathcal{F}_{< k}\Bigr]
   = e\Bigl(h \, 2^{(m - 1) k + r} \, \Phi_{M_{k - 1}}\Bigr) \, \mathcal{K}_{2, k, m}^{(\alpha)}(h, r), \tag{3.3}
   $$
   where $\mathcal{K}_{2, k, m}^{(\alpha)}(h, r) := \mathbb{E}_{\boldsymbol{\sigma}_k \sim \mathbb{P}_{\alpha, k}}\bigl[\prod_{i = 1}^m e\bigl(h 2^{(m - i + 1) k - 1 + r} / p_{M_{k - 1} + i}(\boldsymbol{\sigma}_k)\bigr)\bigr]$.
2. **Sharp three-regime separation on the single-slot kernel $\mathcal{K}_{2, k, 1}^{(\alpha)}(h, r)$ (retaining $\Phi_{M_{k - 1}}$ with zero intra-class history):**
   - **$\alpha = 0$ (exponential shift decay independent of $\Phi_{M_{k - 1}}$):** For every fixed $h \in \mathbb{Z} \setminus \{0\}$ and fixed internal shift $r \in \mathbb{Z}_{\ge 1}$, as $k \to \infty$,
     $$
     \lim_{k \to \infty} \mathcal{K}_{2, k, 1}^{(0)}(h, r)
     = 2 \int_{1 / 2}^{1} e\!\left(\frac{h \, 2^{r - 1}}{t}\right) dt, \qquad
     \left|2 \int_{1 / 2}^{1} e\!\left(\frac{h \, 2^{r - 1}}{t}\right) dt\right| \;\le\; \frac{2}{\pi |h| \, 2^{r - 1}}. \tag{3.4}
     $$
     *(Contrast $r = 0$, where $\mathcal{K}_{2, k, 1}^{(0)}(1, 0) \to \mathcal{I}_2(1) \ne 0$ with $\mathrm{Im}\,\mathcal{I}_2(1) < -1/6$ by `GF-600` Prop. 3.2(2), while averaging over shifts $r \ge 1$ decays geometrically without touching $\Phi_{M_{k - 1}}$.)*
   - **$\alpha = 1/2$ (top-half frozen kernel locking $|\mathcal{K}_{2, k, 1}^{(1/2)}(h, r)| \to 1$):** Let $u_1 = u_1(k) \in \mathcal{U}_k^{1/2}(2)$ be the first nonempty pool of class $k$. For every $h \in \mathbb{Z} \setminus \{0\}$ and every top-half shift $0 \le r < s_k = \lfloor k/2 \rfloor$,
     $$
     \left|\mathcal{K}_{2, k, 1}^{(1/2)}(h, r) - e\!\left(\frac{h \, 2^{s_k - 1 + r}}{u_1}\right)\right|
     \;\le\; 2 \pi |h| \, 2^{r - (s_k - 1)}, \qquad
     \bigl|\mathcal{K}_{2, k, 1}^{(1/2)}(h, r)\bigr| \;\ge\; 1 - 2 \pi |h| \, 2^{r - (s_k - 1)}. \tag{3.5}
     $$
     In particular, for every fixed $(h, r)$, $|\mathcal{K}_{2, k, 1}^{(1/2)}(h, r)| \to 1$ as $k \to \infty$ (witnessed at $k = 10, r = 2$ by $|\mathcal{K}_{2, 10, 1}^{(0)}(1, 2)| \in [0.146065, 0.146066]$ vs. $|\mathcal{K}_{2, 10, 1}^{(1/2)}(1, 2)| \in [0.917737, 0.917738]$ in Check 4): restricting draws to $\lfloor k/2 \rfloor$-prefix pools destroys single-slot top-half shift cancellation and forces top-half cancellation to rely entirely on cross-pool history products $\prod_{v < u} \Psi_{k, v}$.
   - **$\alpha = 1$ (deterministic natural order $U_2^{\mathrm{nat}}$):** $|\Omega_{1, k}| = 1$ forces $|\mathcal{K}_{2, k, m}^{(1)}(h, r)| = 1$ for **all** $(k, m, r)$, so any cancellation in $\mathcal{M}_{2, k}^{\mathrm{nat}}(h; r) = \frac{1}{m_k} \sum_{m = 1}^{m_k} \mathcal{T}_{2, k, m}(h, r; \boldsymbol{\sigma}^{\mathrm{nat}})$ and $\widetilde{\mathcal{W}}_N(h; U_2^{\mathrm{nat}})$ must come purely from deterministic arithmetic oscillation across $(m, r)$.
3. **Exact primorial-denominator barrier against finite-lag incoming-phase truncations in $U_2^{\mathrm{nat}}$:** For any fixed memory depth $d_0 \in \mathbb{N}$ (e.g. $d_0 = 0$ zero-offset `GF-590`, or $d_0 = 1$ nearest-neighbor pair approximation $\Phi_{j - 1}^{\mathrm{lag1}} := \{2^{2 k_{j - 1} - 1} / p_{j - 1}\}$), define the depth-$d_0$ truncated incoming offset at slot $j > d_0 + 2$ in $U_2^{\mathrm{nat}}$ by retaining only the last $d_0$ primes $p_{j - d_0}, \dots, p_{j - 1}$:
   $$
   \Phi_{j - 1}^{(\mathrm{lag}\, d_0)} := \left\{\sum_{i = j - d_0}^{j - 1} \frac{2^{S_{j - 1} - S_{i - 1} + k_i - 1} \bmod p_i}{p_i}\right\}.
   $$
   Then for **every** slot $j \ge d_0 + 3$, the omitted deterministic incoming-phase remainder
   $$
   \Delta_{j - 1}^{(d_0)} := \bigl\{\Phi_{j - 1}^{\mathrm{nat}} - \Phi_{j - 1}^{(\mathrm{lag}\, d_0)}\bigr\}
   = \bigl\{2^{S_{j - 1} - S_{j - d_0 - 1}} \, \Phi_{j - d_0 - 1}^{\mathrm{nat}}\bigr\} \in (0, 1) \cap \mathbb{Q} \tag{3.6}
   $$
   has **exact reduced denominator $\prod_{i = 2}^{j - d_0 - 1} p_i$** (every odd prime $3 = p_2 < \cdots < p_{j - d_0 - 1}$ persists with nonzero numerator residue, including $p_2 = 3$ contributing $\in \{1/3, 2/3\}$ at every slot). Thus no bounded-depth Markov truncation of $\Phi_{j - 1}^{\mathrm{nat}}$ approximates the true coupled phase of $U_2^{\mathrm{nat}}$.

*Proof.*
(1) Immediate from (3.2) since $\Phi_{M_{k - 1}}$ is $\mathcal{F}_{< k}$-measurable and $\boldsymbol{\sigma}_k$ is independent of $\mathcal{F}_{< k}$.

(2) At $\alpha = 0$, $\mathcal{K}_{2, k, 1}^{(0)}(h, r) = \frac{1}{m_k} \sum_{p \in \mathcal{P}_k(2)} e(h 2^{r - 1} / (p / 2^k))$ converges to $2 \int_{1/2}^1 e(h 2^{r - 1}/t) \, dt$ by `GF-600` Proposition 3.2(1) applied to $F(t) = e(h 2^{r - 1}/t) \in C^1([1/2, 1])$. Substituting $v = 1/t \in [1, 2]$ ($dt = -dv / v^2$) and integrating by parts with $e(M v) \, dv = \frac{d(e(M v))}{2 \pi i M}$ ($M := h 2^{r - 1} \ne 0$) gives
$$
\left|2 \int_{1}^{2} \frac{e(M v)}{v^2} \, dv\right|
= 2 \left|\left[\frac{e(M v)}{2 \pi i M v^2}\right]_{1}^{2} + \frac{1}{\pi i M} \int_{1}^{2} \frac{e(M v)}{v^3} \, dv\right|
\;\le\; \frac{1}{\pi |M|} \left(1 + \frac{1}{4} + 2 \int_1^2 \frac{dv}{v^3}\right)
= \frac{1}{\pi |M|} \left(\frac{5}{4} + \frac{3}{4}\right) = \frac{2}{\pi |h| \, 2^{r - 1}},
$$
proving (3.4). At $\alpha = 1/2$, $p_{M_{k - 1} + 1}$ is uniform on $\mathcal{P}_{k, u_1}$; by (2.5), every $p \in \mathcal{P}_{k, u_1}$ satisfies $\bigl|\frac{h 2^{k - 1 + r}}{p} - \frac{h 2^{s_k - 1 + r}}{u_1}\bigr| = |h| 2^r \varepsilon(p) < |h| 2^{r - (s_k - 1)}$, and $|e(x) - e(y)| \le 2 \pi |x - y|$ averages over $p \in \mathcal{P}_{k, u_1}$ to (3.5). At $\alpha = 1$, $\mathbb{P}_{1, k}$ is a point mass on a single prime tuple, giving $|\mathcal{K}^{(1)}| = 1$.

(3) Subtracting $\Phi_{j - 1}^{(\mathrm{lag}\, d_0)}$ from $\Phi_{j - 1}^{\mathrm{nat}}$ cancels slots $j - d_0 \le i \le j - 1$ modulo $1$ and leaves $\sum_{i = 1}^{j - d_0 - 1} \frac{2^{S_{j - 1} - S_{i - 1} + k_i - 1} \bmod p_i}{p_i} \equiv 2^{S_{j - 1} - S_{j - d_0 - 1}} \Phi_{j - d_0 - 1}^{\mathrm{nat}} \pmod 1$. By `GF-595` Theorem 1.1(2), $2^{S_{j - d_0 - 1}} \alpha_{j - d_0 - 1}^{\mathrm{nat}}$ has exact reduced denominator $\prod_{i = 2}^{j - d_0 - 1} p_i$ (as $p_1 = 2$ contributes an integer and $p_2, \dots, p_{j - d_0 - 1}$ are distinct odd primes); multiplying by $2^{S_{j - 1} - S_{j - d_0 - 1}}$, which is coprime to every odd prime $p_i$ ($2 \le i \le j - d_0 - 1$), preserves exact reduced denominator $\prod_{i = 2}^{j - d_0 - 1} p_i > 1$ modulo $1$. $\square$

---

### 3.2 Side-by-side comparison across $\alpha \in \{0, 1/2, 1\}$ and strict benchmark separation

| Property (construction radix $b = 2$) | $\alpha = 0$ (`GF-595`) | $\alpha = 1/2$ (`GF-600` + Phase 82 Package E) | $\alpha = 1$ (`GF-595`, `GF-600` + Phase 82 Package E) |
| --- | --- | --- | --- |
| **Prefix length $s_k$ & pool geometry ($k \ge 2$)** | $s_k = 0$, $Q_k = 1$ full-class pool of width $2^k$; $\|\Omega_{0, k}\| = m_k!$ | $s_k = \lfloor k/2 \rfloor$, $Q_k = 2^{s_k - 1}$ pools of width $y_k = 2^{\lceil k/2 \rceil}$; $\ge \frac{1}{35} Q_k$ ($\ge \frac{1}{9} Q_k$ asymp.) large pools $m_{k, u} \asymp y_k / k$ | $s_k = k$, $Q_k = 2^{k - 1}$ pools of width $1$ ($m_{k, u} \in \{0, 1\}$); $\|\Omega_{1, k}\| = 1$ ($U_2^{\mathrm{nat}}$) |
| **Measure & support dimensions / shift-$0$ ensemble entropy** | $\dim_H(\mu_0) = \overline{\dim}_B(K_0) = 1$; $\lim \frac{1}{n} H_2(U_2 \upharpoonright_n^{(2)}) = 1$ | $\dim_H(\mu_{1/2}) = \overline{\dim}_B(K_{1/2}) = 1/2$; $\lim \frac{1}{n} H_2(U_2 \upharpoonright_n^{(2)}) = 1/2$ (`Prop. 2.1(1)`) | $\dim_H(\mu_1) = \overline{\dim}_B(K_1) = 0$ (atom $\{U_2^{\mathrm{nat}}\}$); $H_2 = 0$ |
| **Typical shift-orbit $\dim_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2)$ & normality** | **$\dim_{\mathrm{FS}} = 1$ & a.s. absolutely normal** (`Paper proof`) | **$\frac{1}{2} \le \dim_{\mathrm{FS}} \le \mathrm{Dim}_{\mathrm{FS}} \le 1$ & $U_2 \notin \mathbb{Q}$ a.s.** (`Paper proof`); strict $\dim_{\mathrm{FS}} > 1/2$ & normality **`Open`** (reduced to `$(\mathrm{UDG}_A)$`, `Thm. 2.3(3)`) | **$0 \le \dim_{\mathrm{FS}}(U_2^{\mathrm{nat}}; 2) \le 1$**; irrationality, $\dim_{\mathrm{FS}} > 0$, & normality all **`Open`** |
| **Conditional outgoing-pool Fourier modulus $\|\Psi_{k, u}^{(\alpha)}(h)\|$** | Single pool per class | **$\le 1 - \frac{1}{484}(m_{k, u}/y_k)^2 \le 1 - c_1/k^2$** for $1 \le \|h\| \le 2^{\lfloor k/4 \rfloor}$ on $u \in \mathcal{L}_k$, while $\Psi_{k, u}(q D_{k, u}) = 1$ (`Lem. 1.1`, `Thm. 1.3`) | **$\equiv 1$** identically for all $(k, u, h)$ |
| **Retained-phase single-slot kernel $\|\mathcal{K}_{2, k, 1}^{(\alpha)}(h, r)\|$ ($1 \le r < s_k$)** | **$\le \frac{2}{\pi \|h\| 2^{r - 1}} + o_k(1)$** (exponential shift decay independent of $\Phi_{M_{k-1}}$) | **$\ge 1 - 2\pi \|h\| 2^{r - (s_k - 1)} \to 1$** (top half frozen by pool prefix; requires cross-pool history products) | **$\equiv 1$** (requires deterministic oscillation across $(m, r)$ with full primorial history retained) |
| **Classwise Haar control $\Phi^{\mathrm{haar}}$ at midpoint cut $3 \cdot 2^{k - 2}$** | Restores midpoint proportion $< 1/2$ to **$1/2$ a.s.** | Locks midpoint proportion $< 1/2$ to **$2/3 \ne 1/2$ on every $\boldsymbol{\sigma} \in \Omega_{1/2}$** (`Thm. 2.2(3)`) | Deterministic midpoint proportion **$\to 2/3 \ne 1/2$** (`BA-321`) |

**Explicit scope boundaries and strict separation from `U_b^{\mathrm{nat}}` and [`BC-48`](../../../docs/constants/bc-48.md):**
1. **Almost-sure permutation laws do not promote natural prime order $U_b^{\mathrm{nat}}$:** Under $\mathbb{P}_\alpha$ for any $\alpha \in [0, 1)$, the single deterministic ordering $\boldsymbol{\sigma}^{\mathrm{nat}}$ has measure $0$. Neither $\mathbb{P}_0$-a.s. absolute normality (`GF-595`) nor the conditional $\mathbb{P}_{1/2}$-a.s. normality theorem under $(\mathrm{UDG}_A)$ (Theorem 2.3(3)) implies any digit-distribution, dimension, or irrationality conclusion for $U_b^{\mathrm{nat}}$ ($\alpha = 1$), which remains **`Open`** in every integer radix $g \ge 2$.
2. **Strict separation from the Copeland–Erdős prime decimal ([`BC-48`](../../../docs/constants/bc-48.md)):** `BC-48` ($0.235711131719\ldots_{10}$) concatenates the decimal digits of the primes $p_j$ directly without reciprocals and without continuing tails. `BC-48` is **already proved normal in base $10$** (and therefore in every base $10^r$, $r \ge 1$, and irrational) by Copeland & Erdős (1946), whereas its **transcendence** and its normality in integer radices multiplicatively independent of $10$ (such as base $2$) remain separate `Open` problems. Nothing proved or obstructed here for continuing reciprocal-prime sums $U_2(\boldsymbol{\sigma})$ or $U_b^{\mathrm{nat}}$ alters `BC-48` or any other benchmark constant in `BC-01`…`BC-50`.

---

## 4. Exact verification suite and remote Hail replay receipt (E82-5)

From the repository root (or inside an isolated temporary directory containing [`inputs.json`](inputs.json), [`check_prime_entropy_correlations.py`](check_prime_entropy_correlations.py), and [`expected_output.txt`](expected_output.txt)):

```sh
python3 -I -B notes/phase82/Primes/check_prime_entropy_correlations.py
python3 -I -B -O notes/phase82/Primes/check_prime_entropy_correlations.py
```

Both plain and `-O` executions exit with status `0` and produce `1803`-byte LF output matching [`expected_output.txt`](expected_output.txt) byte for byte (`SHA-256: efd922e6f8107be96ecef953c82ad3f5242c8b849ad9d1893b529f593f38afcf`), replayed on `Hail` (`Linux 7.0.0-43-generic x86_64`, `Python 3.14.4`) over `ssh -o BatchMode=yes hail` inside a private `/tmp/p82E-XXXXXX` workspace cleaned on `EXIT` without touching `~/wave3b-timing`:
- **Check 1 (E1 pool abundance & reverse-Markov bounds):** Verifies Erdős–Kalmár's primorial inequality $\prod_{p \le X} p \le 4^{X - 1}$ ($2 \le X \le 128$), $17$ binary classes ($2 \le k \le 18$) and $765$ $\lfloor k/2 \rfloor$-prefix pools confirming $k m_k \ge 2^{k - 1} \ge 2^k / 6$ across all tested $k$, the explicit central-binomial inequality for $13 \le k \le 18$, Montgomery–Vaughan's Brun–Titchmarsh per-pool bound $m_{k, u} < \frac{2 y_k}{(k - s_k) \log 2}$ via a certified 16-term rational $\log 2$ enclosure, and the exact finite reverse-Markov large-pool lower bound (at $k = 18$: $Q_{18} = 256, y_{18} = 512, m_{18} = 10{,}749$, max pool $53$, reverse-Markov lower bound $\ge 0.146655$ vs. actual $256/256$).
- **Check 2 (E1 conditional outgoing-offset Fourier law & rational-support barrier):** Verifies $456$ exact recurrence-to-closed-form pool transitions across four rational incoming offsets $\{0, 1/5, 3/7, 11/24\}$, $83$ certified rational-interval conditional Fourier norms $|\Psi_{k, u}(h)|$ across $m \in \{2, 3, 4, 5, 6\}$ and $h \in \{1, 2, 3, 4, 8\}$ (including sparse near-resonant $m = 2$ witness $(k, u) = (8, 13)$ with $|\Psi| \in [0.999958, 0.999959]$ vs. larger pools $(7, 6), m = 5: [0.065514, 0.065515]$ and $(10, 18), m = 6: [0.007081, 0.007082]$) against both bounds of Theorem 1.3(1), exact $D_{7, 4} = 27{,}433{,}619$ torsion periodicity and Parseval identity $= 1/24$, $3$ Kusmin–Landau second-difference derivative/sum checks, and $160$-point Fejér arc majorants.
- **Check 3 (E2 non-invariance, obstructions, controls & Fejér bridge):** Certifies $T_2$-escape of $(2, 3, 5, 7)$ into $(\frac{47657}{107520}, \frac{23881}{53760}) \subset (\frac{1}{4}, \frac{91}{96})$ disjoint from $K_{1/2}$, $43$ exact intra-pool all-shift phase expansions (2.4), Control A1 orbit defect $2/3 \notin \mathbb{Z}$, Control A2 locking all $560$ primes across $4 \le k \le 12$ to $s_k - 2$ leading `0` bits despite exact zero pool-boundary modes on $\frac{1}{15}\mathbb{Z}/\mathbb{Z}$, Control B $\Omega_{1/2}$-invariant midpoint pool-cut skew ($3330/5051$ vs. class-end $3330/6542$ at $k = 16$, contrasted with $\alpha = 0$), $1{,}792$ exhaustive aligned-vs-sliding string inequalities (2.12), and bandwidth-$H_0 \in \{4, 8, 16\}$ Fejér uncertainty bounds ($< 1/2$ at $H_0 = 8$).
- **Check 4 (E3 coupled mixed Weyl term across $\alpha \in \{0, 1/2, 1\}$ & lag-1 barrier, finite diagnostics only):** Evaluates the exhaustive class-$5$ all-shift expected coupled mixed Weyl modulus retaining $\Phi_6^{\mathrm{nat}}$ across $\alpha = 0$ ($120$ perms, $[0.046623, 0.046624]$), $\alpha = 1/2$ ($12$ perms, $[0.118751, 0.118752]$), and $\alpha = 1$ ($1$ perm, $[0.089669, 0.089670]$), certifies single-slot top-half separation at $k = 10, r = 2$ ($|\mathcal{K}^{(0)}| \in [0.146065, 0.146066]$ vs. frozen $|\mathcal{K}^{(1/2)}| \in [0.917737, 0.917738]$ vs. $|\mathcal{K}^{(1)}| = 1$), encloses natural-order mixed terms $|\mathcal{M}_{2, 10}^{\mathrm{nat}}(1; r)|$ across shifts $r \in \{0, 1, 2, 5, 9\}$ and all-shift $|\widetilde{\mathcal{W}}_{184}(1; U_2^{\mathrm{nat}})| \in [0.014971, 0.014972]$, and certifies exact primorial reduced denominators across $57$ lag-$1$ omitted-history remainders ($4 \le j \le 60$).
- **Check 5 (AST & LF purity self-audit):** Confirms `0` `ast.Assert` nodes, `0` `float` literals, `0` `float(...)` calls, `0` `ast.Div` `/` operators, and `0` CR bytes across `1174` lines.

---

## 5. Strongest adversarial objection and next decisive test

- **Strongest adversarial objection:** While Theorem 1.3 proves an unconditional conditional-Fourier contraction $|\Psi_{k, u}(h)| \le 1 - c_1 / k^2$ across exponential bandwidth $1 \le |h| \le 2^{\lfloor k/4 \rfloor}$ on a positive fraction of $\lfloor k/2 \rfloor$-prefix pools without short-interval prime assumptions, and Theorem 2.3(3) proves that extending such a polynomial spectral gap to arbitrary coprime frequencies $\gcd(\xi, D_{k, u}) = 1$ (**Hypothesis $(\mathrm{UDG}_A)$**) forces $\mathbb{P}_{1/2}$-almost-sure base-$2$ normality and $\dim_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2) = 1 > 1/2$, Control A2 (Theorem 2.2(2)) demonstrates that bounded- or single-pool-boundary Fourier control alone cannot prevent intra-pool top-half digit locking at $\dim_{\mathrm{FS}} = 1/2$. Because chaining across pools multiplies frequencies by $2^{m_{k, u} k} = 2^{\Theta(2^{k/2})}$, the Kusmin–Landau / Taylor derivative method of Theorem 1.3(3) breaks down once $|\xi| > 2^{k/2}$, leaving $(\mathrm{UDG}_A)$ — and therefore strict inequality $\dim_{\mathrm{FS}}(U_2(\boldsymbol{\sigma}); 2) > 1/2$ — **`Open`**.
- **Next decisive test:** Attack Hypothesis $(\mathrm{UDG}_A)$ directly by algebraic/multiplicative (non-Taylor) anti-concentration of the modular reciprocal phase map $p \mapsto \bigl\{\frac{\xi \, 2^{2k - 1}(2^k - 1)}{p}\bigr\} \in \mathbb{T}$ across large subsets $\mathcal{P}_{k, u} \subseteq [u 2^{\lceil k/2 \rceil}, (u + 1) 2^{\lceil k/2 \rceil}) \cap \mathbb{P}$ of size $m_{k, u} \ge \frac{2^{\lceil k/2 \rceil}}{6 k}$ for arbitrary integers $\xi$ coprime to $D_{k, u}$ (or, failing global coprime uniformity in $\xi$, prove an **averaged** dyadic-exponent bound $\frac{1}{L_k} \sum_{R \in \mathcal{R}_k} \prod_{v \in \mathcal{L}_{k - 1}} |\Psi_{k - 1, v}(h_0(2^d - 1) 2^{R + E_v})| \to 0$ exploiting variation of the intra-class shift offset $A_t = t - S_{M_{k - 1}}$ across $t \in [S_{M_{k - 1}}, S_{M_k})$ in (2.17) rather than bounding each shift $t$ pointwise in $A_t$).
