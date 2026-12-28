# Independent adversarial review: Phase 95 Package A (Index)

- **Audited base commit:** `76e855a872779cce7d218b7ae7ef26040db4c1df`
- **Package:** `notes/phase95/Index/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Cross-checked:** `AGENTS.md`, `docs/phase95-dispatch.md` (§Common contract, §A, §A1–A2), `notes/phase94/Fourier/Lower/README.md`, `notes/phase94/Fourier/Upper/README.md`, `notes/phase94/FirstFailure/README.md`
- **Reviewer scope:** Fresh independent cross-family adversarial proof and code review of Codex-authored Package A. Every inequality, quantifier, limit, degenerate case, and finite check was reconstructed and tested for falsification independently of the package transcript.

> **Standing disclaimers.** Finite checks certify only the finite inputs actually evaluated. They do not establish any asymptotic theorem, measure-theoretic limit, Fourier-decay hypothesis, or claim about an individual unmodified classical constant. Cross-model review is not independent human peer review. Evidence levels remain **Paper proof** for §§1–8 and **Finite certificate** for §9.

## 1. Verdicts and finding counts

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **A1 Lower (§§1–2)** | Definitions, rate convexity/continuity, GF-674 cutoff $\le M_N$, beyond-cutoff retained block $> M_N$, monotone list-prefix persistence | **ACCEPT** | 0 | 0 | 0 |
| **A1 Upper & Partner Lemma (§§3–5)** | Retained set $m \ge M_N/2$ above $H = \lfloor M_N/2 \rfloor$, oriented partner bounds (6)–(8), variance (9), single Fourier cutoff, strict star failure, rational squeezing | **ACCEPT** | 0 | 0 | 0 |
| **A2 Generalizations & Controls (§§6–8)** | Non-nested families & subexponential menus, repeated bases ($I/\theta_\pm$), adaptive control, numerical-size examples, E/H handoffs | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 2 |
| **Finite Certificate (§9, `verify.py`)** | Exact integer scans, Horner cross-check, reverse counterexample, leakage & negative controls, isolated replay | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |
| **Total** | Package A (`notes/phase95/Index/`) | **ACCEPT WITH MINOR NOTES** | **0** | **0** | **3** |

No benchmark status, roster identity, or named-constant normality claim is changed by this package. Commit `76e855a872779cce7d218b7ae7ef26040db4c1df` touches only the four files under `notes/phase95/Index/` (all pure LF, 0 CR bytes).

## 2. Findings ledger

### Blocker findings (0)

None.

### Major findings (0)

None.

### Minor findings (3)

1. **Leakage-control comparison ceiling uses subcritical $\lambda = \log 2$ for $\epsilon = 3/4$** (`notes/phase95/Index/README.md` §9 line 319; `notes/phase95/Index/verify.py` lines 174–197).
   - *Observation:* In `leakage_control()`, the chosen parameters are $\epsilon = 3/4$, $p = 1/8$, $\tau = 15/16$, $\sigma = 1/32$, $N = 32$, $s = 1$, and `check_leakage` tests the exact off-interval tail $(1 + 31(D-1))/D^{31}$ ($D = 2^{256}$) against $4^{-N} = e^{-2(\log 2)N}$. At $\epsilon = 3/4$, symmetry gives $I(3/4) = D(7/8 \Vert 1/8) = \frac{3}{4}\log 7 \approx 1.4594 > \log 2 \approx 0.6931$ (and $D(15/16 \Vert 1/8) \approx 1.7242$), so $\lambda = \log 2$ is subcritical for $\epsilon = 3/4$, whereas (4) in §3 operates at $\lambda > I(\epsilon)$.
   - *Impact:* Non-blocking. Every literal inequality stated in §9 and checked in `verify.py` is true, the actual leakage tail is $\approx 31 \cdot 2^{-7680} \approx e^{-5320}$ (beating $e^{-2\lambda N}$ even for supercritical $\lambda$, e.g. $\lambda = 3\log 2 > I(3/4)$ giving $64^{-32}$), and the zero-allowance rejection works as intended. Tightening `4**n` to a supercritical base (such as `64**n` or `1024**n`) in a future cleanup would match §3's supercritical regime directly.

2. **Index-$1$ shared-power remark at $s > 1$** (`notes/phase95/Index/README.md` §7 line 299).
   - *Observation:* The remark *"The bases $2^h, 2^{h^2}$ can even share the positive-time sample at indices $h, 1$ when $N > h$. Such exact relations are charged in (8)."* requires $h \ge 2$ for distinct bases and matches the finite lemma (8) literally at $s = 1$. In the asymptotic proof of §§3–5 where $s = \lfloor \delta N \rfloor > 1$ eventually, index $1$ is discarded from $Q = \{s, \dots, N-1\}$; the surviving exact power relations charged in (8) are instead higher multiples $(2^h)^{kh} = (2^{h^2})^k$ with $s \le k$ and $kh < N$.
   - *Impact:* Non-blocking; purely expository and no proof step depends on it.

3. **Weak vs. strict monotonicity phrasing at $a = 0$** (`notes/phase95/Index/README.md` §6 line 281).
   - *Observation:* In the oscillating-repeat construction, the note states *"$\log(m-a)/\log m$ increases for fixed $a \ge 0$ and $m - a \ge 1$"*. At $a = 0$ the ratio is constant ($1$) rather than strictly increasing.
   - *Impact:* Non-blocking. The construction begins with two distinct entries and enters a repeat stage until $\log 2 / \log m \le 1/3$ ($m_1 = 8, d(8) = 2$), so every insertion stage actually has $a \ge 6 > 0$ and $m - a \ge 2$, where the derivative $(m\log m - (m-a)\log(m-a))/(m(m-a)(\log m)^2)$ is strictly positive.

## 3. Adversarial mathematical audit

### 3.1 Definitions, conventions, and rate function (§1)

- **Measure & Fourier condition (1):** Matches the dispatch contract: $T(H) = \sup_{|h|\ge H}|\widehat\mu(h)|$, $\forall A > 0\ \exists H_A \ge 1\ \forall H \ge H_A,\ T(H) \le \exp(-A\sqrt{\log H})$. Lebesgue measure ($T(H) = 0$ for $H \ge 1$) and polynomial Fourier decay both satisfy (1). No single fixed decay constant is substituted.
- **Sampling & Borel measurability:** Samples $y_i = \{b^i x\}$ ($0 \le i < N$) use terminating radix expansions at endpoints, sharing $y_0 = \{x\}$ across bases. Half-open intervals $[u, v)$ with $u \in (0,1]$ and $v \in (0,1]$ approximated strictly from below by rationals (keeping $u = 0$ fixed for $u = 0$) preserve $\mathbf{1}_{[u,v)}(y)$ in the limit for every $y \in [0,1)$, including $y = u$ and $y = v$. Thus $D_N$ and $D_N^\star$ are Borel.
- **Indices and monotonicity:** Strict failure ($D > \epsilon$), equality passes. Event inclusions $\{D_N^\star > \epsilon\} \subseteq \{D_N > \epsilon\}$ and instantaneous $\subseteq$ persistent give $J_{\rm PE} \le J_{\rm E}, J_{\rm PS} \le J_{\rm S}$. Each index is nondecreasing in $\epsilon$. The distinctions among $J$, passing prefix length $J - 1$, winning base $b_J$, and running maximum $\max_{j \le J} b_j$ are preserved.
- **Rate $I(r)$:** $\partial_q^2 D(q \Vert p) = 1/(q(1-q)) \ge 4 \implies I(r) \ge 2r^2$. Joint convexity of $a\log(a/b)$ follows from its exact second differential $(da - (a/b)db)^2/a \ge 0$, implying joint convexity of $D$, convexity of $I$ on $(0,1)$, and hence continuity on $(0,1)$.

### 3.2 Lower bound (§2)

- **Parameter hierarchy:** For $0 < \lambda < I(\epsilon)$, choosing $\lambda < \lambda_0 < I(\epsilon)$, $0 < d < \epsilon$ with $I(d) > \lambda_0$, $\lambda_0 < \rho < I(d)$, $0 < \delta < \epsilon - d$ with $(1-\delta)\rho > \lambda_0$, and $2/g < \epsilon - d - \delta$ is feasible by continuity of $I$. With $s = \lfloor \delta N \rfloor$ and $r = N - s \ge 1$, outward grid rounding strictly satisfies $p < \ell + 2/g < 1 - d - \delta < 1$ even at grid ties, leaving count $> N(p + d + \delta)$ overall and $> r(p + d)$ after discarding $0 \le i < s$ (including $y_0$). At most $g(g-1) \le g^2$ grid arcs with $0 < p < 1 - d$ arise.
- **Fejér majorant & one-block bound (2):** $a_0 + wp = e^{-D(q\Vert p)} \le e^{-I(d)} < e^{-\rho}$. The Fejér tail bound $2\int_v^{1/2} \frac{dz}{4(k+1)z^2} < \frac{1}{2(k+1)v} = \eta$ ensures $Q_B \ge a_0 + w\mathbf{1}_B = \exp(t(\mathbf{1}_B - q)) > 0$ even on the closed arc, with mean $< e^{-\rho}$. For $b > K$, lowest-occupied-index reduction $\xi/b^{i_0} \equiv h_{i_0} \pmod b$ forces $|\xi| \ge b^s$ for every nonzero row, yielding (2): $e^{-\rho l} + C^l T(b^s)$.
- **Bases $\le M_N$ via GF-674:**
  - Fixed bases $b \le K$: For $0 \le i < j < N$ and $h \ne 0$, $|h|(b^j - b^i) \ge (b-1)b^{j-1} \ge 2^{j-1}$, giving $L^2$ bound $N + 2\sum_{j\ge 1} j T(2^{j-1}) = N + O(1)$ (convergent under (1) with $A=1$). Borel–Cantelli along $N = k^2$ and gap $N - k^2 \le 2k < 2k+1$ gives a.s. orbit-average convergence of $Q_B$ to its mean $< e^{-\rho} < 1$, whereas full-sample failure forces the average $> 1$ via $e^z \ge 1 + z$.
  - Growing bases $K < b \le e^{\lambda_0 N}$: For $N \ge 2/\delta$, $s \ge \delta N/2$, $u = \log(bN) \ge 1$, $\log N < \sqrt N$, giving the uniform ratio bound $u/\sqrt{s\log b} \le \sqrt{2/\delta}(\sqrt{\lambda_0} + 1/\sqrt{\log 2})$. Block lengths lie in $[l_0, 2l_0 - 1]$ when $r > l_0$ (appending any remainder avoids short tail blocks) and equal $r$ when $r \le l_0$; all satisfy $l \le 2(T_0 + 1)u$. Choosing $A$ in (1) above the ratio bound times $(2(T_0+1)\log C + 5)$ yields $C^l T(b^s) \le (bN)^{-5}$ once $2^s \ge H_A$, and total failure probability at most $g^2(e^{\lambda_0 N - \rho r} + 2N\sum_{b\ge 2}(bN)^{-5})$, summable because $(1-\delta)\rho > \lambda_0$. Because $\lambda_0 > \lambda$, eventually $M_N = \lceil e^{\lambda N} \rceil \le \lfloor e^{\lambda_0 N} \rfloor$, covering all listed bases $\le M_N$ persistently.
- **Bases $> M_N$ and persistence:** At most $M_N$ entries among the first $M_N$ exceed $M_N$ (and hence exceed $K$ eventually). Applying (2) to the entire retained block of length $N - s$ yields (3): $g^2 M_N(e^{-\rho(N-s)} + C^N T(M_N^s))$. Both terms are summable: $(1-\delta)\rho > \lambda_0 > \lambda$ kills the first, and $\log(M_N^s) \ge (\delta\lambda/2)N^2$ with $A\sqrt{\delta\lambda/2} > \log C + \lambda + 1$ kills the second. No upper numerical bound on $b_j$ enters anywhere.
- **Monotone list-prefix persistence:** Almost surely, for all $n \ge N_0(x)$ the entire prefix of length $M_n$ passes instantaneously at length $n$. For $N \ge N_0(x)$ and any $n \ge N$, $M_n \ge M_N$, so the first $M_N$ entries of the fixed list $\mathcal{L}$ are contained in the first $M_n$ entries and pass at every $n \ge N$, giving $J_{\rm PE} > M_N$ without assuming monotonicity of $D_n$ or of $b_j$.

### 3.3 Upper test, oriented partner count, and variance (§§3–5)

- **Retained base set $\mathcal{B}$ (§3):** Among the first $M_N$ distinct integers $\ge 2$, at most $H - 2$ are $< H = \lfloor M_N/2 \rfloor$ (for $H \ge 2$), so $m = |\mathcal{B}| \ge M_N - (H - 2) = \lceil M_N/2 \rceil + 2 \ge M_N/2$.
- **Auxiliary star test & leakage (4):** Parameters $\lambda' \in (I(\epsilon), \lambda)$, $p, \tau, w, \tilde p = p - 3w$, $\sigma < \tau - p - \epsilon$, $\delta \le 1 - (p+\epsilon)/(\tau-\sigma)$, and $(1-\delta)D(\sigma\Vert\eta) > 2\lambda$ are feasible and fixed independently of $N$ and $\mathcal{B}$. The taper $f = g * F_K$ ($K = \lceil 1/(2w\eta)\rceil$) satisfies $0 \le f \le 1$, mean $\tilde p$, and $f(t) \le \frac{1}{2(K+1)w} < \eta$ for all $t \notin (0, p)$ (including $t = 0$ and $t = p$). On $D_N^\star \le \epsilon$, full visits to $[0, p)$ are at most $N(p+\epsilon) \le r(\tau-\sigma)$, forcing $\ge \sigma r$ off-interval auxiliary successes; exponential Markov gives $W_b(x) \le e^{-r D(\sigma\Vert\eta)} \le e^{-2\lambda N}$ (including at equality $D_N^\star = \epsilon$).
- **Coefficient sum & constant term (5):** Nonnegativity of $f$ and $1 - f$ gives $\|d_1\|_1 + \|d_0\|_1 \le (2K+1)(\tilde p + 1 - \tilde p) = 2K + 1$, so $\sum_h |\alpha_h| \le (2K+1)^r \le (6K)^N$. For $b > K$, only $h = 0$ has zero frequency, giving $a = \alpha_0 = \Pr(\mathrm{Bin}(r, \tilde p) \ge k)$. The mode check at $q = k/r$ gives $\Pr(\mathrm{Bin}(r, q) = k) \ge 1/(r+1)$ and parameter change gives $a \ge (r+1)^{-1} e^{-r D(q\Vert\tilde p)} \ge e^{-\lambda' N}$ eventually because $(1-\delta)D(\tau\Vert\tilde p) < \lambda'$.
- **Finite partner lemma for H (§4):** Checked under exact finite hypotheses $K \ge 1$, $H \ge 4K+2$, $1 \le s < N$, $m$ distinct integers $\ge H$, $L = H^{s-1}$:
  - One-row vs. zero-row: $|\xi_b(h)| \ge b^s \ge H^s > H^{s-1} = L$ (strict since $H \ge 6$).
  - Diagonal pairs: $(b, b)$ is always near via $l = -h \ne 0$ ($r = N-s \ge 1, K \ge 1$).
  - Numerical orientation $b \ge c \ge H$: Tails sum to at most $K\frac{b^i - b^s}{b-1} + K\frac{c^j - c^s}{c-1} \le \frac{K}{c-1}(b^i + c^j)$ (valid including empty tails $i = s$ or $j = s$). Residual $L \le c^{s-1} \le \frac{b^i + c^j}{2c}$ (since $b^i \ge c^s, c^j \ge c^s$, valid even at $s = 1$). Adding gives $|h_i b^i + l_j c^j| < (\frac{K}{c-1} + \frac{1}{2c})(b^i + c^j) < \frac{2K}{c-1}(b^i + c^j) = \theta(b^i + c^j)$ with $\theta = \frac{2K}{c-1} \le \frac{2K}{4K+1} < \frac{1}{2}$.
  - Opposite signs & (6): Equal signs would force $|h_i b^i + l_j c^j| \ge b^i + c^j > \theta(b^i + c^j)$, impossible. Thus signs oppose and $|X - Y| \le \frac{2K}{c-1}(b^i + c^j) \le \theta(X + Y)$, yielding $R = \max(X,Y)/\min(X,Y) \le (1+\theta)/(1-\theta)$ and $R - 1 \le 4\theta = 8K/(c-1)$.
  - Width bounds: The log derivation explicitly states its extra condition $c - 1 \ge 8K$ (automatically met for $H \to \infty$), giving $|z - c| \le 32K/j$. Immediately afterward, the algebraic proof (7) removes $c - 1 \ge 8K$ and proves the stronger bound $j|z - c| = j\min(z,c)(D-1) \le c(R-1) \le 8Kc/(c-1) \le 16K$ under just $H \ge 4K+2$ (since $c \ge 6 \implies c/(c-1) \le 6/5 < 2$), with no logarithm, no shell upper endpoint, and no bound on $b/c$. The root-free elimination $(c_2/c_1)^j \le (1 + 8K/(c_1-1))(1 + 8K/(c_2-1)) \le 1 + 32K/(c_1-1)$ plus Bernoulli independently yields $j(c_2 - c_1) \le 64K$ for Lean/Package H.
  - Ordered pair total (8): Magnitudes $(u,v)$ determine $z$ without sign multiplicity (negating both rows preserves $|\xi_b(h) + \xi_c(l)|$), so at most $r^2 K^2$ tuples $(i,j,u,v)$ occur per fixed $b$, giving $|P_b| \le C_K r^2$ with $C_K = (1 + 64K)K^2$. Because every diagonal is in $P$ and nearness is symmetric, $|P| = 2\sum_b |P_b| - m \le 2 C_K m N^2$.
  - Reverse counterexample: At $K = s = 1$, $H = c = 10$, $j = N - 1 \ge 3$, the $3^{j-1}$ bases $b = 10^j + \sum_{l=1}^{j-1} d_l 10^l$ ($d_l \in \{-1,0,1\}$) are all $> 10$, pairwise distinct (first differing digit mod 10), and cancel $b^1$ exactly against a valid row of $c = 10$. This refutes any uniform $O_K(N^2)$ bound on larger partners per fixed smaller base.
- **Variance (9) and simultaneous limit (§5):** With $\log L = \delta\lambda N^2 + O(N)$, choosing $A\sqrt{\delta\lambda} > 2\log(6K) + 4\lambda$ yields $(6K)^{2N}T(L) \le E = e^{-4\lambda N}$ uniformly for all bases $b, c \ge H$ regardless of how large they are. Single expectations satisfy $|\mathbb{E}W_b - a| \le E$, far pairs satisfy $|\mathbb{E}(W_b W_c) - a^2| \le E$ and $|\mathrm{Cov}(W_b, W_c)| \le 3E$, and near pairs (diagonals included) satisfy $\mathrm{Cov}(W_b, W_c) \le \mathbb{E}W_b \le 5a/4$ once $E \le a/4$. Dividing $\mathrm{Var}(S) \le \frac{5}{2} C_K m N^2 a + 3 m^2 E$ by $(\mathbb{E}S)^2 \ge \frac{9}{16} m^2 a^2$ recovers the exact constants $\frac{40 C_K N^2}{9ma} + \frac{16 e^{-4\lambda N}}{3a^2}$ in (9). Chebyshev on $\{S < ma/2\}$ (deviation $\ge \frac{1}{3}\mathbb{E}S$) gives $9 \times (9)$, summable by (5) and $m \ge M_N/2$. Borel–Cantelli gives $S \ge ma/2$ eventually, hence at least $ma/2 - m e^{-2\lambda N} \ge ma/3$ strict star failures in $\mathcal{B}$, so $J_{\rm S} \le M_N$. Countable intersection over rational tolerances $r \in \mathbb{Q} \cap (0,1)$, rational rates $\lambda_- < I(r) < \lambda_+$, and a prescribed countable family of lists produces a single Borel event (independent of $\mu$, full measure under every $\mu$ satisfying (1)) on which monotonicity and continuity of $I$ yield A1 simultaneously for all real $\epsilon \in (0,1)$ and all four tests.

### 3.4 A2 generalizations, controls, and scope (§§6–8)

- **Varying non-nested finite sets and subexponential menus (§6):**
  - Large sets ($|S| \ge \lceil e^{\lambda_+ N}\rceil$): Selecting a prescribed subset of size $\lceil e^{\lambda_+ N}\rceil$ per qualifying set and multiplying (9)'s Chebyshev bound by $R_N = e^{o(N)}$ remains summable without any union over lengths.
  - Small sets ($|S| \le \lceil e^{\lambda_- N}\rceil$, persistent extreme): Without nesting across $N$, instantaneous passage at length $n$ does not automatically cover earlier sets from $N < n$. Forming the cumulative union $U_n = \bigcup_{N \le n} \bigcup_{\text{small } S \in \mathcal{F}_N} S$ has size $\le \sum_{N \le n} R_N \lceil e^{\lambda_- N}\rceil = e^{(\lambda_- + o(1))n} \le \lceil e^{\lambda_0 n}\rceil$ for $\lambda_- < \lambda_0 < I(\epsilon)$. Splitting $U_n$ at $M_n = \lceil e^{\lambda_0 n}\rceil$ (natural order at an intermediate exponent above $\lambda_0$ for $\le M_n$, plus (3) for $> M_n$) is summable in $n$ and forces every small $S \in \mathcal{F}_N$ ($N \ge N_0$) to pass at every $n \ge N$. Rational squeezing uses $\tilde\lambda_- > \lambda_-$ for small budgets and $\tilde\lambda_+ < \lambda_+$ for large budgets (correct directions).
  - Subexponential ordered menus: Applying the set bounds to prefixes at rational rates $q > 0$ gives uniform convergence $\max_{1\le h\le R_N} |N^{-1}\log J_{\mathcal{L}_{N,h},x}(N,\epsilon) - I(\epsilon)| \to 0$, permitting post-sampling selection from the menu, while accurately noting that finite lists must have minimum length eventually above a supercritical budget.
- **Repeated bases (§6):** Bounded $d(m)$ gives eventual persistent $J = \infty$ by §2's fixed-base result. For unbounded $d(m)$, $d(t(k)) = k$ and pointwise $J_{\mathcal{L}} = t(J_{\mathcal{D}})$ and $J_{\mathcal{L}} \le m \iff J_{\mathcal{D}} \le d(m)$ hold for all four tests. In (10), lower/upper bounds on $\liminf$/$\limsup$ follow immediately from $d(J_{\mathcal{L}}) = J_{\mathcal{D}}$, and attainment along sequences realizing $\theta_+ > 0$ via $N = \lfloor \log d(m)/(I+\eta)\rfloor$ and $\theta_- \ge 0$ via $N = \lceil \log d(m)/(I-\eta)\rceil$ (giving $+\infty$ when $\theta_- = 0$) is airtight. The alternating repeat/insert construction cleanly attains $\theta_- = 1/3, \theta_+ = 2/3$ and hence rates $3I/2$ and $3I$ (see Minor #3).
- **Adaptive negative control (§6):** For a.e. $x$, the natural-order prefix of length $M_N$ eventually has $\ge ma/3 > 2N$ instantaneous star failures at $\epsilon = 1/2$ for every $N \ge N_0(x)$. Placing one unused failing base and then the least unused integer $\ge 2$ at each stage yields a bijection onto $\mathbb{Z}_{\ge 2}$ with $J_{\rm S}(N, 1/2) \le 2N$ eventually, driving all four rates to $0$. Finite rearrangements of natural order likewise admit no common lower-bound onset.
- **Numerical-size conversions & handoffs (§§7–8):** Elementary Chebyshev prime proof ($v_p(\binom{2n}{n})\log p \le \log(2n)$ and $\binom{2n}{n} \ge 4^n/(2n+1) \implies p_j = O(j\log j)$, $\kappa = 1$), arithmetic progressions ($\kappa = 1$), $k$-th powers ($\kappa = k$), $X^{\theta+o(1)}$ and GF-678 dyadic counts ($\kappa = 1/\theta$), $a^j$ ($\log\log F/N \to I$), $2^{2^j}$ ($\log\log\log F/N \to I$; see Minor #2), erratic alternating list $b_{2j-1}=2^{2^j}, b_{2j}=2j+1$ (even vs. odd, strictly injective), reversed dense clusters $[A_j, 2A_j)$ ($A_{j+1} = 2^{A_j^2} > 2A_j$), and the deterministic shift example $b_j = \lceil j\log(j+1)\rceil + 1$ ($g'(x) = \log(x+1) + x/(x+1) > 1.19 > 1$ for $x \ge 1$) are all verified. Scope limitations and handoffs to Packages E and H are properly stated.

## 4. Isolated verifier replay and independent code audit

### 4.1 Static & file-integrity audit

All four files in `notes/phase95/Index/` are pure LF (0 CR bytes):

| File | Bytes | LF | CR | SHA-256 |
| --- | ---: | ---: | ---: | --- |
| `.gitattributes` | 19 | 1 | 0 | `d60f352d0db1404c70afb4bb8b2ca3fd1c610572aa40720e8a0b7baa7885418c` |
| `README.md` | 32219 | 333 | 0 | `d9d9ada4278827cc438c25d00ae98836b18c66a716b72788c62c33481479d40e` |
| `expected.txt` | 810 | 10 | 0 | `064a72135f8a20b0a5f67620ff0fb56800cd80c86f41923bc5a77c1165b826c9` |
| `verify.py` | 8777 | 230 | 0 | `21023392c1e1e0bc0e6e7ec1947dfb16e445c2c8f1fdd197ee1d5e053e3efaae` |

AST inspection of `notes/phase95/Index/verify.py` confirmed:
- `0` `assert` statements (all checks use `require(...)` raising `RuntimeError`, unaffected by `-O`).
- `0` `float` or `complex` literals, `0` calls to `float`/`complex`/`eval`/`exec`, `0` true-division (`/`) operators.
- Standard-library imports only: `bisect.{bisect_left, bisect_right}`, `itertools.product`, `math.comb`, `pathlib.Path`, `sys`.

### 4.2 Isolated replays and deliberate corruption tests

Each mode was executed in a fresh isolated scratch directory outside the repository containing only a copy of `verify.py` (then `expected.txt` / mutated copies for argument tests). Interpreter: CPython 3.13.13 on Windows.

| Command | Exit | stdout | stderr |
| --- | ---: | --- | --- |
| `python -I -B verify.py` | 0 | byte-identical to `expected.txt` (810 B, SHA-256 `064a7213...`) | empty |
| `python -I -B -O verify.py` | 0 | byte-identical to `expected.txt` (810 B, SHA-256 `064a7213...`) | empty |
| `python -I -B verify.py expected.txt` | 0 | byte-identical to `expected.txt` | empty |
| `python -I -B -O verify.py expected.txt` | 0 | byte-identical to `expected.txt` | empty |
| `python -I -B verify.py bad_final_lf_bang.txt` (final LF $\to$ `!`) | 1 | empty | `transcript mismatch` |
| `python -I -B -O verify.py bad_final_lf_bang.txt` | 1 | empty | `transcript mismatch` |
| `python -I -B verify.py bad_digit_flip.txt` (`19683` $\to$ `19684`) | 1 | empty | `transcript mismatch` |
| `python -I -B -O verify.py bad_digit_flip.txt` | 1 | empty | `transcript mismatch` |
| `python -I -B verify.py bad_extra_byte.txt` (trailing space) | 1 | empty | `transcript mismatch` |
| `python -I -B -O verify.py bad_extra_byte.txt` | 1 | empty | `transcript mismatch` |
| `python -I -B verify.py bad_cr_lf.txt` (LF $\to$ CRLF) | 1 | empty | `transcript mismatch` |
| `python -I -B -O verify.py bad_cr_lf.txt` | 1 | empty | `transcript mismatch` |

### 4.3 Independent recomputations (separate from `verify.py`)

- **Reverse-direction counterexample ($c = 10, j = 10, K = s = 1$):** Independently generated all $b = 10^{10} + \sum_{l=1}^9 d_l 10^l$ with $d_l \in \{-1, 0, 1\}$, verified all $19,683 = 3^9$ values lie in $[8888888890, 11111111110]$ ($> 10$), are pairwise distinct, satisfy $b^1 + \xi_{10}(\ell) = 0$ with valid digits in $\{-1,0,1\}$, and exceed $65 \cdot 11^2 = 7,865$.
- **All four scan cases:** Independently recomputed brute-force nonzero row-pair witnesses and pair classifications for Cases 1–3, obtaining `(332, 12, 4; 22, 6, 116; max=3)`, `(76, 4, 0; 14, 2, 48; max=2)`, and `(260, 8, 4; 16, 4, 80; max=2)`, and verified Case 4 analytically (`1060 = 2*530` exact, `0` interior, `2116 = 4*529` boundary, `530` exact pairs, `0` near-only, `280370 = 530^2 - 530` far, `max=1`). All numbers match `expected.txt` exactly.
- **Explicit witness and leakage controls:** Independently verified $16^3 = 8^4$, $11^3 - 6^4 = 35 < 36$, $17^2 - 2\cdot 12^2 = 1 < 10$, $11^3 - 11^2 - 10^3 - 2\cdot 10^2 = 10$, $6^0 - 100^0 = 0$ vs. $|6^2 - 100^2| \ge 6$, and the `Fraction` leakage arithmetic ($N(p+\epsilon) = 28 \le r(\tau-\sigma) = 899/32$, $k = 30$, exact tail $(1 + 31(D-1))/D^{31} \in (0, 4^{-32}]$; see Minor #1).

These finite checks certify only the finite instances evaluated and do not certify any infinite limit or Fourier-decay hypothesis. Cross-model review is not independent human peer review.
