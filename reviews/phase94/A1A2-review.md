# Independent Adversarial Mathematical and Code Review: Phase 94 Packages A1 and A2

- **Audited base commit:** `c1fc750b5fb8b9c236bb0a174f0564afb49bd9d8` (branch `research/phase-94-fourier-and-structure`; package commits: A1 `b9366ba0`, A2 `54718020`, Wave 0 base `954b0438`)
- **Audited packages:**
  - **A1:** `notes/phase94/Fourier/Lower/README.md`, `verify.py`, `expected.txt`, `.gitattributes`
  - **A2:** `notes/phase94/Fourier/Upper/README.md`, `verify.py`, `expected.txt`, `.gitattributes`
- **Cross-checked references:** `AGENTS.md`, `docs/phase94-dispatch.md` (§A, §A1, §A2), `reviews/phase94/A0-lower-blind.md`, `reviews/phase94/A0-boundary-blind.md`, `notes/phase93/Resonance/README.md` (Theorem 5.3, Proposition 5.4)
- **Reviewer scope & model:** Cross-family adversarial mathematical and code review (Gemini 4 Neon, independent of the A1/A2 builders).

> **Standing disclaimers:** Cross-model review is **not** independent human peer review. The finite certificates in `verify.py` and the independent scratch checks reported below certify **only** the finite inputs actually evaluated; they do not establish any asymptotic theorem, measure-theoretic limit, or claim about any individual unmodified classical constant. Evidence level for both packages remains `Paper proof` with `Finite certificate` controls.

---

## 1. Executive Verdicts and Finding Counts

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **A1-poly** | `Lower/README.md` §§1–5 (Theorem 1), `Lower/verify.py` | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 (M1, shared verifier) |
| **A1-subexp** | `Lower/README.md` §6 (Theorem 2, Corollary 2.1), `Lower/verify.py` | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 (M1, shared verifier) |
| **A2** | `Upper/README.md` §§1–8 (Theorems 1–2), `Upper/verify.py` | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 (M2) |
| **Unique total** | **A1 + A2 combined** | **0 Blocker / 0 Major / 2 Minor** | **0** | **0** | **2** |

- **Mathematical soundness:** Every theorem, lemma, quantifier order, edge case, and constant in **A1-poly** (Theorem 1), **A1-subexp** (Theorem 2 and Corollary 2.1), and **A2** (Theorems 1 and 2, plus §6 negative witnesses) survived adversarial reconstruction from definitions with **zero Blocker and zero Major findings**.
- **Downstream citability:** **A1-poly** (`notes/phase94/Fourier/Lower/README.md` §5, Theorem 1) is mathematically bulletproof, self-contained, and ready to be cited independently by Package B, BaseRange, and Package H (Lean 4 formalization) without revision. **A1-subexp** and **A2** are likewise ready to be integrated as-is.

---

## 2. Findings Ledger (with File:Line Locators and Resolution Tests)

### Blocker Findings (0)
None.

### Major Findings (0)
None.

### Minor Findings (2)

1. **[M1 · Minor · Defensive code hardening] `notes/phase94/Fourier/Lower/verify.py:67,73,88,132,134,135,163,166,180`**
   - **Observation:** Unlike `Upper/verify.py:25-32` (which performs an AST self-scan banning `ast.Assert`, `ast.Div`, and `float`/`complex` literals/names), `Lower/verify.py` has no internal AST guard and uses 9 `/` (`ast.BinOp` with `ast.Div`) expressions. Manual inspection confirms that every one of those 9 divisions has at least one `Fraction` operand (lines 67, 73, 88, 132, 134, 135, 163, 166, 180), so **zero** `float` or `complex` objects are ever created at runtime, and AST inspection confirms zero `ast.Assert` nodes and zero `float`/`complex` literals or names. Thus there is no correctness defect.
   - **Non-blocking note on `Lower/README.md:211`:** Theorem 1 assumes $|\widehat{\mu}(h)| \le L_\mu |h|^{-\sigma}$ for *every* nonzero integer $h$ (allowing the clean global constant $V \le 1 + 2L_\mu/(1-2^{-\sigma})^2$ in the proof). Downstream callers with *eventual* polynomial decay ($|h| \ge H_0$) immediately satisfy Theorem 1 by enlarging $L_\mu$ to $\max(L_\mu, H_0^\sigma)$ since $|\widehat{\mu}(h)| \le 1$.
   - **Optional resolution test:** If desired during editorial integration, add a lightweight `check_source` AST check banning `ast.Assert` and `float`/`complex` literals/names (matching `Upper/verify.py`) and verify `python -I -B verify.py --check expected.txt` and `python -I -B -O verify.py --check expected.txt` exit 0 with identical transcript.

2. **[M2 · Minor · Expositional onset consolidation] `notes/phase94/Fourier/Upper/README.md:187-232`**
   - **Observation:** Section 5 invokes §3 ($0 < k < m$, $a \ge e^{-\lambda' N}$) and §4 ($H \ge 4K+2$, $1 \le s < N$) under "eventually" / "for all sufficiently large $N$" without collecting all onset inequalities ($H \ge 4K+2$, $s \ge 1$, $0 < k < m$, $a \ge e^{-\lambda' N}$, $L \ge L_A$, $E_N \le a/4$, $e^{-2\lambda N} < a/2$) into a single displayed $N \ge N_0$ condition. Every one of these holds automatically for large $N$ because $H = \lceil e^{\lambda N} \rceil \to \infty$, $s = \lfloor \delta N \rfloor \to \infty$, $m = N - s \ge (1-\delta)N \to \infty$, and $\lambda' < \lambda$, so there is zero mathematical gap. (Separately, on a corrupted CLI transcript `Upper/verify.py:280` exits 1 via uncaught `ValueError: transcript mismatch` traceback, matching `Upper/README.md:302-304`, whereas `Lower/verify.py:248-249` catches `ValueError` for a one-line stderr error.)
   - **Optional resolution test:** If edited for publication (e.g., BaseRange), list the combined $N_0$ onset explicitly at the start of §5's *Moments* paragraph so a referee or formalizer can verify each inequality's applicability at a glance.

---

## 3. Adversarial Mathematical Audit of A1 (`notes/phase94/Fourier/Lower/`)

### 3.1 Definitions, Borelicity, and Rate Function (§1, lines 10–57)
- **Borelicity (`README.md:27`):** Approximating endpoints of $[u, v)$ from below by rationals $u_n \uparrow u$ ($u_n < u$) and $v_n \uparrow v$ ($v_n < v$), keeping $u = 0$ fixed for $D_N^\star$ and noting $[u, u) = \emptyset$ has $E_N = 0$, preserves membership of every $y \in [0, 1)$ in the limit even when $y = u$ or $y = v$. Verified across all five position cases ($y < u$, $y = u$, $u < y < v$, $y = v$, $y > v$).
- **Rate function $I(r)$ (`README.md:45-57`):**
  - Second derivative $\partial_q^2 D_{\mathrm{KL}}(q \| p) = \frac{1}{q(1-q)} \ge 4$ with vanishing value and slope at $q = p$ yields $I(r) \ge 2r^2$.
  - Joint convexity of $v \log(v/w)$ on $(0, \infty)^2$: Hessian quadratic form is $\frac{1}{v}(dv - \frac{v}{w}dw)^2 \ge 0$, exact. Summing with the $(1-q, 1-p)$ term gives joint convexity of $D_{\mathrm{KL}}$ on $(0,1)^2$, hence convexity and continuity of $I$ on $(0,1)$ via feasible-pair interpolation. Completely rigorous and self-contained.

### 3.2 Fixed Bases, Second Moment, Weyl Criterion, and Proposition 5.4(2) (§2, lines 59–123)
- **Lemma 1 (`README.md:61-91`):**
  - For $0 \le i < j < N$ and $h \ne 0$, $b \ge 2$: $|h|(b^j - b^i) \ge b^{j-1}(b-1) \ge 2^{j-1}$. There are $j$ choices of $i < j$ and 2 orientations, so the total off-diagonal contribution is $\le 2\sum_{j=1}^{N-1} j T(2^{j-1}) \le 2\sum_{j \ge 1} j T(2^{j-1})$, bounded independently of $N, b, h$! Since $N \ge 1$, $\int |S_N(b, h)|^2 d\mu \le N + (V-1) \le V N$.
  - Under $T(H) \le e^{-c\sqrt{\log H}}$ eventually: for $j \ge 2$, $(j-1)\log 2 \ge (j/2)\log 2$, so $T(2^{j-1}) = O(e^{-c'\sqrt{j}})$ with $c' = c\sqrt{(\log 2)/2}$; grouping $k^2 \le j < (k+1)^2$ yields convergence of $V < \infty$.
  - Square-length Chebyshev + Borel–Cantelli ($\sum V/(\eta^2 k^2) < \infty$) over countable $(\eta = 1/l, b \ge 2, h \ne 0)$ has no hidden $(b, h)$-dependent threshold order.
  - Interpolation $k^2 \le N < (k+1)^2$: $N - k^2 \le 2k < 2k+1$, so $|S_N|/N \le |S_{k^2}|/k^2 + (2k+1)/k^2 \to 0$.
  - Weyl criterion via Fejér kernel $F_k(z) \le \frac{1}{4(k+1)z^2}$ on $0 < |z| \le 1/2$ (integral over $w \le |z| \le 1/2$ is $\frac{1}{2(k+1)}(w^{-1}-2) < \frac{1}{2(k+1)w}$), continuous ramps, and $1/g$-grid rounding yields $D_N(x; b) \to 0$ for all $b \ge 2$ on one full-$\mu$-measure Borel set.
- **Proposition 5.4(2) reproduction (`README.md:93-123`):**
  - $\mu_\gamma = (1-r)\sum_{m \ge 1} r^{m-1} U_m$ ($r = 2^{-\gamma} \in (1/2, 1)$ for $0 < \gamma < 1$). Direct bound $|\widehat{U}_m(h)| \le \min(1, 2^m/(\pi|h|))$; for $2^j \le |h| < 2^{j+1}$ ($j \ge 0$), tail $m > j$ is $r^j$ and initial sum $m \le j$ is $\le \frac{2(1-r)}{|h|}\frac{(2r)^j - 1}{2r - 1} \le \frac{2(1-r)}{2r-1} r^j$ (including $j = 0$, empty sum), with $r^j < 2^\gamma |h|^{-\gamma}$.
  - Shift-sensitive lower tail $\mu_\gamma\{D_N^\star(x; 2) > \epsilon\} \ge r^{N+k-1}$ for $2^{-k} < 1-\epsilon$, exceeding $e^{-\lambda N}$ for $\lambda > \gamma\log 2$. Concrete contrast $D_{10}^\star(\frac{99}{100}2^{-10}; 2) = 541/800 < 4/5 < 1501/1600 = D_{10}^\star(\frac{99}{100}2^{-13}; 2)$ independently confirmed.

### 3.3 Outward Grid and Pointwise Positive Majorants (§3, lines 125–170)
- **Parameter order (`README.md:127-134`):** Fix $0 < \epsilon < 1$, $0 < \lambda < I(\epsilon) \to$ choose $0 < d < \epsilon$ and $\lambda < \rho < I(d)$ (by continuity of $I$) $\to$ choose $0 < \delta < \epsilon - d$ with $(1-\delta)\rho > \lambda \to$ choose integer $g$ with $2/g < \epsilon - \delta - d$. All precede $N, b$; $M = N - \lfloor \delta N \rfloor \ge 1$ for every $N \ge 1$.
- **Lemma 2 (`README.md:136-151`):** Circular complementation equates $D_N$ to the supremum of positive excess over circular arcs. Strict failure $D_N > \epsilon$ yields an arc $[a, a+\ell) \pmod 1$ with $0 < \ell < 1-\epsilon$ and count $> N(\ell+\epsilon)$. Outward rounding $[\lfloor ga \rfloor/g, \lceil g(a+\ell) \rceil/g)$ keeps endpoints already on the grid fixed, handles wrap-around seamlessly on $\mathbb{R}$ before projection, preserves containment at every cut point, and gives $p - \ell \in [0, 2/g)$ strictly, so $0 < p < 1 - \epsilon + 2/g < 1 - \delta - d < 1 - d < 1$ (injective projection, $\le g(g-1) < g^2$ arcs). Deleting $s \le \delta N$ hits leaves count $> N(p + d + \delta) - \delta N = N(p+d) \ge M(p+d)$. Exclusions $p = 0$ and $p + d \ge 1$ (including equality) are exact.
- **Lemma 3 (`README.md:153-170`):** For $q = p+d \in (p, 1)$, $t = \log\frac{q(1-p)}{p(1-q)} > 0$, $a = e^{-tq}$, $w = a(e^t - 1) > 0$, we have $\exp(t(\mathbf{1}_J - q)) = a + w\mathbf{1}_J$ and $a + wp = \exp(-D_{\mathrm{KL}}(q \| p)) \le e^{-I(d)} < e^{-\rho}$. With $\Delta = e^{-\rho} - a - wp > 0$, $0 < v < \min((1-p)/2, \Delta/(4w))$, $\eta = \frac{1}{2(k+1)v} < \frac{\Delta}{2w}$, the extended arc $J^+$ has length $p + 2v < 1$ (no self-overlap on $\mathbb{T}$).
  - **Pointwise positivity everywhere on $\mathbb{R}/\mathbb{Z}$:** $a > 0$, $w > 0$, $\eta > 0$, $\mathbf{1}_{J^+} \ge 0$, and $F_k = \frac{1}{k+1}|\sum_{j=0}^k e(jz)|^2 \ge 0$ everywhere, so $Q_J = a + w(\mathbf{1}_{J^+} * F_k + \eta) \ge a + w\eta > a > 0$ everywhere on $\mathbb{T}$.
  - **Arc domination (including endpoints):** For $x \in \overline{J}$, every shift $|u| < v$ satisfies $x - u \in J^+$ strictly, so $(\mathbf{1}_{J^+} * F_k)(x) \ge 1 - \int_{v \le |u| \le 1/2} F_k(u)\,du \ge 1 - \eta$, giving $Q_J(x) \ge a + w = \exp(t(1-q))$.
  - **Mean and $\ell^1$ norm:** $\widehat{Q}_J(0) = a + w(p + 2v + \eta) < e^{-\rho} < 1$, and positivity implies $|\widehat{Q}_J(h)| \le \widehat{Q}_J(0) < 1$, so $\|\widehat{Q}_J\|_{\ell^1} < 2K + 1 = C$. Independent of $b, N, \mu$. Independently verified numerically for general Lemma 3 polynomials in our scratch audit script.

### 3.4 Block Bounds, Small Bases, Persistence, and Theorems 1 & 2 (§§4–6, lines 171–314)
- **Lemma 4 (`README.md:173-183`):** Uses the **lowest** nonzero index $j \ge r \ge s$ of a nonzero row $h \in [-K, K]^L$: $\xi / b^j \equiv h_j \pmod{b}$ with $0 < |h_j| \le K < b$ rules out $\xi = 0$ and forces $b^s \mid \xi$ and $|\xi| \ge b^s$ for all $b > K$ (sharper than top-index $b \ge 2K+2$!). Constant term is $\widehat{Q}_J(0)^m < e^{-\rho m}$, nonzero rows contribute at most $C^m T(b^s)$. No independence assumption of any kind is used.
- **Lemma 5 (`README.md:185-194`):** Cleverly avoids a $g^2$ factor by noting $e^z \ge 1+z \implies \frac{1}{N}\sum_{i<N} Q_J(y_i) > 1 \implies \frac{1}{N}\sum_{1 \le |h| \le K} \widehat{Q}_J(h) S_N(b, h) > 1 - e^{-\rho} \implies |S_N(b, h)| > \kappa N$ for some $1 \le h \le K$, $\kappa = (1 - e^{-\rho})/C < 1$. For $k^2 \le N < (k+1)^2$ with $k \ge R \ge 6/\kappa > 6$, $2k+1 \le 3k \le \kappa k^2/2$ yields $|S_{k^2}(b, h)| > \frac{\kappa}{2} k^2$. Summing Chebyshev bounds $\frac{4V}{\kappa^2 k^2}$ over $b \in \mathcal{S}$, $1 \le h \le K$, and $k \ge R$ ($\sum_{k \ge R} k^{-2} \le \frac{1}{R-1}$) gives $U_{\mathcal{S}}(R) = \frac{4VK|\mathcal{S}|}{\kappa^2(R-1)}$ (valid even if $\mathcal{S} = \emptyset$). Uses only Lemma 2's full-sample conclusion, which holds for every $N \ge 1$.
- **Theorem 1 / A1-poly (`README.md:209-244`):**
  - $V \le 1 + 2L_\mu/(1 - 2^{-\sigma})^2$ is exact ($\sum_{j \ge 1} j q^{j-1} = (1-q)^{-2}$ for $q = 2^{-\sigma}$).
  - Fixed integer $b_0 > K$ chosen **after** slack with $(\sigma\delta/2)\log b_0 \ge \log C + \rho$.
  - For $N \ge 2/\delta$, $s = \lfloor \delta N \rfloor \ge \delta N / 2$. Single block $M = N - s \ge (1-\delta)N$ for every $b_0 \le b \le e^{\lambda N}$ yields $C^M T(b^s) \le L_\mu C^N b_0^{-\sigma\delta N/2} \le L_\mu e^{-\rho N}$, hence total failure sum $W_N = g^2(1 + L_\mu) e^{-a_0 N}$ with $a_0 = (1-\delta)\rho - \lambda > 0$.
  - Small bases $\mathcal{S} = \{2, \dots, b_0 - 1\}$ handled by Lemma 5; persistence ($P_x(N, \epsilon) \ge \lfloor e^{\lambda N} \rfloor$) follows from nested events $n \ge R^2$ without instantaneous monotonicity; rational squeezing over $(r, q) \in \mathbb{Q}^2$ with $0 < r < \epsilon$ and $\lambda < q < I(r)$ gives one Borel set $\Omega_\mu$ of $\mu$-measure 1 covering all four ranges and all real $\epsilon \in (0, 1)$, including the exact floor inequality $P_x(N, \epsilon) \ge P_x(N, r) \ge \lfloor e^{q N} \rfloor \ge \lfloor e^{\lambda N} \rfloor$.
  - **Verdict for independent citation:** Completely self-contained, sharp, and ready for Package B, BaseRange, and Package H.
- **Theorem 2 / A1-subexp (`README.md:246-298`):**
  - $\rho T_0 > 5$, $u = \log b + \log N$, $m_0 = \lceil T_0 u \rceil$.
  - **Block splitting:** For $M \le m_0$ (including equality $M = m_0$), single block of length $M$; for $M > m_0$, write $M = l m_0 + r$ ($l \ge 1, 0 \le r < m_0$) and take $l-1$ blocks of length $m_0$ plus one final block of length $m_0 + r \in [m_0, 2m_0)$ (works cleanly even at $l = 1$). Pigeonhole by length-weighted average guarantees excess $> d$ on some block.
  - **Uniformity:** For $N \ge 2/\delta > 2$ and $K < b \le e^{\lambda N}$, $s \ge \delta N / 2$, $u \ge \log 6 > 1$, $\log N \le \sqrt{N}$ ($\max_{t \ge 1} (\log t)/\sqrt{t} = 2/e < 1$), giving $u/\sqrt{s\log b} \le L = \sqrt{2/\delta}(\sqrt{\lambda} + 1/\sqrt{\log 2})$ uniformly in $b, N$, and $m \le 2m_0 \le 2(T_0+1)u$ in both cases.
  - **Single fixed $A$ and common threshold:** $A \ge L(2(T_0+1)\log C + 5)$ is independent of $b, N$. Requiring $N \ge N_0 \ge 2/\delta$ with $2^{\lfloor \delta N_0 \rfloor} \ge H_A$ gives $b^s \ge 2^s \ge H_A$ for all $b \ge 2$ and all $N \ge N_0$, hence $C^m T(b^s) \le e^{-5u} = (bN)^{-5}$.
  - **First-term accounting & tail constant $1/6$:** Bases with $M \le m_0$ contribute $e^{-\rho(N-s)} + (bN)^{-5}$; bases with $M > m_0$ contribute at most $N \cdot 2(bN)^{-5}$. Because $(bN)^{-5} \le 2N(bN)^{-5}$, summing over all $K < b \le e^{\lambda N}$ is bounded by $W_N = g^2(e^{\lambda N - \rho(N-s)} + 2N\sum_{b \ge 2}(bN)^{-5})$. Integral comparison gives $\sum_{b \ge 2} b^{-5} \le \int_1^\infty x^{-5}dx = 1/4$ and $\sum_{n \ge R^2} n^{-4} \le \int_{R^2-1}^\infty x^{-4}dx = \frac{1}{3(R^2-1)^3}$, whose product with $2$ is literally $\frac{1}{6(R^2-1)^3}$. Exact!
- **Corollary 2.1 (`README.md:299-314`):** Choosing $d, \rho, \delta, g, K, C, T_0$ before $\lambda$ and setting $D = 2(T_0+1)\log C + 5$, any $0 < \lambda < \min\{(1-\delta)\rho, \delta(c/D)^2\}$ satisfies $\limsup_{N\to\infty}\sup_{K < b \le e^{\lambda N}} u/\sqrt{s\log b} \le \sqrt{\lambda/\delta} < c/D$, so $Du \le c\sqrt{s\log b}$ eventually for all $b$ in range. Zero circularity; countable intersection over rational tolerances yields positive lower rates for all real $\epsilon \in (0, 1)$.

---

## 4. Adversarial Mathematical Audit of A2 (`notes/phase94/Fourier/Upper/`)

### 4.1 Inner Taper, Fixed-Fraction Cut, and Auxiliary Trial (§2, lines 54–108)
- **Acyclic parameter DAG:** $(\epsilon, \lambda > I(\epsilon)) \to p \in (0, 1-\epsilon)$ with $D(p+\epsilon \| p) < \lambda \to \tau \in (p+\epsilon, 1)$ with $D(\tau \| p) < \lambda \to \rho \in (0, p/4)$ with $\tilde p = p - 3\rho$ and $D(\tau \| \tilde p) < \lambda' < \lambda \to \sigma \in (0, \tau - p - \epsilon) \to \delta \in (0, 1 - \frac{p+\epsilon}{\tau-\sigma}] \to \eta \in (0, \sigma)$ with $(1-\delta)D(\sigma\|\eta) > 2\lambda$ (valid since $D(\sigma\|\eta) \ge \sigma\log(1/\eta) - \log 2$) $\to K = \lceil 1/(2\rho\eta) \rceil \ge 3$. All fixed independently of $N$.
- **Inner taper $f = g * F_K$ (`README.md:73-92`):** $g = 1$ on $[2\rho, p-2\rho]$ (nonempty since $4\rho < p$), $0$ outside $[\rho, p-\rho]$, linear ramps of width $\rho$; mean $= (p-4\rho)+\rho = p-3\rho = \tilde p$, preserved identically by convolution with $F_K$. For $t \in [p, 1]$ (including $t \equiv 0 \pmod 1$), $|u| < \rho$ keeps $\{t - u\} \notin [\rho, p-\rho]$, so $f(t) \le 2\int_\rho^{1/2}\frac{du}{4(K+1)u^2} < \frac{1}{2(K+1)\rho} < \eta$. Optional degree-exactness perturbation $(1-\gamma)f + \gamma w$ preserves $[0, 1]$-range, mean $\tilde p$, and leakage $< \eta$.
- **Auxiliary coin trial $W_b(x)$ (`README.md:94-108`):** $Q = \{s, \dots, N-1\}$ ($s = \lfloor \delta N \rfloor$, $m = N - s \ge (1-\delta)N$, $k = \lceil \tau m \rceil$). Averaging over independent $U_i \sim \mathrm{Unif}[0,1)$ with $(x, b)$ **fixed** makes zero independence assumption on the orbit $\{b^i x\}$. If $D_N^\star(x; b) \le \epsilon$, retained visits to $[0, p)$ are $\le N(p+\epsilon) \le m(\tau-\sigma)$, forcing at least $k - m(\tau-\sigma) \ge \sigma m$ leakage successes, bounded by $\Pr(\mathrm{Bin}(m, \eta) \ge \sigma m) \le \exp(-m D(\sigma\|\eta)) \le e^{-2\lambda N}$ for every $N \ge 1$ without rounding assumptions on $\sigma m$.

### 4.2 Multilinear $\ell^1$ Bound and Binomial Tail Lower Bound (§3, lines 110–145)
- **Tightened $\ell^1$ norm (`README.md:123-129`):** Since $f \ge 0$ and $1 - f \ge 0$, $|d_1(h)| \le \tilde p$ and $|d_0(h)| \le 1 - \tilde p$ for all $|h| \le K$, so $\|d_0\|_1 + \|d_1\|_1 \le (2K+1)(1 - \tilde p + \tilde p) = 2K+1$, yielding $\|\alpha\|_1 \le (2K+1)^m \le (6K)^N$ (strictly sharper than Phase 93 Resonance's $(4K+2)^{N-1}$).
- **Zero-frequency uniqueness:** For $b > K$, lowest occupied index $\ell \ge s$ gives $\xi_b(h)/b^\ell \equiv h_\ell \not\equiv 0 \pmod{b}$, so $|\xi_b(h)| \ge b^s \ge H^s$.
- **Constant term $a = \Pr(\mathrm{Bin}(m, \tilde p) \ge k)$ (`README.md:135-145`):** For large $N$, $0 < k < m$ and $q = k/m \in [\tau, \tau + 1/m)$. The ratio $\frac{(m-r)k}{(r+1)(m-k)}$ is $> 1$ for $r < k$ and $< 1$ for $r \ge k$, so $k$ is the strict mode of $\mathrm{Bin}(m, q)$ with mass $\ge \frac{1}{m+1}$. Likelihood-ratio tilting gives $a \ge \frac{\exp(-m D(q\|\tilde p))}{m+1}$. Checking $N - s$ vs $N$: $-\frac{1}{N}\log(\text{bound}) = \frac{m}{N} D(q\|\tilde p) + \frac{\log(m+1)}{N} \to (1-\delta) D(\tau\|\tilde p) < D(\tau\|\tilde p) < \lambda'$, so the $\delta$-fraction cut actually *strengthens* the lower bound $a \ge e^{-\lambda' N}$ eventually!

### 4.3 Near-Cancellation Counting in $[H, 2H)$ (§4, lines 147–185)
- **Hypotheses:** $H \ge 4K+2 \ge 6$, $1 \le s < N$, $L = H^{s-1}$.
- **Zero rows and diagonals:** Diagonals $b = c$ are always near via $l = -h \ne 0$ ($0 < L$). One-zero pairs ($h = 0, l \ne 0$ or $l = 0, h \ne 0$) have modulus $\ge H^s > H^{s-1} = L$, so every row pair $(h, l) \ne (0, 0)$ of a **far** pair has $|\xi_b(h) + \xi_c(l)| \ge L$.
- **Geometric tail inequality and edge cases $i = s, j = s$:** For top indices $i, j \ge s$, tails are $\le K(b^i - b^s)/(b-1) < \frac{K b^i}{H-1}$ (empty/zero when $i = s$) and $< \frac{K c^j}{H-1}$ (zero when $j = s$). Since $b^i, c^j \ge H^s = H L$, $L \le \frac{b^i + c^j}{2H} < \frac{K}{H-1}(b^i + c^j)$, giving $|h_i b^i + l_j c^j| \le \frac{2K}{H-1}(b^i + c^j)$.
- **Opposite leading signs:** $\theta = \frac{2K}{H-1} \le \frac{2K}{4K+1} < \frac{1}{2}$, so equal signs would give $\ge b^i + c^j > \theta(b^i + c^j)$, contradiction.
- **Log-interval counting (including $b = c$ and $u b^i = v c^j$):** $X = u b^i$, $Y = v c^j$ ($1 \le u, v \le K$) satisfy $|X - Y| \le \theta(X + Y) \implies \frac{1-\theta}{1+\theta} \le \frac{Y}{X} \le \frac{1+\theta}{1-\theta}$. Since $\frac{d}{dt}\log\frac{1+t}{1-t} = \frac{2}{1-t^2} \le \frac{8}{3}$ on $[0, 1/2)$, $\log c$ lies in an interval of length $\le \frac{16\theta}{3j} = \frac{32K}{3j(H-1)}$. MVT spacing $\ge d/(2H)$ in $[H, 2H)$ yields $\le 1 + \frac{64KH}{3j(H-1)} \le 1 + \frac{26K}{j}$ integers $c$ (using $H \ge 6 \implies \frac{64}{3}\cdot\frac{6}{5} = \frac{128}{5} = 25.6 \le 26$). Summing over $m^2$ index pairs and $K^2$ leading magnitudes yields $\le C_K m^2 \le C_K N^2$ with $C_K = (1+26K)K^2$. Pure-power exclusion $b^i \ne c^j$ for distinct $b, c \in [H, 2H)$ is exact.

### 4.4 Far Pairs, Variance, Squeezing, GF-663 Preservation, and §6 Controls (§§5–6, lines 187–266)
- **Theorem 1 (GF-663 Theorem 5.3 preserved):** Under $T(L) \le C L^{-\beta}$ eventually, $(6K)^{2N} T(L) \le C \exp(2N\log(6K) - \beta(s-1)\log H) \le E_N = e^{-4\lambda N}$ eventually, working with **both** $s = \lfloor \delta N \rfloor$ and the original logarithmic cut $s = \lfloor \log N \rfloor$ (since $s \le \delta N$ eventually preserves $m \ge (1-\delta)N$ and $m/N \to 1$ preserves $-\frac{1}{N}\log a \to D(\tau\|\tilde p) < \lambda'$).
- **Theorem 2 ($\forall A > 0$):** With $s = \lfloor \delta N \rfloor$ and $N \ge 4/\delta$, $s - 1 > \delta N - 2 \ge \frac{\delta N}{2}$ gives $\log L \ge \frac{\delta\lambda}{2}N^2$ (asymptotically $\delta\lambda N^2$). Choosing one $A$ with $A\sqrt{\delta\lambda} > C_* = 2\log(6K) + 4\lambda$ (explicitly $A > C_*\sqrt{2/(\delta\lambda)}$) beats $(6K)^{2N} e^{4\lambda N}$ for all $L \ge L_A$.
- **Variance and contradiction:** $|\mathbb{E} W_b - a| \le E_N$ and (far pairs) $|\mathbb{E}(W_b W_c) - a^2| \le E_N \implies |\mathrm{Cov}(W_b, W_c)| \le 3E_N$ (using $a, \mathbb{E} W_b, \mathbb{E} W_c \in [0, 1]$). Near pairs satisfy $\mathrm{Cov}(W_b, W_c) \le \mathbb{E} W_b \le \frac{5}{4} a$ once $E_N \le a/4$. With $\mathbb{E} S \ge \frac{3}{4} H a$,
  $$\frac{\mathrm{Var}(S)}{(\mathbb{E} S)^2} \le \frac{5/4}{9/16}\frac{C_K N^2}{Ha} + \frac{3}{9/16}\frac{E_N}{a^2} = \frac{20 C_K N^2}{9 H a} + \frac{16 E_N}{3 a^2},$$
  summable in $N$ since $Ha \ge e^{(\lambda-\lambda')N}$ and $E_N/a^2 \le e^{-(4\lambda-2\lambda')N}$. On $\{S < Ha/2\}$, $\mathbb{E} S - S \ge \frac{1}{3}\mathbb{E} S$, so Chebyshev + Borel–Cantelli gives $S \ge Ha/2$ eventually a.s., contradicting the passing-shell bound $S \le H e^{-2\lambda N}$ and forcing $B_{\mathrm{star}} < 2H \le 4 e^{\lambda N}$.
- **Minimalist rational squeezing (`README.md:234-238`):** Avoids even proving continuity of $I$: for any $t > I(\epsilon)$, fix an interior $p$ with $D(p+\epsilon \| p) < t$; continuity of $u \mapsto D(p+u \| p)$ keeps $p+r < 1$ and $I(r) \le D(p+r \| p) < t$ for rational $r > \epsilon$ near $\epsilon$; picking rational $\lambda \in (I(r), t)$ gives $\limsup N^{-1}\log R_x(N, \epsilon) \le \limsup N^{-1}\log R_x(N, r) \le \lambda < t$. Completely rigorous!
- **Negative witnesses and logarithmic-cut qualification (§6, lines 240–266):** Positive densities $1 + 2\sum_{j \ge 2} 2^{-j^r}\cos(2\pi 2^{j^4} x)$ ($r = 2, 3$) have exact tail $T(L) = 2^{-j^r}$ at the least $j \ge 2$ with $j^4 \ge \log_2 L$, explicitly demonstrating failure of the logarithmic cut at $r = 3$ (which satisfies Theorem 2) and failure of small fixed $A = \sqrt{\log 2}$ at $r = 2$. Replacing $2^{-j^r}$ by $2^{-256 j^4/\log_2(j^4)}$ ($\le 2^{-j^2}$ for $j \ge 2$, monotonically decreasing since $z/\log_2 z$ increases on $z \ge 16$) beats every polynomial decay yet still clears the logarithmic-cut budget (`256 log 2 > 116`), properly qualifying why polynomial decay is sufficient but not necessary for the logarithmic cut.

---

## 5. Comparison with Blind Derivations (`A0-lower-blind.md`, `A0-boundary-blind.md`) and GF-663

| Dimension | `A0-lower-blind.md` | `A0-boundary-blind.md` | **A1 (`Fourier/Lower`)** | **A2 (`Fourier/Upper`)** |
| --- | --- | --- | --- | --- |
| **Polynomial lower law** | Proved (§3) via residue-class blocking + variable discard ($b \ge 2K+2$) | Proved (§3.1) via Theorem A lacunary moments + Chernoff product | **Theorem 1 (§5):** simplest proof — single threshold $b_0 > K$, single block $M = N-s$, Lemma 1/5 for $b < b_0$ | N/A (upper side only) |
| **Polynomial upper law** | Matches GF-663 Theorem 5.3 | Matches GF-663 Theorem 5.3 | Cites GF-663 Theorem 5.3 for two-sided deduction only | **Theorem 1 (§5):** preserves GF-663 Theorem 5.3 directly + via Theorem 2; tightens $\|\alpha\|_1$ to $(2K+1)^m$ |
| **Sharp subexponential threshold** | $\mathrm{Stretch}(\omega_0)$ lower / $\mathrm{Stretch}(\infty)$ upper ($e^{-\omega \log H / \log\log H}$) | $\forall A>0, T(H) \le e^{-A\sqrt{\log H}}$ (Theorem B, both sides) | **Theorem 2 (§6):** $\forall A>0, T(H) \le e^{-A\sqrt{\log H}}$ via adaptive blocks $[m_0, 2m_0)$ | **Theorem 2 (§5):** $\forall A>0, T(H) \le e^{-A\sqrt{\log H}}$ via fixed-fraction cut $s = \lfloor \delta N \rfloor$ |
| **Critical single-constant gauge ($\exists c>0, e^{-c\sqrt{\log H}}$)** | Not reached | Theorem A: $\lambda_-(c, \epsilon) > 0$ AND sharp small-$c$ law $\lambda_-/c^2 \to \epsilon$ via $2m$-th moments; singular counterexamples (§4) | **Corollary 2.1 (§6):** $\lambda_-(c, \epsilon) \ge \delta(c/D)^2 > 0$ via Chernoff products (no optimality claim) | §6 witness ($r = 2$) confirms single small $A$ fails the stated variance majorization |
| **Logarithmic-cut boundary** | Uses $N_0 = \lfloor \log N \rfloor$, hitting $\mathrm{Stretch}(\infty)$ bottleneck | Switches to $N_0 = \lceil \kappa'' N \rceil$ to reach $\sqrt{\log H}$ | N/A | Explicitly switches to $s = \lfloor \delta N \rfloor$ and exhibits the exact $\mathrm{Stretch}$ witness $2^{-256 j^4/\log_2(j^4)}$ still passing the log cut (§6) |

**Key corroboration:**
1. Both **A1** and **A2** strictly outperform `A0-lower-blind.md`'s $\mathrm{Stretch}$ class and land on the exact sharp gauge $\forall A > 0,\ T(H) \le \exp(-A\sqrt{\log H})$ independently identified by `A0-boundary-blind.md` Theorem B (whose §4 singular counterexamples prove that no weaker gauge $\exp(-\psi(H)\sqrt{\log H})$ with $\psi \to 0$ can force positive lower rate).
2. **A1 Corollary 2.1** and **`A0-boundary-blind.md` Theorem A** are 100% mutually consistent: A1 obtains the Chernoff-product rate $\Omega_\epsilon(c^2)$ that `A0-boundary-blind.md` §2 ("Why moments and not a Chernoff product") predicted, while explicitly flagging the constant gap as a method limitation rather than a necessity claim.
3. **A1 Theorem 1** cleanly closes the polynomial-decay lower-bound gap left `Open` after `notes/phase93/Resonance/README.md` Proposition 5.4(2), while independently reproducing the Proposition 5.4(2) dyadic-mixture obstruction $\mu_\gamma$.

---

## 6. Isolated Verifier Replays, AST Audit, and Independent Sanity Checks

### 6.1 File Hashes (at commit `c1fc750b5fb8b9c236bb0a174f0564afb49bd9d8`)

| File | Bytes | CR bytes | SHA-256 |
| --- | ---: | ---: | --- |
| `notes/phase94/Fourier/Lower/README.md` | 27,720 | 0 | `d034e3f1f183d3ca7255e46c23167bfc9d14cd8b53a64c9fcea06dc1f61eb182` |
| `notes/phase94/Fourier/Lower/verify.py` | 9,616 | 0 | `ec2e58e55ee9a6018d01e6dacbb2ce350f10555ccd0d915520f7fd37c3dee646` |
| `notes/phase94/Fourier/Lower/expected.txt` | 356 | 0 | `1335ff20d9d8cd7d67fda68c4669c8615455a041c1e4075467fe250fe50532fe` |
| `notes/phase94/Fourier/Upper/README.md` | 23,677 | 0 | `59fd8b99f5f3d464988670f66fabae06e4c622bf825fe30f5d648d3543b6382c` |
| `notes/phase94/Fourier/Upper/verify.py` | 11,630 | 0 | `e9b9bdeb631d8a6f6a38830dde0c2c6d9b8b06a8ecd87a71426f465f00278617` |
| `notes/phase94/Fourier/Upper/expected.txt` | 813 | 0 | `7cb00dd63f0f3df471e7be8d7fa0699e709d3b43994590c84588ba14f3fc5c69` |

### 6.2 Isolated Temporary-Directory Replay Results (Python 3.13.13)

Both verifiers were copied alone into fresh empty temporary directories and executed under **both** `python -I -B` and `python -I -B -O`:

| Verifier | Mode | Exit | Stderr | Stdout SHA-256 | Byte-match `expected.txt` | Positive check flag | Corrupted transcript |
| --- | --- | ---: | --- | --- | :---: | :---: | --- |
| `Lower/verify.py` | `-I -B` | `0` | empty | `1335ff20d9d8cd7d67fda68c4669c8615455a041c1e4075467fe250fe50532fe` | **PASS** | `--check copy.txt`: rc 0, match | rc 1, empty stdout, `verify: transcript mismatch` |
| `Lower/verify.py` | `-I -B -O` | `0` | empty | `1335ff20d9d8cd7d67fda68c4669c8615455a041c1e4075467fe250fe50532fe` | **PASS** | `--check copy.txt`: rc 0, match | rc 1, empty stdout, `verify: transcript mismatch` |
| `Upper/verify.py` | `-I -B` | `0` | empty | `7cb00dd63f0f3df471e7be8d7fa0699e709d3b43994590c84588ba14f3fc5c69` | **PASS** | `copy.txt`: rc 0, match | rc 1, empty stdout, `ValueError: transcript mismatch` |
| `Upper/verify.py` | `-I -B -O` | `0` | empty | `7cb00dd63f0f3df471e7be8d7fa0699e709d3b43994590c84588ba14f3fc5c69` | **PASS** | `copy.txt`: rc 0, match | rc 1, empty stdout, `ValueError: transcript mismatch` |

- **Zero-float / zero-assert audit:**
  - `Lower/verify.py`: 0 `ast.Assert` nodes, 0 `float`/`complex` constants or names, 9 `ast.Div` expressions (all verified exact `Fraction` divisions at runtime; see M1). Internal live mutation rejections (`mesh`, `Fourier coefficients`, `nontrivial zero`, `short remainder`) all trigger cleanly.
  - `Upper/verify.py`: 0 `ast.Assert` nodes, 0 `ast.Div` expressions, 0 `float`/`complex` constants or names, enforced by its own `check_source` AST scan. Internal live mutation rejections (4 AST guards, `binomial tail`, `partner set`, `strict cutoff`, `same sign`, `zero row`, `transcript mismatch`) all trigger cleanly. Also verified that the small tensor test polynomial $|\sum_{r=0}^K \chi(rt)|^2/(3(K+1))$ attains maximum $(K+1)/3 \le 1$ specifically for $K \in \{1, 2\}$, so $0 \le f \le 1$ and $0 \le W_b \le 1$ hold faithfully in `tensor()` and `moments()`.

### 6.3 Independent Scratch Sanity Script (Not Committed)

An independent Python sanity script (executed in scratch outside the repository) confirmed:
1. **A1 Lemma 3 general construction:** Directly evaluated $Q_J = a + w(\mathbf{1}_{J^+} * F_k + \eta)$ from exact Fourier series (independent of `Lower/verify.py`'s specialized $F_1, F_2$ majorants) across 6 grid arcs at $\epsilon = 0.5, d = 0.35, \rho = 0.10, \delta = 0.05, g = 21$ (up to $k = 962$), confirming pointwise positivity $\ge a + w\eta$, arc domination $\ge a + w$ including exact endpoints, mean $< e^{-\rho}$, and $\|\widehat{Q}_J\|_{\ell^1} < 2k+1$.
2. **A1 Proposition 5.4(2) dyadic discrepancies:** Independently verified $D_{10}^\star(\frac{99}{100}2^{-10}; 2) = 541/800$ and $D_{10}^\star(\frac{99}{100}2^{-13}; 2) = 1501/1600$ in exact `Fraction` arithmetic.
3. **A2 fresh finite shells (disjoint from `Upper/verify.py`):** Independently enumerated near-resonant pairs ($|\xi_b(h) + \xi_c(l)| < H^{s-1}$) on `(H=12, K=2, N=4, s=2)` (24 ordered pairs, max 4 partners $\le 848$), `(H=18, K=3, N=4, s=2)` (140 pairs, max 10 $\le 2844$), and `(H=10, K=2, N=5, s=3)` (36 pairs, max 5 $\le 848$), verifying single-base frequency gap $\ge b^s$, leading-power superset inclusion, and per-tuple count $\le 1 + \lfloor 26K/j \rfloor$.
4. **A2 exact cosine-density variance:** Independently reconstructed $S = \sum_{b=10}^{19} W_b$ at $K = 2, N = 5, s = 2$ via inclusion-exclusion ($W_b = f_2 f_3 + f_2 f_4 + f_3 f_4 - 2 f_2 f_3 f_4$) and integrated $S$ and $S^2$ against $(1 + \cos(2\pi x))\,dx$ in exact `Fraction` arithmetic, reproducing $\mathbb{E}_\mu[S] = 70/27$ and $\mathrm{Var}_\mu(S) = 463528/531441$ identically.

Again, these finite checks certify only those finite inputs and do not replace the infinite-limit paper proofs audited in §§3–4.
