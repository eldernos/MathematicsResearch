# Independent Paper Referee 1 Report (`R3-Paper-Positive-Neon`) — Candidate S v1

- **Referee Role:** Independent Paper Referee 1 (`R3-Paper-Positive-Neon`, positive theorems, classical corollaries, H1 comparisons, Lean-to-LaTeX fidelity, and clean rebuild/replay)
- **Manuscript Audited:** Frozen **Candidate S v1** package ([papers/candidate-s-radix-discrepancy-gap-v1/](../../papers/candidate-s-radix-discrepancy-gap-v1/)) — *A sharp lower bound for the gap from maximal discrepancy of radix orbits, with applications to $\pi$ and $\log 2$*, Version 1.0, 11 December 2026
- **Audit Date:** 11 December 2026
- **Verdict:** **`Accept`**
- **Release Recommendation:** **`recommend release`** (for the audited positive-theorem, classical-corollaries, H1-comparison, Lean-composition, and PDF-reproducibility scope, subject to companion referee sign-off on Theorems 3–4 and owner license decision)

> **Evidence & Peer-Review Disclaimer.** This report is a cross-provider AI audit. **Cross-provider AI review is not independent human peer review.** Evidence categories (`Kernel-verified`, `Kernel-verified with External input`, `Paper proof`, `Finite certificate`, `External input`, `Open`) are evaluated strictly and separately throughout. No permanent benchmark status (`BC-01`…`BC-50`) is modified.

---

## 1. Frozen Package Inspection & Digest Verification

All packaged files in `papers/candidate-s-radix-discrepancy-gap-v1/` and referenced Lean sources were read directly and hashed locally (`SHA-256`). Every digest matches [VERIFICATION.md](../../papers/candidate-s-radix-discrepancy-gap-v1/VERIFICATION.md) and [metadata.toml](../../papers/candidate-s-radix-discrepancy-gap-v1/metadata.toml) byte-for-byte:

| File | Size (bytes) | Verified SHA-256 | Matches `VERIFICATION.md` |
| :--- | ---: | :--- | :--- |
| `paper.pdf` | 418,392 | `ca23783944205de63fd1e5f56cf779a3459499bbd70e693c093a5bde22abe2eb` | Exact match |
| `paper.tex` | 34,842 | `39f33403012c377a196d4fbaca9b3f9db595a508ad82a513bd09964246f560bb` | Exact match |
| `references.bib` | 9,415 | `475ed0cdac2a6ac66c89b0238de27f9e8b818aa47c51aa9415eb3c00cd9588fd` | Exact match |
| `byline.tex` | 767 | `5ef9541849cb0bd734982ee316237856712d6defa140ce7950e8441868157b61` | Exact match |
| `independent_check.py` | 18,327 | `5ddbe612c81f4ae61a22ea4f437755362a2980e20dc401675386c7e50a45fe03` | Exact match |
| `NormalityChecker/Phase60AllRadixDiscrepancy.lean` | 35,845 | `798faad04b99cfd484c3c2879dc6820305857ff07e946efd6f7f396ecc90961c` | Exact match |
| `NormalityChecker/Phase61DiscrepancySharpness.lean` | 64,651 | `260b00cd018ac8f0d2aa8f00db8ded16fcb823b6efa84829ba3dfac1904e35fd` | Exact match |
| `scripts/phase61_lean_compositions/pi_composition/Phase61PiComposition.lean` | 1,890 | `fc5d9d39191247474d23bde1d5fd1947b23eb8e8bee46ebcc802ec2b4b1ae686` | Exact match |
| `scripts/phase61_lean_compositions/log_composition/Phase61LogComposition.lean` | 43,610 | `e1a949cf1cd046099e45af4990f2808b2da46b1d38f8e71f67193fdd5f5ea177` | Exact match |

Visual inspection of all 11 rendered pages of [paper.pdf](../../papers/candidate-s-radix-discrepancy-gap-v1/paper.pdf) (612 × 792 pts US Letter) and text extraction via `pdftotext` (691 lines, 5,921 words, 33,537 bytes, 0 `??` unresolved-reference tokens) confirm clean typography, proper PDF metadata (`Title` with Unicode `π`, `Author: Christopher Anderson`), balanced margins, and intact tables and bibliography across all 30 cited entries.

---

## 2. Independent Mathematical Reconstruction (Theorems 1 & 2, §2, §3, §5 H1)

All proofs for Theorems 1 and 2, Corollaries 1 and 2, and the H1 scalar-estimate comparisons were reconstructed from scratch without copying the manuscript's derivations, checking every constant, quantifier, and boundary case.

### 2.1 Theorem 1 & Section 2: Shrinking-Arc Packing and Rational-Affine Clearing

Fix an integer $b \ge 2$ and $x \in \mathbb{R}$. Set $y_j = \{b^j x\} \in [0, 1)$ ($j \ge 0$), $z = (b - 1)x$, $\sigma = 1/(b + 1)$, and $\|w\| = \min_{m \in \mathbb{Z}} |w - m| = \min(\{w\}, 1 - \{w\}) \in [0, 1/2]$.

1. **Lag-1 identity and hit boundary:** Since $y_{j+1} - y_j = b^{j+1}x - b^j x - (\lfloor b^{j+1}x \rfloor - \lfloor b^j x \rfloor) \equiv b^j(b - 1)x = b^j z \pmod{\mathbb{Z}}$ and $(b-1)y_j \equiv b^j z \pmod{\mathbb{Z}}$, the circular displacement $\|y_{j+1} - y_j\|$ equals $\|b^j z\|$ for all $b \ge 2$ (including $b = 2$, where $b - 1 = 1$, and $b \ge 3$, where $b - 1 \ge 2$ is nontrivial) and all real $x$ (positive, negative, or zero).
2. **Quiet-interval recurrence (eq. (3)):** Suppose $\|b^j z\| < \sigma$ for all $j \in \{p, \dots, t\}$ ($0 \le p \le t$). Because $\sigma = 1/(b+1) \le 1/3 < 1/2$, each $b^j z$ has a unique nearest integer $m_j$ with signed error $e_j = b^j z - m_j$, $|e_j| < \sigma$. For every internal step $p \le j < t$,
   $$|m_{j+1} - b m_j| = |b e_j - e_{j+1}| \le b|e_j| + |e_{j+1}| < (b + 1)\sigma = 1.$$
   Integrality forces $m_{j+1} = b m_j$, so induction gives $m_t = b^{t-p} m_p$, and dividing $e_t = b^t z - b^{t-p} m_p$ by $b^t$ yields $|z - m_p / b^p| = b^{-t}|e_t| < \sigma b^{-t}$. Edge cases verified:
   - $b = 2$ ($\sigma = 1/3$, $(b+1)\sigma = 1$);
   - $p = 0$ (denominator $b^0 = 1$);
   - $t = p$ (vacuous induction, no internal edge);
   - $m_p \le 0$ or $\gcd(|m_p|, b^p) > 1$ (unreduced fractions allowed);
   - Sharpness of strict inequality at $\sigma$: at $z = \sigma$, $m_0 = 0, e_0 = +\sigma$ while $b z = 1 - \sigma$ gives $m_1 = 1 \ne b m_0$ and $e_1 = -\sigma$, confirming equality must count as a hit.
3. **Every-start waiting bound (eq. (4)):** Given fixed $\lambda > 1$ (in particular $\lambda = 1 + \varepsilon$), $c_0 > 0$, integer $p_0 \ge 0$ with $|z - M/b^p| \ge c_0 b^{-\lambda p}$ for all $p \ge p_0$ and $M \in \mathbb{Z}$, pick $H \in \mathbb{Z}_{\ge 0}$ with $\sigma b^{-H} \le c_0$. For any integer $p \ge p_0$, setting $T(p) = \lceil \lambda p \rceil + H \ge p$ forbids $[p, T(p)]$ from being quiet since $\sigma b^{-T(p)} \le c_0 b^{-\lambda p}$. Putting $C = \lceil \lambda p_0 \rceil + H + 1$:
   - for $p \ge p_0$: $t \le \lceil \lambda p \rceil + H < \lambda p + 1 + H \le \lambda p + C$ (holds even at $p_0 = 0$);
   - for $0 \le p < p_0$: the hit starting from $p_0$ satisfies $p < p_0 \le t \le \lceil \lambda p_0 \rceil + H < C \le \lambda p + C$.
   Every start $p \ge 0$ therefore has a hit $t \in [p, \lambda p + C]$. Verified.
4. **Circular-arc duality (eq. (5)):** For any half-open interval $[a, c)$ ($0 \le a < c \le 1$) and $N \ge 1$, its count $k$ over $0 \le n < N$ has signed excess $k/N - (c - a)$, while its complementary wrapping half-open arc $I(c, 1-(c-a)) = [0, a) \cup [c, 1)$ has signed excess $(N - k)/N - (1 - (c - a)) = -(k/N - (c - a))$ (including the degenerate case $a = 0, c = 1$ giving empty complement with excess $0$). Conversely, every wrapping half-open arc $I(\alpha, \ell)$ ($0 < \ell < 1, \alpha + \ell > 1$) is the complement of the non-wrapping half-open interval $[\alpha + \ell - 1, \alpha) \subseteq [0, 1)$, so its signed excess is bounded by $D_N(x; b)$. Hence
   $$D_N(x; b) = \sup_I \left(1 - \ell - \frac{M(I)}{N}\right) \iff N(1 - D_N(x; b)) = \inf_I \bigl(N\ell + M(I)\bigr),$$
   with $M(I) = \#\{0 \le j < N : y_j \notin I\}$. Verified.
5. **Short-arc exclusion and disjoint block packing (eq. (6)):** Fix $N \ge 2$, $K \ge 1$, $J \ge 1$, and any half-open circular arc $I = I(\alpha, \ell)$ ($0 \le \ell \le 1$):
   - If $\ell > L_K := \sigma b^{-(K+1)}$, then $N\ell + M(I) \ge N L_K$.
   - If no adjacent pair $(y_m, y_{m+1})$ ($0 \le m \le N-2$) lies in $I$, each of the $N - 1$ pairs contains an exterior index and each exterior index meets at most two pairs, forcing $M(I) \ge (N - 1)/2$.
   - If $y_m, y_{m+1} \in I$ and $\ell \le L_K$ (necessarily $\ell > 0$), any two points $u, v \in I$ have representatives $\{u - \alpha\}, \{v - \alpha\} \in [0, \ell)$, so $\|u - v\| < \ell$. Then for any $y_j \in I$,
     $$\|b^j z\| = \|(b-1)y_j\| = \|(b-1)y_m + (b-1)(y_j - y_m)\| \le \|y_{m+1} - y_m\| + (b-1)\|y_j - y_m\| < b\ell.$$
     For any hit $t \ge K - 1$ and $0 \le r < K$, $\sigma \le \|b^t z\| = \|b^r(b^{t-r}z)\| \le b^r \|b^{t-r}z\|$ gives $\|b^{t-r}z\| \ge \sigma b^{-r} \ge \sigma b^{-(K-1)} > \sigma b^{-K} = b L_K \ge b\ell$ (with a full factor $b \ge 2$ of slack even at $\ell = L_K$). Thus all $K$ indices $t - K + 1, \dots, t$ lie outside $I$.
   - Recursively selecting $t_0 = 0$ and $t_i \in [t_{i-1} + K, \lambda(t_{i-1} + K) + C]$ yields $t_i + B_K \le B_K \lambda^i$ where $B_K = (\lambda K + C)/(\lambda - 1) > 0$. If $B_K \lambda^J < N - 1$, then $t_J \le B_K(\lambda^J - 1) < N - 1$, so the $J$ predecessor blocks $P_i = \{t_i - K + 1, \dots, t_i\}$ ($1 \le i \le J$) satisfy $1 \le \min P_1$, $\max P_{i-1} = t_{i-1} < t_{i-1} + 1 \le \min P_i$, and $\max P_J = t_J \le N - 2 < N$, giving $KJ$ pairwise disjoint exterior indices and $N(1 - D_N(x; b)) \ge \min\{N L_K, (N-1)/2, KJ\}$. Verified.
6. **Choice of $K, J$ and double-log limit (eq. (7)):** With $X = \log N$ ($N \ge 2$),
   $$K = \lfloor \log_b(\sigma N / X^3) \rfloor - 1, \qquad J = \lceil \log_\lambda((N - 1)/B_K) \rceil - 1.$$
   Both are positive integers for all sufficiently large $N$. Because $K + 1 \le \log_b(\sigma N / X^3)$, $N L_K = N \sigma b^{-(K+1)} \ge X^3$. Because $\lceil u \rceil - 1 < u$ strictly for EVERY real $u$ (including $u \in \mathbb{Z}$), $B_K \lambda^J < N - 1$ holds unconditionally. Since $K/X \to 1/\log b$, $B_K = \Theta_{\lambda, b, C}(X)$, and $J/X \to 1/\log \lambda$, while $N L_K / X^2 \ge X \to \infty$ and $(N-1)/(2X^2) \to \infty$, we obtain $\liminf_{N \to \infty} R_N(x; b) \ge 1/(\log b \log \lambda)$. Under $\mathsf{A}_b((b-1)x)$, taking $\lambda = 1 + \varepsilon \downarrow 1$ drives $R_N(x; b) \to +\infty$. Verified.
7. **Signed rational-affine clearing (Theorem 1 & Theorem 2):** Given $\mathsf{S}(\xi)$, $x = u\xi + v$ ($u, v \in \mathbb{Q}, u \ne 0$), and $b \ge 2$, write $(b-1)u = A/d$ and $(b-1)v = B/d$ with $d \in \mathbb{Z}_{>0}$, $A \in \mathbb{Z} \setminus \{0\}$, $B \in \mathbb{Z}$. For any $M \in \mathbb{Z}, p \ge 0$, setting $Q = |A| b^p \ge 1$ and $P = \operatorname{sgn}(A)(dM - B b^p) \in \mathbb{Z}$ gives $A \cdot \operatorname{sgn}(A) = |A|$ regardless of the sign of $u$ (specifically verified for $u < 0 \iff A < 0$), hence
   $$\left|(b - 1)x - \frac{M}{b^p}\right| = \frac{|A|}{d}\left|\xi - \frac{P}{Q}\right| > \frac{|A|}{d} (|A| b^p)^{-1-\varepsilon} = \frac{|A|^{-\varepsilon}}{d} b^{-(1+\varepsilon)p}$$
   for all sufficiently large $p$, using prime support $S = \{\text{primes dividing } b|A|\}$ and $Q = |A| b^p \to \infty$. Setting $u = 1, v = 0$ gives the base case $\mathsf{S}(x) \implies \mathsf{A}_b((b-1)x)$; combining with Yu's $\mathsf{S}(\pi)$ and Krisman's $\mathsf{S}(u\log s + v)$ proves Theorem 2 (including the remark that any nonzero $\mathbb{Q}$-linear combination $\sum c_i \log r_i$ reduces to $u \log s$ with $u \in \mathbb{Q} \setminus \{0\}, s \in \mathbb{Q}_{>0} \setminus \{1\}$ by clearing denominators of $c_i$). Verified.

### 2.2 Section 3: Classical Published-Input Corollaries

1. **Corollary 1 (Finite ordinary exponent $\mu(x)$):** For irrational $x$ with $\mu(x) < \infty$ (note $\mu(x) \ge 2$ by Dirichlet) and any $\lambda > \mu(x)$, evaluating the eventual lower bound $|x - M/q| \ge q^{-\lambda}$ at the displayed denominator $q = (b - 1)b^p$ yields $|(b-1)x - M/b^p| \ge (b-1)^{1-\lambda} b^{-\lambda p}$ for all large $p$ and all $M \in \mathbb{Z}$. Equations (4) and (7) apply at fixed slope $\lambda$, and letting $\lambda \downarrow \mu(x)$ gives $\liminf_{N \to \infty} R_N(x; b) \ge 1/(\log b \log \mu(x))$. Published inputs verified:
   - $\mu(e) = 2$ (Euler 1744 E71, Cohn 2006, Bugeaud 2012);
   - $\mu(\log 2) < 3.57455391$ (Marcovecchio 2009 *Acta Arith.* **139**(2), Thm 1.1);
   - $\mu(\pi) < 7.103205334138$ (Zeilberger–Zudilin 2020 *Moscow J. Combin. Number Theory* **9**(4), rounding $7.103205334137\ldots$ upward).
   Monotonicity of $1/(\log b \log \mu)$ validates substituting these upper bounds. Verified.
2. **Corollary 2 (Algebraic irrationals — Ridout 1957 & Bugeaud–Evertse 2008):**
   - *Ridout $\implies \mathsf{S}(\alpha)$:* Applying Ridout (1957) at exponent $1 + \varepsilon/2$ yields finitely many reduced $S$-smooth exceptions; irrationality gives a strictly positive minimum scaled error $c > 0$ over exceptions; reduction $P/q = p'/q'$ preserves $S$-smoothness and satisfies $q' \le q$, giving $|\alpha - P/q| \ge c q^{-1-\varepsilon/2} > q^{-1-\varepsilon}$ for all $q > c^{-2/\varepsilon}$. Verified.
   - *Quantitative Bugeaud–Evertse deduction:* Checked directly against the primary TeX source of Bugeaud–Evertse (`arXiv:0709.1560v1`, published in *Acta Arith.* **133** (2008), no. 3, 221–250, Theorem 3.1 and Corollary 5.2, eqs. (5.10)–(5.13)):
     - The bibliographic citation (`Acta Arithmetica`, **133**(3):221–250, 2008) is accurate (correcting the older `GF-501` erratum).
     - Setting $S_1 = \varnothing$, $S_2 = \{\ell \text{ prime} : \ell \mid b\}$, $f_\infty = 1 + u$, $f_\ell = -\log|b|_\ell/\log b$ satisfies $\sum_{\ell \mid b} f_\ell = 1$, $\sum_{p \in S} f_p = 2 + u$, and $|q|_\ell = q^{-f_\ell}$ with equality for $q = b^p$. Corollary 5.2 works directly on $(m, q) \in \mathbb{Z}^2$ ($q > 0$, unreduced permitted) with height cutoff $q > \max(2H(z), 2^{4/u})$ and line bound $2^{32}(1 + u^{-1})^3 \log(6d) \log((1 + u^{-1})\log(6d)) = O_d(u^{-3}\log(2/u))$ for $0 < u \le 1$, **independent of $|S|$**.
     - For the greedy restart sequence $p_0 = \lceil \sqrt{N} \rceil$, $t_i =$ first hit $\ge p_i$, $p_{i+1} = t_i + K$, stopping at the first $p_J \ge N - 1$: whenever $\rho_i = (t_i - p_i)/p_i > 0$, eq. (3) on $[p_i, t_i - 1]$ gives $r_i = m_{p_i}/b^{p_i}$ with $|z - r_i| < \sigma b^{-(t_i - 1)} = \frac{b}{b+1} b^{-t_i} < b^{-t_i} = q_i^{-1-\rho_i}$. Because $t_i$ is a hit and $b^{t_i} r_i \in \mathbb{Z}$, $|b^{t_i}(z - r_i)| \ge \sigma$. For any later positive gap $p_j \ge t_i + K$, $|b^{p_j}(z - r_i)| \ge \sigma b^{p_j - t_i} > \sigma > |b^{p_j}(z - r_j)|$, proving $r_j \ne r_i$ and distinct rational lines in $\mathbb{Q}^2$.
     - Eq. (4) for any fixed slope plus minimality of $t_i$ gives a uniform upper bound $\rho_i = O_{\alpha, b}(1)$.
     - With $v = A\sqrt{\log X / X}$ ($A = A(d)$ large), for large $N$ we have $b^{p_0} > \max(2H(z), 2^{4/v})$, $K/p_0 \le v < 1$ (which also ensures $t_0 \ge p_0 \ge K$, keeping the first predecessor block inside $\{0, \dots, N-1\}$), and
       $$\sum_{i < J} \rho_i \le Jv + \int_v^1 O_d(u^{-3}\log(2/u))\,du + O_{\alpha, b}(1) \le Jv + O_d(v^{-2}\log(2/v)) + O_{\alpha, b}(1) \le Jv + X/8.$$
     - Telescoping gives $X/2 - o(1) \le \log(p_J/p_0) = \sum_{i < J} \log(1 + \rho_i + K/p_i) \le 2Jv + X/8$, forcing $J \gg_{\alpha, b} X^{3/2}/\sqrt{\log X}$.
     - Because $p_{J-1} < N - 1$, the first $J - 1$ hits $t_0, \dots, t_{J-2}$ satisfy $t_{J-2} = p_{J-1} - K < N - 1$, yielding $J - 1$ disjoint length-$K$ predecessor blocks inside $\{0, \dots, N-1\}$. Combining with $N L_K \ge X^3$ and $(N-1)/2$ yields $N(1 - D_N(\alpha; b)) \gg_{\alpha, b} (\log N)^{5/2}/\sqrt{\log\log N}$. Completely rigorous.

### 2.3 Section 5: H1 Scalar-Estimate Comparisons and Base-3 Counterexample

1. **Lag-1 displacement sum:** $\sum_{r=0}^{K-1} b^{-r} = (1 - b^{-K})/(1 - b^{-1}) < b/(b-1) = O(1)$, confirming that a geometric predecessor tail contributes only $O(1)$ per hit to $\sum_{j=0}^{N-2} \|y_{j+1} - y_j\|$. Verified.
2. **LeVeque / Kuipers–Niederreiter Theorem 2.4 exact Bernoulli identity:** Re-derived independently from $B_2(\{t\}) = \{t\}^2 - \{t\} + \frac{1}{6} = \frac{1}{\pi^2}\sum_{m \ge 1} \frac{\cos(2\pi m t)}{m^2}$ (verified by double integration by parts) and $\{t\}(1-\{t\}) = \|t\|(1-\|t\|)$:
   $$\frac{6}{\pi^2}\sum_{m \ge 1}\frac{|A_N(m)|^2}{m^2} = 1 - \frac{6}{N^2}\sum_{r,s < N}\|y_r - y_s\|\bigl(1 - \|y_r - y_s\|\bigr) = 1 - \Delta_N.$$
   If $\sum_{n < N} \|y_n - \alpha\| = O(J)$ with $J = o(N)$, then $\Delta_N \le \frac{12}{N}\sum_{n < N}\|y_n - \alpha\| = O(J/N)$, so $1 - (1 - \Delta_N)^{1/3} = O(J/N)$. The manuscript's caveat that the waiting estimate alone does not force this clustering profile is accurate and appropriately conservative. Verified.
3. **Erdős–Turán vacuity near $D_N = 1$:** Using Rivat–Tenenbaum's necessary constants $c_1 \ge 1, c_2 \ge 2/\pi$ and $|A_N(m)| \to 1$ for fixed $m$ (which follows from $D_N \to 1$ and eq. (5)):
   - $M = 1$: $\frac{1}{2} + \frac{2}{\pi} \approx 1.1366 > 1$;
   - $M = 2$: $\frac{1}{3} + \frac{2}{\pi}(1 + \frac{1}{2}) \approx 1.2883 > 1$;
   - $M \ge 3$: the first three harmonics alone give $\frac{2}{\pi}(1 + \frac{1}{2} + \frac{1}{3}) = \frac{11}{3\pi} \approx 1.1671 > 1$.
   Because only $|A_N(1)|, |A_N(2)|, |A_N(3)|$ are needed, the bound exceeds $1$ eventually uniformly over all $M \ge 1$. Verified.
4. **Base-3 single-base $\mu_3 = 1$ counterexample:** Take $x = \frac{1}{2} + \sum_{i \ge 1} 3^{-n_i}$ ($n_1 \ge 4$, $n_{i+1} = 2^{n_i}$), i.e. ternary digit $1$ everywhere except digit $2$ at $n_i$. Since $n_{i+1} - n_i \ge 12$, no two digits $2$ are adjacent, so every tail $y_n = \{3^n x\}$ lies in $[1/2, 8/9) \subset [1/3, 8/9]$. Hence $\|3^p x\| \ge \min(1/2, 1/9) = 1/9$ for all $p \ge 0$, giving $|x - M/3^p| \ge 3^{-p}/9$ and $\mu_3(x) = 1$ (while $(3-1)x = 2x$ has $\mu_3(2x) = \infty$). At $N = \lfloor n_{i+1}/2 \rfloor = 2^{n_i - 1}$, every tail $n_i \le n < N$ has next digit $2$ at offset $n_{i+1} - n \ge N + 1$, so it agrees with $0.\overline{1} = 1/2$ for at least $N$ digits and lies in $[1/2, 1/2 + 3^{-N})$. Thus $N(1 - D_N(x; 3)) \le n_i + N 3^{-N}$ and $R_N(x; 3) = O(1/n_i) \to 0$ along these prefixes. Verified.

---

## 3. Line-by-Line Lean-to-LaTeX Fidelity Check (Theorems 1 & 2)

Every printed predicate, quantifier, base restriction, and verification-table entry for Theorems 1 and 2 in [paper.tex](../../papers/candidate-s-radix-discrepancy-gap-v1/paper.tex) was compared directly against the actual Lean declarations in:
- [NormalityChecker/Phase60AllRadixDiscrepancy.lean](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean) (plus [Basic.lean](../../NormalityChecker/Basic.lean), [BinaryDiscrepancy.lean](../../NormalityChecker/BinaryDiscrepancy.lean), [SimpleNormalityKernel.lean](../../NormalityChecker/SimpleNormalityKernel.lean), [Phase56ClassicalRecurrence.lean](../../NormalityChecker/Phase56ClassicalRecurrence.lean)),
- [scripts/phase61_lean_compositions/pi_composition/Phase61PiComposition.lean](../../scripts/phase61_lean_compositions/pi_composition/Phase61PiComposition.lean),
- [scripts/phase61_lean_compositions/log_composition/Phase61LogComposition.lean](../../scripts/phase61_lean_compositions/log_composition/Phase61LogComposition.lean),
- Pinned upstream leaves inspected directly on Hail: `~/p60-ext-replay/yu/lean/Main.lean` (`96ae451c6e9d88c68289832334c981ebd6b1bf74`) and `~/p60-ext-replay/krisman/MuBLog/{Final,Statements}.lean` (`7c531763a45e8d40ad13b902afd3579614e035c6`).

| Manuscript Item (`paper.tex`) | Lean Declaration & Location | Exact Quantifier / Type Parity |
| :--- | :--- | :--- |
| $D_N(x; b)$ on $[a, c)$, $0 \le n < N$ (lines 53–57) | `shift`, `frequency`, `radixDiscrepancy` (`Basic.lean:15-19`, `BinaryDiscrepancy.lean:11-13`, identically ported in `Phase61LogComposition.lean:23-32`) | **Exact match.** Half-open `[a, c)`, `range N` ($0 \le n < N$), `Int.fract ((b : ℝ) ^ n * x)`. |
| $\mathsf{A}_b(z)$ (lines 59–64, eq. (1)) | `RadixApprox (b : ℕ) (z : ℝ)` (`Phase60AllRadixDiscrepancy.lean:17-21`) | **Exact match.** `∀ ε > 0, ∃ c > 0, ∀ᶠ p : ℕ in atTop, ∀ M : ℤ, c * b^(-(1+ε)*p) ≤ |z - M/b^p|` (unreduced allowed). |
| $\mathsf{S}(x)$ (lines 65–69) | `SmoothBound (x : ℝ)` (`Phase60AllRadixDiscrepancy.lean:24-27`) | **Exact match.** Finite prime set `S`, `∀ ε > 0`, `∀ᶠ q : ℕ in atTop`, `q.primeFactors ⊆ S → ∀ M : ℤ, q^(-(1+ε)) < |x - M/q|`. |
| Theorem 1, part 1: $\mathsf{A}_b((b-1)x) \implies R_N(x;b)\to+\infty$ (lines 78–80) | `tendsto_radix_gap_of_radixApprox` (`Phase60AllRadixDiscrepancy.lean:167-171`) | **Exact match.** `(hb : 2 ≤ b)`, `(ha : RadixApprox b ((b - 1) * x))`, `Tendsto ... atTop atTop`. |
| Theorem 1, part 2: $\mathsf{S}(x) \implies R_N(x;b)\to+\infty$ (lines 80–81) | `tendsto_radix_gap_of_smoothBound` (`Phase60AllRadixDiscrepancy.lean:284-288`) | **Exact match.** `(hb : 2 ≤ b)`, `(hx : SmoothBound x)`. |
| Theorem 1, part 3: $\mathsf{S}(x) \implies R_N(ux+v;b)\to+\infty$ (lines 81–82) | `tendsto_radix_gap_affine_of_smoothBound` (`Phase60AllRadixDiscrepancy.lean:291-296`) | **Exact match.** `(hb : 2 ≤ b) (u v : ℚ) (hu : u ≠ 0) (hx : SmoothBound x)`. |
| Theorem 2, $\pi$ and $u\pi+v$ (lines 87–91) | `Phase61.PiComposition.pi_all_radix_discrepancy_gap` & `pi_affine_all_radix_discrepancy_gap` (`Phase61PiComposition.lean:13-23`) | **Exact match.** `(b : ℕ) (hb : 2 ≤ b) (u v : ℚ) (hu : u ≠ 0)`, zero remaining approximation hypotheses. |
| Yu leaf for Theorem 2 (lines 92–97, 669–673) | `PiPower.prime_support_bound` in `yu/lean/Main.lean:30-33` at `96ae451c` | **Exact match.** Definitionally equal to `SmoothBound Real.pi` (`yu_piSmoothBound`). Framed as unrefereed AI-assisted preprint (`External input`, Hexagon `2612.00356v3` / arXiv `2612.06532v1`). |
| Theorem 2, $\log 2$ and $u\log s + v$ (lines 87–91) | `Phase61.LogComposition.log2_all_radix_discrepancy_gap` & `log_affine_all_radix_discrepancy_gap` (`Phase61LogComposition.lean:843-855`) | **Exact match.** `(b : ℕ) (hb : 2 ≤ b) (s : ℚ) (hs : 0 < s) (hs1 : s ≠ 1) (u : ℚ) (hu : u ≠ 0) (v : ℚ)`, zero remaining approximation hypotheses; Lean 4.34.1 port preserves all 7 core definitions identically. |
| Krisman leaf for Theorem 2 (lines 93–97, 681–685) | `MuBLog.theoremB : MuBLog.StatementB` in `krisman/MuBLog/Final.lean:160` & `Statements.lean:248-252` at `7c531763` | **Exact match.** Definitionally equal to `LogSmoothBound` (`krisman_logSmoothBound`). Framed as unrefereed AI-assisted preprint (`External input`, Hexagon `2612.00426v1`). |
| December 5–7 follow-ups (lines 622–630) | Literature references `[29]` (`yu-ridout`) and `[16]` (`krisman-ridout`) | **Accurate.** Correctly cites Yu `arXiv:2612.11441v1` Thm 1.1 (full product bound for $\pi$) and Krisman `Hexagon 2612.00577v1` Thm 1.1 (denominator factor for $u\log s+v$) & §6 full-row-rank obstruction at zero ruling out Yu-type numerator row decomposition while leaving the numerator bound for $\log r$ open, and states explicitly that the closed Lean compositions use the earlier pinned inputs. |

---

## 4. Independent Clean Rebuild & Lean Composition Replay on Hail

Both independent checks were executed in fresh temporary directories on `hail` and cleaned up immediately afterward.

### 4.1 Clean Deterministic PDF Rebuild (`~/p61-r3-pos-pdf/`)
- Copied `paper.tex`, `byline.tex`, and `references.bib` to a fresh directory `~/p61-r3-pos-pdf/` on Hail.
- Built with TeX Live 2026 (`pdfTeX 3.141592653-2.6-1.40.29`, `BibTeX 0.99e`, `/home/eldernos/.TinyTeX/bin/x86_64-linux`) using the exact `VERIFICATION.md` recipe (`TZ=UTC LC_ALL=C SOURCE_DATE_EPOCH=1700000000 FORCE_SOURCE_DATE=1`, `pdflatex` $\to$ `bibtex` $\to$ `pdflatex` $\to$ `pdflatex`).
- **Results:**
  - Exit status: `0` on all four passes.
  - Final `paper.log`: **0 warnings**, **0 overfull/underfull boxes**, **0 undefined references or citations**, **0 missing characters**.
  - `paper.blg`: **0 warnings**, **0 errors**, 30 cited entries resolved.
  - Rebuilt `paper.pdf`: **11 pages** (612 × 792 pts US Letter), **418,392 bytes**, SHA-256 `ca23783944205de63fd1e5f56cf779a3459499bbd70e693c093a5bde22abe2eb` — **byte-identical** to `papers/candidate-s-radix-discrepancy-gap-v1/paper.pdf`.

### 4.2 Independent Lean Composition Replay (`~/p61-r3-pos-comp/`)
- Copied `scripts/phase61_lean_compositions/` into `~/p61-r3-pos-comp/driver/` and ran:
  ```sh
  bash ~/p61-r3-pos-comp/driver/run_compositions.sh ~/p61-r3-pos-comp/work ~/p60-ext-replay/yu ~/p60-ext-replay/krisman ~/phase38-full-gate
  ```
- **Results (total duration 1m10s, exit code `0`):**
  - Pin verification passed: Yu `96ae451c6e9d88c68289832334c981ebd6b1bf74`, Krisman `7c531763a45e8d40ad13b902afd3579614e035c6`, NormalityChecker `dc66de084ebdd7c1cdebc60345387cb59e72e637`, Mathlib ($\pi$) `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, Mathlib ($\log$) `d13f23b723b8a846827a245b89c10fc7d3f11612`.
  - Definition-identity audit (`check_replay.py definitions`) passed on all 7 definitions: `shift`, `frequency`, `radixDiscrepancy`, `distInt`, `RadixHitWait`, `LogSmoothBound`, `Base4LagHits`.
  - **$\pi$ composition (Lean `4.36.0`, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`):**
    - `lean -DwarningAsError=true` exited `0` (12.20s).
    - All 6 `#print axioms` declarations (`PiPower.prime_support_bound`, `yu_piSmoothBound`, `pi_all_radix_discrepancy_gap`, `pi_affine_all_radix_discrepancy_gap`, `pi_base4_proportional_window_hits`, `pi_base4_folded_proportional_window_hits`) depend ONLY on `[propext, Classical.choice, Quot.sound]`.
    - `leanchecker -v` exited `0` on `Main` (5.43s), `NormalityChecker.Phase60AllRadixDiscrepancy` (4.27s), and `Phase61PiComposition` (5.31s).
  - **Logarithm composition (Lean `4.34.1`, commit `5045d0056413266e57c625dcd7c365b10e377c52`):**
    - `lean -DwarningAsError=true` exited `0` (18.72s).
    - All 6 `#print axioms` declarations (`MuBLog.theoremB`, `krisman_logSmoothBound`, `log_affine_all_radix_discrepancy_gap`, `log2_all_radix_discrepancy_gap`, `log2_base4_proportional_window_hits`, `log2_base4_Wq_hits`) depend ONLY on `[propext, Classical.choice, Quot.sound]`.
    - `leanchecker -v` exited `0` on `MuBLog.Statements` (5.98s), `MuBLog.Final` (5.54s), and `Phase61LogComposition` (6.04s).

### 4.3 Cleanup Verification
Both `~/p61-r3-pos-pdf` and `~/p61-r3-pos-comp` were removed from Hail via `rm -rf` and confirmed absent (`No such file or directory`).

---

## 5. Severity-Classified Findings

- **Critical:** None.
- **Major:** None.
- **Minor (non-blocking):**
  1. **Inline external-input echo in Section 6 Verification Table (`paper.tex:664-679`, `VERIFICATION.md:14,16`):** While Theorem 2 (`paper.tex:92`), the Abstract (`paper.tex:39-42`), `README.md:11`, and `metadata.toml:25-26` explicitly label the composed applications **`Kernel-verified with External input`**, the two composition rows in Section 6's table (`Theorem 2, \pi` and `Theorem 2, logarithms`) begin with `Kernel-verified` and place the **`External input`** label on the immediately following leaf rows (`Yu leaf for Theorem 2`, `Krisman leaf for Theorem 2`). The pairing is already clear when reading the table, but adding `(with External input from the leaf below)` inline on those two rows in any future revision would keep each row self-contained if excerpted in isolation.
- **Nit (optional editorial polish):**
  1. **Corollary 2 lower-endpoint remark (`paper.tex:314`):** Writing *"The first $J - 1$ hits give disjoint predecessor blocks in the prefix"* implicitly uses $t_0 \ge p_0 \ge K - 1$ so the initial block stays $\ge 0$. This holds eventually and is already covered by $K/p_0 \le v < 1$ on line 341; inserting *"for large $N$"* on line 314 would make it explicit at first mention.
  2. **Base-3 counterexample tail range (`paper.tex:542`):** The prose states *"All tails lie in $[1/3, 8/9]$"*; since every ternary digit is $1$ or $2$, all tails in fact lie in $[1/2, 8/9) \subset [1/3, 8/9]$. The stated interval is strictly valid and suffices for $\|3^p x\| \ge 1/9$.
  3. **Bibliography micro-formatting (`references.bib:73,80,170-175`):** Entry `[3]` (`phase56`) renders `7 December, 2026.` with a comma before the year via `plain.bst`; entry `[4]` (`phase60`) repeats `"Discrepancy transfer and sparse construction"` across title and `howpublished`; entry `[14]` (`klw`) omits a DOI/journal link note present on most other journal entries.

---

## 6. Final Verdict & Release Recommendation

- **Verdict:** **`Accept`**
- **Release Recommendation:** **`recommend release`**
- **Summary Basis:** Theorems 1 and 2, Corollaries 1 and 2, and all H1 scalar-estimate comparisons and counterexamples are mathematically complete and verified without gaps; Lean-to-LaTeX fidelity is exact across every quantifier, constant, definition, and upstream commit pin; unrefereed AI-assisted external inputs and December 5–7 follow-ups are framed accurately; and both the deterministic PDF build (byte-identical SHA-256, 0 warnings/bad boxes) and full Lean composition + `leanchecker` replays succeeded cleanly on Hail. Again, **cross-provider AI review is not independent human peer review.**
