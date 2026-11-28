# Algebraic Irrationals and Quadratic-Field Representation Search

Phase 27, Track D (`D1`–`D6`). Continues Phase 24 Track E ([`classical-constants-and-joint-numerators.md`](../phase24/classical-constants-and-joint-numerators.md), `GF-40`), Phase 25 Track D ([`digit-complexity-and-lp-witnesses.md`](../phase25/digit-complexity-and-lp-witnesses.md), `GF-44`), Phase 25 Track G ([`classical-constants-frontier.md`](../phase25/classical-constants-frontier.md), `GF-47`), Phase 26 Track B ([`arithmetic-hankel-determinants.md`](../phase26/arithmetic-hankel-determinants.md), `GF-50`), and the kernel-verified foundations [`CC-04`](../../docs/results.md#cc-04), [`CC-07`](../../docs/results.md#cc-07), [`CC-50`](../../docs/results.md#cc-50), [`NormalityChecker/GoldenOrbit.lean`](../../NormalityChecker/GoldenOrbit.lean), [`NormalityChecker/FourierTest.lean`](../../NormalityChecker/FourierTest.lean), and [`NormalityChecker/Dilation.lean`](../../NormalityChecker/Dilation.lean). Companion standard-library exact verification script: [`scripts/phase27_algebraic_quadratic.py`](../../scripts/phase27_algebraic_quadratic.py).

---

## 0. Definitions, notation, evidence labels and scope

**Radix and discrepancy notation.** Fix an integer radix $b \ge 2$ and $x \in \mathbb{R}$. Write $\{t\} = t - \lfloor t \rfloor \in [0, 1)$, $\|t\| = \min_{m \in \mathbb{Z}} |t - m| \in [0, 1/2]$, and $x = \lfloor x \rfloor + \sum_{n \ge 1} d_n b^{-n}$ ($d_n \in \{0, \dots, b - 1\}$, not ending in $(b - 1)^\infty$). Denote by $D_N(x; b)$ the extreme interval discrepancy of $(\{b^n x\})_{0 \le n < N}$, $D^+(x; b) = \limsup_N D_N(x; b)$, $D^-(x; b) = \liminf_N D_N(x; b)$, $D_\infty(x; b)$ when the limit exists, and $K_b = \{x \in \mathbb{R} : D_N(x; b) \to 1\}$. For $J \subseteq [0, 1)$, $K_J(x; N) = \#\{0 \le n < N : \{b^n x\} \in J\}$. Write $s_2(n)$ for the binary popcount (number of `1`-bits of $|n|$), $w_\pm(n)$ for the minimal signed binary (NAF; Reitwiesner 1960) weight of $n \in \mathbb{Z}$, $\sigma_B(x; N)$ for the minimal number of nonzero digits in positions $1 \le m \le N$ over all admissible signed base-$b$ expansions $x - \sum_{m \ge 1} a'_m b^{-m} \in \mathbb{Z}$ with $|a'_m| \le B$, and $\chi_N(x) = \#\{1 \le m < N : d_m \ne d_{m+1}\}$ for the number of adjacent binary/base-$b$ digit transitions (also written $\operatorname{nbdc}(N, x, b)$ in the Bugeaud–Evertse literature). For $p$ prime and $r \in \mathbb{Q}^\times$, $v_p(r) \in \mathbb{Z}$ is the $p$-adic valuation and $\operatorname{odd}(n) = |n|/2^{v_2(n)}$ for $n \in \mathbb{Z} \setminus \{0\}$.

**Evidence labels** (repository conventions, [`docs/research-objectives.md`](../../docs/research-objectives.md)):

- *Paper proof*: complete written proof in this note.
- *Finite certificate*: exact `int`/`Fraction` computation (`[exact]`) or outward-certified rational enclosure (`[encl]`) verified in [`scripts/phase27_algebraic_quadratic.py`](../../scripts/phase27_algebraic_quadratic.py) with zero floating-point operations (AST-audited).
- *External input*: published theorem cited without re-proof (tabulated in §7).
- *Repository input*: result proved and registered in an earlier phase (`CC-04`, `CC-07`, `CC-50`, `GF-03`, `GF-04`, `GF-18`, `GF-28`, `GF-40`, `GF-44`, `GF-47`, `GF-50`).
- *Finite measurement* (`[finite]` / `[float]`): isolated finite digit or orbit statistics; **bears on no asymptotic limit**.
- *Open*.

**Literature reading labels** (for §4 primary-source audit, matching `notes/phase25/historical-provenance-lambert.md`): `[R]` primary text read directly (here or in an earlier pinned repository audit); `[A]` abstract, publisher metadata, or arXiv record verified directly; `[S]` theorem stated via verified secondary source or search summary; `[M]` our own mathematical deduction or comparison.

**Review & benchmark policy.** **Cross-model review is not independent human peer review** and authorizes no benchmark status change. **Scope statement: nothing in this note proves normality, simple normality, simple nonnormality, disjunctivity, $D^+ < 1$, $D^- > 0$, or (non)membership in $K_b$ for $\sqrt{2}$, $\sqrt{3}$, $\sqrt{5}$, $\varphi$, $\sqrt[3]{2}$, $\rho$, $\sqrt{2} + \sqrt{3}$, or any constant in the permanent 50-constant benchmark roster `BC-01`…`BC-50` or family `BF-22`. No benchmark status changes, and no registry or benchmark TOML file is modified by this track.** Recommended bibliographic/metadata updates to `BC-01`…`BC-07` and `BF-22` are recorded in §4.2 for separate editorial review only.

---

## Summary of conclusions

| Track | Section | Headline Result | Evidence |
| --- | --- | --- | --- |
| **D1** | §1 | **Quadratic-field invariance taxonomy & Track H4 blueprint** (Thm 1.1, Prop 1.2): proves full base-$b$ normality, base-$b$ disjunctivity (via Baire category + $T_b$-invariance), and zero lower discrepancy ($D^-(x; b) = 0$, via subsequence orthogonal-shift dilation and measure-level Bessel inequality) are **field-level invariants** of all irrationals $a + c\sqrt{D} \in \mathbb{Q}(\sqrt{D})$ ($a, c \in \mathbb{Q}, c \ne 0$). Explicit certified counterexamples ($1/3, 1, 1/7, 10/21$; irrational $1/3 + \Lambda$; $E_2$ vs $E_2/3, E_2 + 1/3$) prove simple normality, $L$-normality, $D_\infty$, $D^+ < 1$, $K_b$, $\sigma_1$, $\chi_N$, and $\mathbb{Z}[1/2]$-integrality are **not** invariant. Six-family representative search across $\mathbb{Q}(\sqrt{2}), \mathbb{Q}(\sqrt{3}), \mathbb{Q}(\sqrt{5})$ plus unbuilt Lean 4 specification blueprint for Track H4 Priority #7. | Paper proof (Thm 1.1(1) Lean-supported); finite certificate (`70` exact checks) |
| **D2** | §2 | **Complete Pell-generated expansion survey & universal algebraic-series barrier** (Thms 2.1–2.4, Prop 2.2): exact Pell-binomial identity $q\sqrt{D} = p\sum_{n \ge 0}(-\varepsilon)^n\binom{2n}{n}/(4Dq^2)^n$ and companion Pell-Catalan identity $q\sqrt{D} = p(1 - 2\sum_{n \ge 1}\varepsilon^n C_{n-1}/(4p^2)^n)$ for every Pell solution $p^2 - Dq^2 = \varepsilon \in \{\pm 1\}$; elementary classification proving ONLY $(1,1), (3,2)$ ($D=2$ inverse) and $(2,1)$ ($D=3, 5$ Catalan) have pure power-of-2 bases (using $v_2(p_{2m+1})=1$ for $D=5$); quantitative barrier across ALL $(p_k, q_k)$ ($\rho_k = \frac{\log 4}{\log(4Dq_k^2)} \sim \frac{\log 2}{k\log\eta_D}$, quadratic displaced width $W_{U,B_k}(N) = \frac{\rho_k}{2} N^2 - O_k(N\log N)$, dynamic-$k(P)$ parameter trade-off $\ge P^{2/3}$ / `CC-50` collapse); Euler/Möbius optimal branch-point bound $R_w \le 1/2$ (unique up to $w \mapsto -w$) and self-contained 4-line **Fatou–Parseval barrier** proving $R < 1$ (hence $\limsup |c_n|^{1/n} > 1$) for **every** irrational algebraic power series $F(w) \in \mathbb{Z}[[w]]$ over $\mathbb{Q}(w)$. | Paper proof; finite certificate (`968` exact + `70` encl checks) |
| **D3** | §3 | **Arcsine positive-moment Hankel diagnosis, Chebyshev–Padé recovery & `GF-50` contrast** (Thms 3.1–3.4): verifies $m_n = \binom{2n}{n}/4^n = \frac{1}{\pi}\int_0^1 \frac{t^n}{\sqrt{t(1-t)}}\,dt$, Pell-shifted arcsine integrals, and PD tail matrix $K^{(\mathrm{arc})} \succ 0$; proves exact Chebyshev orthogonal polynomials $\pi_k(t) = 2^{-(2k-1)}T_k(2t-1)$ and closed-form Hankel determinants $\det H_r = 2^{-(2r-1)(r-1)}$, $\det H_r^{(1)} = 2^{-r(2r-1)}$, $\det(C_{i+j+1}/4^{i+j}) = 2^{-2r(r-1)}$; proves subdiagonal Padé approximants $Q_{r-1}(z)/P_r(z) = 2 U_{r-1}(2z-1)/T_r(2z-1)$ recover exact dual Pell convergents $D q_{2r}/p_{2r}$ with remainder $T_r(3)\sqrt{2} - 4 U_{r-1}(3) = \sqrt{2}(3-2\sqrt{2})^r$; diagnoses exact structural contrast with `GF-50` ($\ln 2$): $m_n$ is $p$-integral at **every odd prime $p$** ($v_p(\det H_r) = 0$), rational-function transforms yield at most finitely many denominator primes in $\mathbb{Q}(\alpha)$, and positive numerator divisibility or non-Pell multi-scale coupling is missing. | Paper proof; finite certificate (`472` exact checks) |
| **D4** | §4 | **Primary-source audit, benchmark flags, two-sided signed-digit sandwich & self-contained Kaneko-type bound** (Thms 4.1–4.3): primary-source audit (`[R]`/`[A]`/`[S]`/`[M]`) of BBCP (2004), Adamczewski–Bugeaud (2007), Bugeaud (2007, 2008, 2012), Bugeaud–Evertse (2008: $\operatorname{nbdc} \gg (\log N)^{3/2}(\log\log N)^{-1/2}$), Stephan (2026, unrefereed preprint: block complexity $1/11 \to 1/4$), Kaneko (2010, 2012, 2015–2022), and Vandehey (2018); flags exact omissions in `BC-01`…`BC-07` and `BF-22` (note only; zero TOML edits). Proves the **two-sided signed-digit discrepancy sandwich** $2|\sigma_1/N - 1/3| - 2/N \le D_N(x; 2) \le \max(2/3, 1 - (\sigma_1 - 1)/N)$ (yielding $1 - D_N(\xi; 2) \gg \frac{(\log N)^{3/2}}{N(\log\log N)^{1/2}}$ for every algebraic irrational $\xi$). Proves a **zero-external-input** Kaneko-type theorem via `GF-44` giving $\chi_N(\alpha) \ge \sigma_1(\alpha; N) \ge (1 - o(1))\sqrt{N}$ for $1/\sqrt{3}, 1/\sqrt{5}$ (unconditional *Paper proof*; provisional comparison against the constant $1/\sqrt{2}$ reported for Kaneko 2010/2012 in secondary sources `[A/S]`, unverified against the full primary journal texts), $(\sqrt{23/34} - o(1))\sqrt{N}$ for $\sqrt{2}/17$, $(\sqrt{2/3} - o(1))\sqrt{N}$ for $\sqrt{2}/3$, and $((3/2)^{1/3} - o(1))N^{1/3}$ for $1/\sqrt[3]{3}$, alongside the **Exact $p$-Adic Polynomial Forcing Criterion** proving why ALL SEVEN algebraic integers `BC-01`…`BC-07` fail polynomial signed-digit forcing. | Paper proof + external audit; finite certificate (`4,251` exact checks) |
| **D5** | §5 | **Exact remainder dynamical system $E_{N+1} = 4E_N - d_{N+1}(4A_N + d_{N+1})$** (Thms 5.1–5.3): exact bit rule $d_{N+1} = 1 \iff E_N > A_N$, $k$-step block identity, exact shadowing $\xi_N = E_N/(2A_N) = \theta_N + \theta_N^2/(2A_N)$ with integrality-protected threshold $\xi_N > 1/2 \iff \theta_N > 1/2$ and exact perturbed doubling map; exact $2$-adic valuation law $v_2(E_N) = 2 z_N$ and $\operatorname{odd}(E_N) \equiv 7 \pmod 8$ ($N$ after first `1` at $n \ge 2$); exact quadratic-reciprocity law $\left(\frac{D}{p}\right) = +1$ for all odd $p \mid E_N, p \nmid D$ (odd count of $p \equiv 7 \pmod 8$ for $D=2$; $v_p(E_N) \in \{0,1\}$ for odd $p \mid D$ squarefree); Ramanujan–Nagell exact floor $E_N(\sqrt{2}) \ge 7$ attained ONLY at $N \in \{2, 3, 7\}$; **Local-Law Universality Barrier** proving the recurrence, $2$-adic, mod-$8$, QR, and split-prime parabola laws of Thm 5.2(1)–(3) hold for **every** binary sequence (normal or in $K_2$), isolating the Archimedean sandwich $1 \le E_N \le 2A_N$. | Paper proof (+ Nagell 1948, Ridout 1957 external for finiteness/growth of $E_N$); finite certificate (`29,342` exact checks) |
| **D6** | §6 | **Pell–Ostrowski criterion for $\sqrt{2}$ & universal base-$b$ Ostrowski criterion** (Thms 6.1–6.2): proves the exact Pell–Ostrowski nearest-integer sandwich $\delta^{-(k+1)} < \|M\sqrt{2}\| < \delta^{-(k-1)}$ ($\delta = 1 + \sqrt{2}$, with disjoint sub-bands at $\sqrt{2}\delta^{-k}$ for $c_k = 1$ vs $2$), exact floor formula $\lfloor M\sqrt{2}\rfloor = \sum c_j H_{j-1} - \mathbf{1}_{k_{\mathrm{Pell}}\text{ even}}$, exact binary digit parity formula $d_{n+1}(\sqrt{2}) \equiv (\sum c_j(2^{n+1}) + \mathbf{1}_{k_{\mathrm{Pell}}(2^{n+1})\text{ even}}) \pmod 2$, and exact criterion $D^+(\sqrt{2}; 2) < 1 \iff \liminf \frac{1}{N}\#\{n < N : k_{\mathrm{Pell}}(2^n) \le K\} > 0$ (smallest sandwich-implied transition cutoff $K_{\min} = 2$ in 1-based Pell indexing, equivalent to 0-based Ostrowski $K_{\min}(\sqrt{2}) = 1$). Generalizes to a **Universal Ostrowski Sandwich** $|\theta_{k_\alpha(M)+1}| < \|M\alpha\| < |\theta_{k_\alpha(M)-1}|$, exact floor formula, and exact discrepancy criterion for **every** irrational $\alpha$ (including every $\sqrt{D}$, strengthening `CC-07` for $\varphi$ to strict inequalities) in **every** integer base $b \ge 2$ via the $b - 1$ fixed-point translates $\alpha - j/(b-1)$. Unbuilt Lean 4 specification blueprint provided. | Paper proof; finite certificate (`22,028` exact checks) |

---

## 1. D1: Quadratic-Field Normality Equivalence, Invariance Taxonomy & Representative Search

### 1.1 Exact rational-affine invariance theorems

**Theorem 1.1 (Rational-affine invariance of normality, disjunctivity, and $D^- = 0$; Paper proof; Part (1) Lean-supported via `normal_mul_int_iff` and `normal_add_rat_iff`).** Fix an integer radix $b \ge 2$, a real number $x \in \mathbb{R}$, and rationals $a, c \in \mathbb{Q}$ with $c \ne 0$. Set $y = a + c x$. Then:

1. *(Full normality — Wall 1949; matches `NormalityChecker.FourierTest` & `RationalWeights`)*
   ```math
   \operatorname{NormalIn}(b, y) \iff \operatorname{NormalIn}(b, x).
   ```
   In particular, for every nonsquare integer $D \in \mathbb{Z}_{>0}$, base-$b$ normality is a **field-level invariant** of all irrational elements of $\mathbb{Q}(\sqrt{D})$: $\operatorname{NormalIn}(b, a + c\sqrt{D}) \iff \operatorname{NormalIn}(b, \sqrt{D})$ for all $a, c \in \mathbb{Q}$ with $c \ne 0$.
2. *(Zero lower discrepancy $D^- = 0$)* For every strictly increasing subsequence $(N_j)_{j \ge 1}$ of positive integers,
   ```math
   \lim_{j \to \infty} D_{N_j}(y; b) = 0 \iff \lim_{j \to \infty} D_{N_j}(x; b) = 0.
   ```
   Consequently $D^-(y; b) = 0 \iff D^-(x; b) = 0$ (equivalently $D^-(y; b) > 0 \iff D^-(x; b) > 0$).
3. *(Disjunctivity)* $y$ is base-$b$ disjunctive if and only if $x$ is base-$b$ disjunctive.

*Proof.* Write $c = p/q$ with $p \in \mathbb{Z} \setminus \{0\}$ and $q \in \mathbb{Z}_{>0}$, and $a = r/s$ with $r \in \mathbb{Z}$ and $s \in \mathbb{Z}_{>0}$.

*(1) and (2).* We prove the stronger subsequence statement (2) (from which (1) follows by taking $N_j = j$). By Weyl's criterion, $D_{N_j}(z; b) \to 0$ if and only if $S_{N_j}(h; z) := \frac{1}{N_j}\sum_{n=0}^{N_j - 1} e(h b^n z) \to 0$ for every integer $h \ne 0$.

- *Step A (Nonzero integer scaling $z \mapsto k z$, $k \in \mathbb{Z} \setminus \{0\}$):* If $D_{N_j}(z; b) \to 0$, then for every $h \ne 0$ we have $h k \ne 0$ and $S_{N_j}(h; k z) = S_{N_j}(h k; z) \to 0$, so $D_{N_j}(k z; b) \to 0$. Conversely, suppose $D_{N_j}(k z; b) \to 0$, and put $M := |k| \ge 1$ (since $S_{N_j}(h; -k z) = \overline{S_{N_j}(h; k z)}$, we also have $D_{N_j}(M z; b) \to 0$). Fix $h \ne 0$ and set $f(n) = e(h b^n z)$ ($|f(n)| = 1$). Because $\mathbb{Z}/M\mathbb{Z}$ is finite, the map $t \mapsto b^t \bmod M$ has an infinite fiber; for any integer $K \ge 1$, pick $K$ distinct exponents $S = \{t_1, \dots, t_K\} \subset \mathbb{N}$ all sharing the same residue $b^{t_i} \bmod M$. For every distinct $u, v \in S$, write $b^u - b^v = w M$ with $w \in \mathbb{Z} \setminus \{0\}$. Then
  ```math
  \frac{1}{N_j} \sum_{n=0}^{N_j - 1} f(n + u)\,\overline{f(n + v)} = \frac{1}{N_j} \sum_{n=0}^{N_j - 1} e\bigl(h w M b^n z\bigr) = S_{N_j}(h w; M z) \longrightarrow 0 \quad (j \to \infty).
  ```
  Setting $G(n) = \sum_{u \in S} f(n + u)$, we have $\frac{1}{N_j}\sum_{n < N_j} |G(n)|^2 = K + \sum_{u \ne v} \frac{1}{N_j}\sum_{n < N_j} f(n+u)\overline{f(n+v)} \to K$, while $\frac{1}{N_j}\sum_{n < N_j} G(n) - K\, S_{N_j}(h; z) = O_{S}(1/N_j) \to 0$. By Cauchy–Schwarz, $\limsup_{j \to \infty} |S_{N_j}(h; z)| \le \frac{1}{K}\limsup_{j \to \infty}\bigl(\frac{1}{N_j}\sum_{n < N_j}|G(n)|^2\bigr)^{1/2} = K^{-1/2}$. Letting $K \to \infty$ gives $S_{N_j}(h; z) \to 0$ for every $h \ne 0$, hence $D_{N_j}(z; b) \to 0$. (This is the subsequence form of `NormalityChecker.normal_of_dilated_fourier` in [`NormalityChecker/Dilation.lean`](../../NormalityChecker/Dilation.lean).)
- *Step B (Rational scaling and translation):* Applying Step A to $z = c x$ with $k = q$ and to $z = x$ with $k = p$ gives $D_{N_j}(c x; b) \to 0 \iff D_{N_j}(p x; b) \to 0 \iff D_{N_j}(x; b) \to 0$. Applying Step A with $k = s$ to $y = a + c x$ and $c x$ gives $s y = r + s c x \equiv s c x \pmod 1$ at every shift $b^n$, so $\{b^n s y\} = \{b^n s c x\}$ identically and $D_{N_j}(y; b) \to 0 \iff D_{N_j}(s y; b) \to 0 \iff D_{N_j}(s c x; b) \to 0 \iff D_{N_j}(x; b) \to 0$.

*(3) Disjunctivity.* On the compact circle $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with $T_b(t) = b t \bmod 1$, let $K(z) := \overline{\{\{b^n z\} : n \ge 0\}} \subseteq \mathbb{T}$; then $T_b(K(z)) \subseteq K(z)$ and $z$ is base-$b$ disjunctive iff $K(z) = \mathbb{T}$. For any $k \in \mathbb{Z} \setminus \{0\}$, the multiplication map $\mu_k(t) = k t \bmod 1$ is continuous and surjective on compact $\mathbb{T}$ and commutes with $T_b$, so $K(k z) = \mu_k(K(z))$. If $K(z) = \mathbb{T}$, then $K(k z) = \mu_k(\mathbb{T}) = \mathbb{T}$. Conversely, if $K(k z) = \mathbb{T}$, then $\mu_k^{-1}(K(k z)) = \mathbb{T}$, while $\mu_k^{-1}(\mu_k(K(z))) = \bigcup_{j=0}^{|k|-1} \bigl(K(z) + j/|k|\bigr)$. Thus $\mathbb{T}$ is a finite union of closed translates of $K(z)$. By the Baire Category Theorem, $K(z)$ cannot be nowhere dense, so $K(z)$ contains a nonempty open interval $I \subset \mathbb{T}$. Choosing $m \ge 1$ with $b^m |I| \ge 1$ and using $T_b$-invariance yields $\mathbb{T} = T_b^m(I) \subseteq K(z)$, so $K(z) = \mathbb{T}$. Chaining $q$, $p$, and $s$ exactly as in Step B proves $K(a + c x) = \mathbb{T} \iff K(x) = \mathbb{T}$. $\square$

**Remark 1.1a (Measure-level Bessel confirmation of $D^-(x/q; b) = 0$ invariance).** A one-paragraph Hilbert-space reformulation of Step A directly confirms that division by any nonzero rational $q \in \mathbb{Q}^\times$ (in particular any integer $q \in \mathbb{Z}_{>0}$, regardless of $\gcd(b, q)$) preserves $D^- = 0$. Write $q = r_1/r_2$ ($r_1 \in \mathbb{Z} \setminus \{0\}, r_2 \in \mathbb{Z}_{>0}$); multiplying by $r_2$ and handling the sign leaves $y = x / m$ with $m = |r_1| \ge 1$. Suppose $D_{N_j}(x; b) \to 0$ and let $\nu$ be any weak limit on $\mathbb{T}$ of the empirical measures $\mu_{N_j}(y) = \frac{1}{N_j}\sum_{n < N_j}\delta_{\{b^n y\}}$ along a further subsequence. Then: (i) $\nu$ is $T_b$-invariant (since $(T_b)_*\mu_{N_j}(y) - \mu_{N_j}(y) = O(1/N_j)$ in total variation), and (ii) $(\times m)_*\nu = \lambda$ (Lebesgue measure on $\mathbb{T}$), so $\hat{\nu}(m h') = 0$ for every integer $h' \ne 0$. Fix $h \in \mathbb{Z} \setminus \{0\}$ and any integer $K \ge 1$. By pigeonhole on $\mathbb{Z}/m\mathbb{Z}$, pick $K$ distinct exponents $u_1, \dots, u_K \in \mathbb{N}$ sharing a common residue $b^{u_i} \bmod m$. Then the characters $g_i(t) := e(h b^{u_i} t)$ satisfy $\langle g_i, g_j \rangle_{L^2(\nu)} = \hat{\nu}(h(b^{u_i} - b^{u_j})) = 0$ for $i \ne j$ (since $m \mid b^{u_i} - b^{u_j} \ne 0$), so $\{g_1, \dots, g_K\}$ is orthonormal in $L^2(\nu)$, while $T_b$-invariance gives $\langle g_i, 1 \rangle_{L^2(\nu)} = \hat{\nu}(h b^{u_i}) = \hat{\nu}(h)$. Bessel's inequality yields $K|\hat{\nu}(h)|^2 \le \|1\|_{L^2(\nu)}^2 = 1$; letting $K \to \infty$ forces $\hat{\nu}(h) = 0$ for every $h \ne 0$, hence $\nu = \lambda$ and $D_{N_j}(y; b) \to 0$. In particular, an orbit of $x/3$ cannot remain trapped in $[0, 1/3)$ along $N_j$ when $D_{N_j}(x; 2) \to 0$: the sole $T_2$-invariant probability measure supported in $[0, 1/3]$ is $\delta_0$ (every $t \in (0, 1/3]$ eventually exits under doubling), yet $(\times 3)_*\delta_0 = \delta_0 \ne \lambda$.

### 1.2 Explicit counterexamples: non-invariance of simple normality, discrepancy, and signed-digit complexity

**Proposition 1.2 (Non-invariance under rational-affine maps; Paper proof; Finite certificate).** None of simple normality, $L$-normality, exact discrepancy $D_\infty$, $D^+ < 1$, membership in $K_b$, signed-digit complexity $\sigma_1$, or digit-transition count $\chi_N$ is preserved under $x \mapsto a + c x$ ($a, c \in \mathbb{Q}, c \ne 0$):

1. *(Exact rational base-2 witnesses; `[exact]`)* Take $x = \frac{1}{3} = 0.\overline{01}_2$. Its doubling orbit is $\{1/3, 2/3\}$, so $x$ is **base-2 simply normal** ($f_1(x; 2) = 1/2$) with exact discrepancy $D_\infty(x; 2) = \frac{2}{3}$. Yet:
   - Multiplying by $c = 3$: $3 x = 1$ has orbit $\{0\}$, $f_1(3x; 2) = 0$ (**not** simply normal), and $D_\infty(3x; 2) = 1$ ($3x \in K_2$).
   - Adding $a = \frac{1}{7}$: $x + \frac{1}{7} = \frac{10}{21} = 0.\overline{011110}_2$ has orbit $\{5, 10, 13, 17, 19, 20\}/21$ (period $6$), $f_1(10/21; 2) = \frac{2}{3} \ne \frac{1}{2}$ (**not** simply normal), and $D_\infty(10/21; 2) = \frac{5}{14} \ne \frac{2}{3}$.
   - Similarly $y = \frac{1}{7} = 0.\overline{001}_2$ has $f_1(y; 2) = \frac{1}{3}$ and $D_\infty(y; 2) = \frac{4}{7}$, whereas $y + \frac{4}{21} = \frac{1}{3}$ is simply normal with $D_\infty = \frac{2}{3}$.
2. *(Explicit irrational base-2 witnesses)* Let $\Lambda = \sum_{k \ge 1} 2^{-2^k} = \Phi_{\mathrm{KF}} - \frac{1}{2} \in K_2$, where $\Phi_{\mathrm{KF}} = \sum_{k \ge 0} 2^{-2^k}$ is the Kempner–Fredholm transcendental number (`BC-45`, `BF-21`; subtracting the dyadic rational $1/2$ preserves $K_2$-membership and zero `1`-bit density), and set $x = \frac{1}{3} + \Lambda$ (irrational). Because $\Lambda \in K_2$ with $f_1(\Lambda; 2) = 0$ and the isolated carries from adding $2^{-2^k}$ to $0.\overline{01}_2$ affect $O(1)$ bits per summand (total $O(\log N)$ bits up to $N$), $x$ is **base-2 simply normal** ($f_1(x; 2) = \frac{1}{2}$) with $D_\infty(x; 2) = \frac{2}{3} < 1$ ($x \notin K_2$). Yet $3x = 1 + 3\Lambda$ and $x + \frac{2}{3} = 1 + \Lambda$ both lie in $K_2$ ($D_\infty = 1$) with $f_1 = 0$ (**not** simply normal).
3. *(Repository Euler-product witnesses — `GF-03`, `GF-04`, `GF-05`, `GF-16`)* Euler's product $E_2 = \prod_{k \ge 1}(1 - 2^{-k})$ (`BC-27`) lies in $K_2$ with $D_\infty(E_2; 2) = 1$, yet $E_2 / 3$ has $D_\infty(E_2 / 3; 2) = \frac{1}{2} < 1$ (`GF-04`) and $E_2 + \frac{1}{3}$ has $D_\infty(E_2 + \frac{1}{3}; 2) = \frac{2}{3} < 1$ (since `GF-03` establishes that $E_b \in K_b$ preserves every input's discrepancy, using the general sharp-translation identity of `GF-05`).
4. *(Non-invariance of $\sigma_1$ and $\chi_N$)* On $x = \Lambda = \sum_{k \ge 1} 2^{-2^k}$, both $\sigma_1(\Lambda; N) = O(\log N)$ and $\chi_N(\Lambda) = O(\log N)$, whereas on $\Lambda + \frac{1}{3}$ we have $\sigma_1(\Lambda + \frac{1}{3}; N) = \frac{1}{2} N + O(\log N)$ and $\chi_N(\Lambda + \frac{1}{3}) = N + O(\log N)$ (since adding sparse $2^{-2^k}$ disturbs at most $O(\log N)$ bits of $0.\overline{01}_2$, which has $\chi_N(1/3) = N - 1$ and $K_{I_2}(1/3; N) = \lceil N/2 \rceil$). (Separately, on $\mathbb{Q}(\sqrt{2})$, §4.3 exhibits a contrast of *provable bounds* rather than of known true values: $\sqrt{2}/3$ and $\sqrt{2} + 1/3$ satisfy $\chi_N \ge \sigma_1 \gg \sqrt{N}$ via polynomial signed-digit forcing, whereas $\sqrt{2}$ fails that forcing criterion at every odd prime by Theorem 4.3.) $\square$

### 1.3 Complete invariance taxonomy and six-family representative search

Table 1.1 classifies every major arithmetic and distributional property under $y = a + c\sqrt{D}$ ($a, c \in \mathbb{Q}, c \ne 0$).

| Property / Invariant | Invariant under $y = a + c\sqrt{D}$? | Status / Mechanism |
| --- | --- | --- |
| Full base-$b$ normality ($D_N \to 0$) | **YES** | Theorem 1.1(1) (Wall 1949; Lean-supported via `normal_mul_int_iff` + `normal_add_rat_iff`) |
| Base-$b$ disjunctivity (dense orbit) | **YES** | Theorem 1.1(3) (Baire category + $T_b$-invariance) |
| Zero lower discrepancy ($D^-(y; b) = 0$) | **YES** | Theorem 1.1(2) & Remark 1.1a (subsequence orthogonal-shift dilation / Bessel) |
| Irrationality exponent $\mu(y) = 2$ & bounded partial quotients | **YES** | $\mathrm{PGL}_2(\mathbb{Q})$ invariance of quadratic continued fractions |
| Simple normality & $L$-normality | **NO** | Prop. 1.2(1)–(2): $1/3 + \Lambda$ ($f_1 = 1/2$) vs $3(1/3 + \Lambda)$ ($f_1 = 0$) |
| Exact discrepancy $D_\infty$, $D^+ < 1$, $K_b$-membership | **NO** | Prop. 1.2(2)–(3): $E_2 \in K_2$ ($D_\infty = 1$) vs $E_2/3$ ($D_\infty = 1/2$) |
| Positive lower discrepancy value $D^-(y; b) > 0$ | **Qualitative YES; value NO** | $D^- > 0$ invariant by Thm 1.1(2); numerical value changes ($1 \to 1/2$) |
| Signed-digit complexity $\sigma_1$ & transitions $\chi_N$ | **NO** | Prop. 1.2(4): $\Lambda$ ($\sigma_1, \chi_N = O(\log N)$) vs $\Lambda + 1/3$ ($\sigma_1 \sim N/2$, $\chi_N \sim N$) |
| $\mathbb{Z}[1/2]$-integrality & Kaneko $p$-adic forcing | **NO** | Thm 4.3: $\sqrt{2}$ ($A_2 = 1$, fails) vs $\sqrt{2}/3$ ($9X^2 - 2$, passes at $p = 3$) |

**Six-family representative search in $\mathbb{Q}(\sqrt{2}), \mathbb{Q}(\sqrt{3}), \mathbb{Q}(\sqrt{5})$.** Across all irrational elements $y = a + c\sqrt{D}$, we searched six structural representation families for radix-compatible handles:

1. *Continued fractions & Pell fundamental units:* $\sqrt{2} = [1; \overline{2}]$ ($\varepsilon_2 = 1 + \sqrt{2}$, $N(\varepsilon_2) = -1$), $\sqrt{3} = [1; \overline{1, 2}]$ ($\varepsilon_3 = 2 + \sqrt{3}$, $N(\varepsilon_3) = +1$), $\sqrt{5} = [2; \overline{4}]$ and $\varphi = \frac{1+\sqrt{5}}{2} = [1; \overline{1}]$ ($\varepsilon_5 = \varphi$, $N(\varepsilon_5) = -1$). Every representative has eventually periodic CF and $\mu = 2$, hitting `GF-28`'s badly-approximable $K_2$ barrier and `CC-50`'s window–denominator barrier.
2. *Binomial / hypergeometric Pell series:* $(1 \mp 4x)^{-1/2} = \sum \binom{2n}{n}(\pm x)^n$ and $(1 \mp 4x)^{1/2} = 1 \mp 2\sum C_{n-1}(\pm x)^n$ — exhaustively analyzed in §2 (D2); every representative hits the Fatou–Parseval $R < 1$ exponential-carry wall.
3. *Algebraic generating functions:* Every irrational generating function $F(w) \in \mathbb{Z}[[w]]$ that is **algebraic over $\mathbb{Q}(w)$** (such as central binomial, Catalan, Motzkin, Delannoy, or Schröder series) satisfies $R < 1$ strictly by Theorem 2.4(2), forcing exponential coefficient growth along infinitely many indices ($\limsup_{n \to \infty} |c_n|^{1/n} = 1/R > 1$; for the explicit Pell series, Theorem 2.3 further establishes quadratic displaced width). By contrast, any bounded-integer digit series $\sum d_n w^n \in \mathbb{Z}[[w]]$ of an irrational algebraic number has $R = 1$ and is necessarily transcendental over $\mathbb{Q}(w)$.
4. *Positive-moment (Stieltjes/Markov) integrals:* Arcsine measure $\frac{dt}{\pi\sqrt{t(1-t)}}$ and Chebyshev-II Catalan measure $\frac{2}{\pi}\sqrt{t(1-t)}\,dt$ — exhaustively analyzed in §3 (D3); all moments are $p$-integral for every odd prime $p$, blocking `GF-50`-type prime-centered poles.
5. *Radix-compatible functional equations / dynamical systems:* Newton–Heron iteration $x_{k+1} = \frac{1}{2}(x_k + D/x_k)$ extracts the doubly-exponential Pell subsequence $p_{2^k}/q_{2^k}$ (still blocked by `CC-50`); Mahler/automatic equations cannot represent irrational algebraic numbers (Adamczewski–Bugeaud 2007); the exact binary remainder system $E_{N+1} = 4E_N - d_{N+1}(4A_N + d_{N+1})$ (§5, D5) and Ostrowski/Pell finite-state readout (§6, D6) are the two genuinely exact radix-coupled representations, each pinpointing an exact equivalent open problem.
6. *Non-$\mathbb{Z}[1/2]$-integral field representatives:* Shifting or dividing by an odd integer — e.g. $\sqrt{2}/3, \sqrt{2}/17, \sqrt{2}+1/3 \in \mathbb{Q}(\sqrt{2})$; $1/\sqrt{3}, \sqrt{3}+1/3 \in \mathbb{Q}(\sqrt{3})$; $1/\sqrt{5}, \varphi/3, \varphi+1/3 \in \mathbb{Q}(\sqrt{5})$ — breaks $\mathbb{Z}[1/2]$-integrality while preserving normality equivalence, activating Theorem 4.2's unconditional $\Omega(\sqrt{N})$ signed-digit and transition lower bounds (while remaining density zero, $O(N^{-1/2}) \to 0$).

### 1.4 Unbuilt Lean 4 specification blueprint for Track H4 Priority #7

[`NormalityChecker/FourierTest.lean`](../../NormalityChecker/FourierTest.lean) already exports `normal_mul_nat_iff` and `normal_add_rat_iff`, and [`NormalityChecker/RationalWeights.lean`](../../NormalityChecker/RationalWeights.lean) exports `normal_mul_int_iff`. The following **unbuilt specification blueprint** (not yet compiled with `lake build`; formatted for the repository's Lean 4 `module` / `public import` / `@[expose] public section` convention) shows how `GoldenOrbit.golden_normal_equivalences` extends to general rational-affine and quadratic-field invariance in ~30 lines with zero new axioms:

```lean
module

public import NormalityChecker.FourierTest
public import NormalityChecker.RationalWeights

-- Unbuilt specification blueprint for Track H4 Priority #7 (not yet run through `lake build`).
@[expose] public section
namespace NormalityChecker

/-- Multiplication by any nonzero rational preserves and reflects normality in every base b ≥ 2. -/
theorem normal_mul_rat_iff {b : ℕ} (hb : 2 ≤ b) {c : ℚ} (hc : c ≠ 0) (x : ℝ) :
    NormalIn b ((c : ℝ) * x) ↔ NormalIn b x := by
  have hden : 0 < c.den := c.pos
  have hnum : c.num ≠ 0 := Rat.num_ne_zero.mpr hc
  rw [← normal_mul_nat_iff hb hden ((c : ℝ) * x)]
  have hmul : (c.den : ℝ) * ((c : ℝ) * x) = (c.num : ℝ) * x := by
    rw [← mul_assoc, Rat.cast_def]; field_simp
  rw [hmul, normal_mul_int_iff hb hnum x]

/-- Rational-affine invariance of normality (Wall 1949) in every integer radix b ≥ 2. -/
theorem normal_affine_rat_iff {b : ℕ} (hb : 2 ≤ b) {c : ℚ} (hc : c ≠ 0) (a : ℚ) (x : ℝ) :
    NormalIn b ((a : ℝ) + (c : ℝ) * x) ↔ NormalIn b x := by
  rw [add_comm, normal_add_rat_iff hb ((c : ℝ) * x) a, normal_mul_rat_iff hb hc x]

/-- Field-level normality equivalence for Q(√D) in every integer radix b ≥ 2. -/
theorem quadratic_field_normal_iff {b D : ℕ} (hb : 2 ≤ b) {c : ℚ} (hc : c ≠ 0) (a : ℚ) :
    NormalIn b ((a : ℝ) + (c : ℝ) * Real.sqrt D) ↔ NormalIn b (Real.sqrt D) :=
  normal_affine_rat_iff hb hc a (Real.sqrt D)

/-- Any two irrational elements of Q(√D) are simultaneously base-b normal or nonnormal. -/
theorem quadratic_field_all_irrationals_equiv {b D : ℕ} (hb : 2 ≤ b)
    {c₁ c₂ : ℚ} (hc₁ : c₁ ≠ 0) (hc₂ : c₂ ≠ 0) (a₁ a₂ : ℚ) :
    NormalIn b ((a₁ : ℝ) + (c₁ : ℝ) * Real.sqrt D) ↔
      NormalIn b ((a₂ : ℝ) + (c₂ : ℝ) * Real.sqrt D) :=
  (quadratic_field_normal_iff hb hc₁ a₁).trans (quadratic_field_normal_iff hb hc₂ a₂).symm

end NormalityChecker
```

---

## 2. D2: Complete Pell-Generated Expansion Survey and Universal Carry Barrier

### 2.1 Exact Pell-binomial and Pell-Catalan series

**Theorem 2.1 (Pell-generated expansions; Paper proof; Finite certificate).** Let $D \in \mathbb{Z}_{>0}$ be nonsquare and let $(p, q) \in \mathbb{Z}_{>0}^2$ satisfy the Pell equation $p^2 - D q^2 = \varepsilon \in \{-1, +1\}$.

1. *(Pell-binomial series — valid for EVERY Pell solution)* Since $D q^2 \ge 2$, we have $|\varepsilon / (D q^2)| \le \frac{1}{2} < 1$, and
   ```math
   q\sqrt{D} = p \left(1 + \frac{\varepsilon}{D q^2}\right)^{-1/2} = p \sum_{n=0}^{\infty} (-\varepsilon)^n \frac{\binom{2n}{n}}{(4 D q^2)^n}.
   ```
2. *(Companion Pell-Catalan series — valid for every Pell solution with $p \ge 2$)* Since $p^2 \ge 4$, we have $|\varepsilon / p^2| \le \frac{1}{4} < 1$, and with Catalan numbers $C_m = \frac{1}{m+1}\binom{2m}{m}$,
   ```math
   q\sqrt{D} = p \left(1 - \frac{\varepsilon}{p^2}\right)^{1/2} = p\left(1 - 2 \sum_{n=1}^{\infty} \varepsilon^n \frac{C_{n-1}}{(4 p^2)^n}\right).
   ```

*Proof.* (1) $p^2 = D q^2 + \varepsilon = D q^2 (1 + \varepsilon/(Dq^2))$ with both sides positive gives $q\sqrt{D} = p(1 + \varepsilon/(Dq^2))^{-1/2}$. Expanding by Newton's binomial series $(1 + u)^{-1/2} = \sum_{n \ge 0} \binom{-1/2}{n} u^n$ (convergent for $|u| < 1$) and substituting $\binom{-1/2}{n} = (-1)^n 4^{-n} \binom{2n}{n}$ at $u = \varepsilon/(Dq^2)$ gives the identity. (2) $D q^2 = p^2 - \varepsilon = p^2 (1 - \varepsilon/p^2)$, and $\binom{1/2}{n} = (-1)^{n-1} \cdot 2 \cdot 4^{-n} C_{n-1}$ for $n \ge 1$, so $(1 - u)^{1/2} = 1 - 2\sum_{n \ge 1} C_{n-1} (u/4)^n$ at $u = \varepsilon/p^2$. $\square$

Examples verified to $>50$ bits by exact rational enclosures (`[encl]`, zero floats) in [`scripts/phase27_algebraic_quadratic.py`](../../scripts/phase27_algebraic_quadratic.py):
- $D = 2$: $(1, 1, -1) \implies \sqrt{2} = \sum \binom{2n}{n} 8^{-n}$; $(3, 2, +1) \implies 2\sqrt{2} = 3\sum (-1)^n \binom{2n}{n} 32^{-n}$; $(7, 5, -1) \implies 5\sqrt{2} = 7\sum \binom{2n}{n} 200^{-n}$; $(17, 12, +1) \implies 12\sqrt{2} = 17\sum (-1)^n \binom{2n}{n} 1152^{-n}$.
- $D = 3$: $(2, 1, +1) \implies \sqrt{3} = 2\sum (-1)^n \binom{2n}{n} 12^{-n} = 2 - \sum_{n \ge 1} C_{n-1} 2^{-(4n-2)}$; $(7, 4, +1) \implies 4\sqrt{3} = 7\sum (-1)^n \binom{2n}{n} 192^{-n}$.
- $D = 5$: $(2, 1, -1) \implies \sqrt{5} = 2\sum \binom{2n}{n} 20^{-n} = 2 + \sum_{n \ge 1} (-1)^{n-1} C_{n-1} 2^{-(4n-2)}$ (hence $\varphi = \frac{3}{2} + \sum_{n \ge 1}(-1)^{n-1} C_{n-1} 2^{-(4n-1)}$); $(9, 4, +1) \implies 4\sqrt{5} = 9\sum (-1)^n \binom{2n}{n} 320^{-n}$.

**Proposition 2.2 (Complete elementary classification of pure power-of-2 Pell bases for $D \in \{2, 3, 5\}$; Paper proof; Finite certificate).** Across ALL infinitely many positive Pell solutions $p^2 - D q^2 = \pm 1$ for $D \in \{2, 3, 5\}$:

1. In the Pell-binomial form (base $4 D q^2$), pure power-of-2 bases occur **exclusively** for $D = 2$ at $(p, q) = (1, 1)$ (base $8 = 2^3$) and $(p, q) = (3, 2)$ (base $32 = 2^5$). None exist for $D \in \{3, 5\}$.
2. In the Pell-Catalan form (base $4 p^2$, $p \ge 2$), pure power-of-2 bases occur **exclusively** at $(p, q) = (2, 1)$ for $D = 3$ and $D = 5$ (base $16 = 2^4$), and **never** for $D = 2$.

*Proof.* (1) $4 D q^2 = 2^s$ requires $D = 2$ and $q = 2^j$ ($j \ge 0$). If $p^2 - 2^{2j+1} = -1$, then $j \ge 1$ gives $p^2 \equiv -1 \pmod 8$ (impossible), leaving $j = 0$, $(1, 1)$. If $p^2 - 2^{2j+1} = +1$, then $(p-1)(p+1) = 2^{2j+1}$ with $\gcd(p-1, p+1) = 2$, forcing $p - 1 = 2, p + 1 = 4$, i.e. $(3, 2)$.

(2) $4 p^2 = 2^s$ with $p \ge 2$ requires $p = 2^j$ ($j \ge 1$).
- For $D = 2$: $2^{2j} - 2 q^2 = \pm 1$ is even on the left and odd on the right, impossible.
- For $D = 3$: $4^j - 3 q^2 = -1$ gives $3 q^2 = 4^j + 1 \equiv 2 \pmod 3$, impossible. For $4^j - 3 q^2 = +1$, $(2^j - 1)(2^j + 1) = 3 q^2$ with coprime odd factors: either $2^j - 1 = y^2$ (giving $y^2 \equiv -1 \pmod 4$ for $j \ge 2$, impossible; $j = 1$ gives $(2, 1)$) or $2^j + 1 = y^2$ (giving $2^j = (y-1)(y+1)$, so $y = 3, j = 3$, and $2^3 - 1 = 7 \ne 3 x^2$, impossible).
- For $D = 5$: the Pell solutions $(p_k, q_k)$ satisfy $p_1 = 2, p_2 = 9, p_{k+2} = 4 p_{k+1} + p_k$. Modulo $4$, the sequence $(p_k \bmod 4)$ is $2, 1, 2, 1, \dots$ (period $2$). Hence $p_{2m}$ is odd and $p_{2m+1} \equiv 2 \pmod 4$, so $v_2(p_k) \le 1$ for EVERY $k \ge 1$. Thus $p_k = 2^j$ ($j \ge 1$) forces $j = 1$, i.e. $(p_1, q_1) = (2, 1)$. $\square$

### 2.2 Carried-complexity and displaced-width barrier across the infinite Pell family

Let $(p_k, q_k, \varepsilon_k)_{k \ge 1}$ be the full sequence of positive Pell solutions for nonsquare $D \ge 2$, generated by $p_k + q_k\sqrt{D} = \eta_D^k$ ($\eta_D = p_1 + q_1\sqrt{D} > 1$), with base $B_k := 4 D q_k^2$ and coefficients $a_k(n) := p_k (-\varepsilon_k)^n \binom{2n}{n}$.

**Theorem 2.3 (Uniform carried-complexity & displaced-width barrier across all $(p_k, q_k)$; Paper proof; Finite certificate).** Fix nonsquare $D \ge 2$.

1. *(Fixed-$k$ scaling laws)* For EVERY $k \ge 1$, set $\rho_k := \log_{B_k}(4) = \frac{\log 4}{\log(4 D q_k^2)} \in (0, 2/3]$. Then $\rho_k \sim \frac{\log 2}{k \log \eta_D} > 0$, and the $k$-th Pell-binomial series satisfies `GF-40` Theorem 2.4's hypotheses (constant sign if $\varepsilon_k = -1$; strictly decreasing alternating ratio $t_{n+1}/t_n \to 4/B_k < 1$ if $\varepsilon_k = +1$):
   - **Exponential canonical carry:** $|\delta_{n+1}^{(k)}| \asymp_k 4^n n^{-1/2} = B_k^{\rho_k n} n^{-1/2}$ ($\log_2 |\delta_{n+1}^{(k)}| = 2n - \frac{1}{2}\log_2 n + O_k(1)$, independent of $k$ per term!).
   - **Linear raw-truncation lookahead:** certifying raw tail $|R_{n,L}^{(k)}| < \varepsilon$ requires $L_k(n) \ge \frac{\rho_k}{1 - \rho_k} n - \frac{1}{2(1-\rho_k)}\log_{B_k} n - O_{k,\varepsilon}(1) = \frac{\log 4}{\log(D q_k^2)} n - O_{k,\varepsilon}(\log n)$.
   - **Quadratic radix-$B_k$ displaced width:** since $v_{B_k}(p_k \binom{2n}{n}) \le \frac{v_2(p_k) + s_2(n)}{v_2(B_k)} \le \frac{\log_2(n+1) + O_k(1)}{2}$ by Kummer's theorem, stripping powers of $B_k$ over the first $N$ terms yields
     ```math
     W_{U, B_k}(N) = \frac{\rho_k}{2} N^2 - O_k(N \log N) = \frac{\log 2}{\log(4 D q_k^2)} N^2 - O_k(N \log N).
     ```
     Converting to fixed target precision $P = N \log_2 B_k$ bits, the bit-level displaced width is $\frac{P^2}{(\log_2 B_k)^2} - O_k(P \log P) = \Theta_k(P^2)$: choosing a larger $k$ only rescales the leading quadratic constant by $(\log_2 B_k)^{-2}$ while leaving exponential carry growth and quadratic width completely intact, blocking `GF-01`, `GF-02`, `GF-13`, `GF-17`, `GF-36`, and `GF-44` at every $k \ge 1$.
2. *(Dynamic-$k(P)$ parameter trade-off)* Let $W_{\mathrm{bits}}(N) := \sum_{n=1}^N \bigl(\lfloor\log_2 \binom{2n}{n}\rfloor + 1\bigr) = N^2 - O(N\log N)$ be the cumulative binary bit-width of the first $N$ central binomial coefficients. For any choice of Pell index $k = k(P) \ge 1$ and truncation $N = N(P) \ge 1$ whose scale reaches target precision $P$ bits ($B_k^N \ge 2^P$, i.e. $N(2\log_2 q_k + \log_2(4D)) \ge P$):
   - Either $2\log_2 q_k + \log_2(4D) \ge P^{2/3}$, giving multiplier bit-length $\log_2 q_k \ge \frac{1}{2} P^{2/3} - O_D(1)$;
   - Or $2\log_2 q_k + \log_2(4D) < P^{2/3}$, forcing $N > P^{1/3}$ and hence $W_{\mathrm{bits}}(N) \ge P^{2/3} - O(P^{1/3}\log P)$.
   In particular, $\max(\log_2 q_k,\ W_{\mathrm{bits}}(N)) \gg_D P^{2/3}$ for every schedule $(k(P), N(P))$ (with balancing exponent $\log_2 q_k \asymp P^{2/3}$), and the extreme case $N = 1$ ($\log_2 q_k \ge \frac{1}{2}P - O_D(1)$) collapses to the single Pell convergent $p_k/q_k$, hitting `CC-50`'s window–denominator barrier at rate $\frac{1}{2}\ln 2$.
3. *(Exact Kummer-regrouping width and binary-splitting tail estimates)*
   - *Kummer regrouping ($D = 2, k = 1, B_1 = 8$):* shifting $\operatorname{odd}(\binom{2n}{n})$ left by $v_2(\binom{2n}{n}) = s_2(n)$ binary columns moves column $3n$ to $3n - s_2(n)$ (a shift of at most $\log_2(n+1)$ columns), leaving odd-part bit-length $2n - O(\log n)$. Summing over $M$ terms (covering binary precision $P = 3M$ bits) leaves the binary displaced width $W_{U,2}(P) = M^2 - O(M\log M) = \frac{1}{9} P^2 - O(P \log P)$ unchanged.
   - *Binary splitting:* collapsing $\sum_{n=0}^{M-1} (-\varepsilon_k)^n \binom{2n}{n} B_k^{-n} = P_M / B_k^{M-1}$ produces a pure $B_k$-adic rational whose error from $q_k\sqrt{D}/p_k$ is $\asymp_k (4/B_k)^M M^{-1/2} = B_k^{-(1-\rho_k)M} M^{-1/2}$, leaving the bottom $\rho_k M - O_k(\log M)$ base-$B_k$ digits of $P_M / B_k^{M-1}$ uncertified by the prefix sum alone. $\square$

**Remark 2.3a (Carry-gauge interpretation — *Heuristic*, not a proved theorem).** Informally, any carry-gauge telescoping that reduced the canonical carry $\delta_n^{(k)} \asymp 4^n n^{-1/2}$ of a Pell-binomial expansion down to $O(1)$ would have to determine the canonical base-$B_k$ digits up to $O(1)$ carry uncertainty at each step, playing an analogous algorithmic role to tracking the exact binary remainder system of §5 (D5). This structural analogy is heuristic only; no formal equivalence between carry-gauge schemes and §5 is proved here.

### 2.3 Euler/Möbius branch-point barrier and universal Fatou–Parseval wall

**Theorem 2.4 (Euler/Möbius and Fatou–Parseval barriers; Paper proof; Finite certificate).**

1. *(Euler & Möbius branch-point barrier for $(1 + 4z)^{-1/2}$)* Under any integer Möbius reparameterization $z = \frac{a w}{1 - c w}$ ($a, c \in \mathbb{Z}$, $a \ne 0$) fixing $w = 0 \mapsto z = 0$, the transformed function $F(w) = (1 + 4z)^{-1/2} = (1 - c w)^{1/2}(1 - (c - 4a)w)^{-1/2}$ has algebraic branch points at $w_1 = 1/c$ (if $c \ne 0$) and $w_2 = 1/(c - 4a)$ (if $c \ne 4a$), hence radius of convergence
   ```math
   R_w = \min\!\left(\frac{1}{|c|},\ \frac{1}{|c - 4a|}\right) \le \frac{1}{2|a|} \le \frac{1}{2}.
   ```
   - The classical Euler transform ($a = 1, c = 1$, $w = \frac{z}{1+z}$) gives $(1 - w)^{1/2}(1 + 3w)^{-1/2}$ with $R_w = 1/3$ (coefficients grow as $3^m m^{-1/2}$ instead of $4^m m^{-1/2}$).
   - Up to sign reflection $w \mapsto -w$ (i.e. $(a, c) = (-1, -2)$, which gives $F(-w)$), the unique optimal integer Möbius transform is $(a, c) = (1, 2)$ ($w = \frac{z}{1 + 2z}$), giving $(1 - 2w)(1 - 4w^2)^{-1/2} = \sum_{m \ge 0} \binom{2m}{m}(w^{2m} - 2 w^{2m+1})$ with $R_w = 1/2$ (coefficients still grow exponentially as $2^n n^{-1/2}$, cutting $\rho_k$ by at most a factor of $2$, never to $0$).
2. *(Universal Fatou–Parseval barrier for ALL irrational algebraic integer power series; classical Fatou 1906 context, self-contained 4-line proof)* Let $F(w) = \sum_{n=0}^{\infty} c_n w^n \in \mathbb{Z}[[w]]$ be **any** algebraic power series over $\mathbb{Q}(w)$ that is **not** a rational function in $\mathbb{Q}(w)$. Then its radius of convergence satisfies **$R < 1$ strictly**, and hence $\limsup_{n \to \infty} |c_n|^{1/n} = 1/R > 1$. Consequently, **no** generating function $F(w) \in \mathbb{Z}[[w]]$ that is **algebraic over $\mathbb{Q}(w)$** (in particular, no algebraic transformation or algebraic regrouping of a Pell series) and represents an irrational algebraic number at $w = 1/B$ can produce subexponential integer coefficients ($|c_n| = B^{o(n)}$); by contrast, a bounded-integer digit series such as $\sum_{n \ge 1} d_n(\sqrt{2}) w^n \in \mathbb{Z}[[w]]$ has $R = 1$ and is therefore necessarily transcendental over $\mathbb{Q}(w)$.

*Proof.* (1) Since $|c| + |c - 4a| \ge |c - (c - 4a)| = 4|a|$, we have $\max(|c|, |c - 4a|) \ge 2|a|$, with equality $R_w = 1/2$ iff $|a| = 1$ and $c = 2a$, i.e. $(a, c) = \pm(1, 2)$ (which differ solely by $w \mapsto -w$). Since both $1/c$ and $1/(c - 4a)$ are genuine square-root branch points of $F(w)$ (being distinct because $4a \ne 0$), $R_w = 1/\max(|c|, |c - 4a|) \le 1/(2|a|) \le 1/2$.

(2) Let $\sum_{k=0}^{d} A_k(w) F(w)^k = 0$ ($A_k \in \mathbb{Z}[w]$, $A_d \ne 0$, $d \ge 2$) be a minimal polynomial relation for $F$ over $\mathbb{Q}(w)$. Multiply by $A_d(w)^{d-1}$ so that $G(w) := A_d(w) F(w) = \sum_{n=0}^{\infty} g_n w^n \in \mathbb{Z}[[w]]$ satisfies a **monic** polynomial equation $G(w)^d + \sum_{k=0}^{d-1} \tilde{A}_k(w) G(w)^k = 0$ with $\tilde{A}_k \in \mathbb{Z}[w]$. Suppose for contradiction that $R \ge 1$. Then $G$ is analytic on the open unit disk $|w| < 1$. By Cauchy's root bound, for every $|w| < 1$,
```math
|G(w)| \le 1 + \max_{0 \le k < d} |\tilde{A}_k(w)| \le 1 + \max_{0 \le k < d} \max_{|z| \le 1} |\tilde{A}_k(z)| =: M_0 < \infty.
```
By Parseval's identity, for every $r \in (0, 1)$,
```math
\sum_{n=0}^{\infty} g_n^2 r^{2n} = \frac{1}{2\pi} \int_0^{2\pi} \bigl|G(r e^{i\theta})\bigr|^2\, d\theta \le M_0^2.
```
Letting $r \to 1^-$ by monotone convergence gives $\sum_{n=0}^{\infty} g_n^2 \le M_0^2 < \infty$. Because every $g_n \in \mathbb{Z}$, $g_n = 0$ for all sufficiently large $n$, so $G(w) \in \mathbb{Z}[w]$ is a polynomial and $F(w) = G(w)/A_d(w) \in \mathbb{Q}(w)$ is rational, contradiction. Hence $R < 1$. $\square$

---

## 3. D3: Algebraic Positive-Moment Representations and Moment-Matrix Diagnosis

### 3.1 Beta-integral positive-moment representations

**Theorem 3.1 (Arcsine positive-moment representations; Paper proof; Finite certificate).**

1. For every integer $n \ge 0$, the central-binomial moment satisfies
   ```math
   m_n := \frac{\binom{2n}{n}}{4^n} = \frac{1}{\pi} \int_0^1 \frac{t^n}{\sqrt{t(1-t)}}\, dt.
   ```
2. For every nonsquare $D \ge 2$ and every Pell solution $p^2 - D q^2 = \varepsilon \in \{-1, +1\}$ (setting $\lambda = -\varepsilon / (D q^2)$, so $|\lambda| \le 1/2 < 1$),
   ```math
   q\sqrt{D} = \frac{p}{\pi} \int_0^1 \frac{1}{1 + \frac{\varepsilon t}{D q^2}} \frac{dt}{\sqrt{t(1-t)}}.
   ```
   In particular, for $(D, p, q, \varepsilon) = (2, 1, 1, -1)$:
   ```math
   \sqrt{2} = \frac{1}{\pi} \int_0^1 \frac{1}{1 - t/2} \frac{dt}{\sqrt{t(1-t)}}.
   ```
3. The shifted arcsine tail integrals $T_M^{(\mathrm{arc})}(\lambda) := \frac{1}{\pi}\int_0^1 \frac{t^M}{1 - \lambda t}\frac{dt}{\sqrt{t(1-t)}}$ obey the recurrence $T_{M+1}^{(\mathrm{arc})}(\lambda) = \lambda^{-1}(T_M^{(\mathrm{arc})}(\lambda) - m_M)$. For $\lambda = 1/2$, $T_M^{(\mathrm{arc})}(1/2) = 2^M\bigl(\sqrt{2} - \sum_{j=0}^{M-1} m_j 2^{-j}\bigr) \in (m_M, 2 m_M)$ for every $M \ge 0$, its rational part has pure $2$-power denominator, and the $r \times r$ Hankel tail matrix $K^{(\mathrm{arc})}(M, r)_{i,j} = T_{M+i+j}^{(\mathrm{arc})}(1/2)$ is strictly positive definite ($H_r^{(M)} \prec K^{(\mathrm{arc})}(M, r) \prec 2 H_r^{(M)}$ in Loewner order).

*Proof.* (1) Substituting $t = \sin^2\theta$ ($\theta \in [0, \pi/2]$) gives $\frac{1}{\pi}\int_0^1 \frac{t^n}{\sqrt{t(1-t)}}\,dt = \frac{2}{\pi}\int_0^{\pi/2}\sin^{2n}\theta\, d\theta = \frac{\binom{2n}{n}}{4^n}$ by Wallis's induction. (2) Since $|\lambda t| \le 1/2$ uniformly on $[0, 1]$, dominated convergence justifies integrating $\frac{1}{1 - \lambda t} = \sum_{n \ge 0} \lambda^n t^n$ term-by-term against $d\mu(t) = \frac{dt}{\pi\sqrt{t(1-t)}}$, yielding Theorem 2.1(1). (3) $\frac{t^{M+1}}{1-\lambda t} = \lambda^{-1}\bigl(\frac{t^M}{1-\lambda t} - t^M\bigr)$; for $\lambda = 1/2$, $1 < \frac{1}{1 - t/2} < 2$ on $(0, 1)$, yielding $H_r^{(M)} \prec K^{(\mathrm{arc})}(M, r) \prec 2 H_r^{(M)}$ directly by integrating $(\sum c_i t^i)^2 t^M d\mu(t)$. $\square$

### 3.2 Exact Chebyshev orthogonal polynomials, Hankel determinants, and prime-local denominators

**Theorem 3.2 (Exact Chebyshev Hankel determinants & odd-prime integrality; Paper proof; Finite certificate).** Let $H_r := (m_{i+j})_{0 \le i,j < r}$ and $H_r^{(1)} := (m_{i+j+1})_{0 \le i,j < r}$ be the $r \times r$ arcsine Hankel matrices, and let $H_r^{(\mathrm{Cat})} := \bigl(C_{i+j+1} / 4^{i+j}\bigr)_{0 \le i,j < r}$ be the normalized Catalan/Chebyshev-II Hankel matrix ($\frac{8}{\pi}\int_0^1 t^n\sqrt{t(1-t)}\,dt = C_{n+1}/4^n$). For every $r \ge 1$:

1. *(Monic Chebyshev-I orthogonal polynomials)* The monic orthogonal polynomials for $d\mu(t) = \frac{dt}{\pi\sqrt{t(1-t)}}$ on $[0, 1]$ are $\pi_0(t) = 1$ ($h_0 = 1$) and $\pi_k(t) = 2^{-(2k-1)} T_k(2t - 1)$ ($k \ge 1$) with exact $L^2(d\mu)$-norm squared $h_k = 2^{-(4k-1)}$.
2. *(Exact closed-form Hankel determinants)*
   ```math
   \det H_r = 2^{-(2r - 1)(r - 1)}, \qquad
   \det H_r^{(1)} = 2^{-r(2r - 1)}, \qquad
   \det H_r^{(\mathrm{Cat})} = 2^{-2r(r - 1)} \quad \bigl(\text{equivalently } \det(C_{i+j+1})_{0 \le i,j < r} = 1\bigr).
   ```
3. *(Zero odd-prime denominators)* For every $n \ge 0$, $\operatorname{den}(m_n) = 2^{2n - s_2(n)}$. Consequently, for **every odd prime $p \ge 3$**,
   ```math
   v_p(m_n) \ge 0 \quad (\forall n \ge 0), \qquad v_p(\det H_r) = v_p(\det H_r^{(1)}) = 0 \quad (\forall r \ge 1).
   ```

*Proof.* Under $x = 2t - 1 \in [-1, 1]$, $d\mu(t) = \frac{dx}{\pi\sqrt{1-x^2}}$. Since $\int_{-1}^1 T_j(x) T_k(x)\frac{dx}{\pi\sqrt{1-x^2}} = \delta_{j,k}\cdot(\frac{1}{2} + \frac{1}{2}\delta_{k,0})$ and $T_k(2t-1)$ has leading coefficient $2^{k-1}\cdot 2^k = 2^{2k-1}$ for $k \ge 1$, $\pi_k(t) = 2^{-(2k-1)} T_k(2t-1)$ is monic with $h_k = \frac{1}{2}\cdot 4^{-(2k-1)} = 2^{-(4k-1)}$. By Heine's / Gram–Schmidt identity, $\det H_r = \prod_{k=0}^{r-1} h_k = \prod_{k=1}^{r-1} 2^{-(4k-1)} = 2^{-(2r-1)(r-1)}$. For $H_r^{(1)}$, the measure is $t\,d\mu(t) = \frac{1}{2\pi}\sqrt{\frac{1+x}{1-x}}\,dx$, whose orthogonal polynomials are Chebyshev of the third kind $V_k(x) = \frac{\cos((k+1/2)\theta)}{\cos(\theta/2)}$ (leading coeff $2^k$ in $x$, $2^{2k}$ in $t$, $L^2$-norm squared $\frac{1}{2}$ for all $k \ge 0$), giving $\tilde{h}_k = 2^{-(4k+1)}$ and $\det H_r^{(1)} = \prod_{k=0}^{r-1} 2^{-(4k+1)} = 2^{-r(2r-1)}$. For $H_r^{(\mathrm{Cat})}$, $\frac{8}{\pi}\sqrt{t(1-t)}\,dt = \frac{2}{\pi}\sqrt{1-x^2}\,dx$, orthogonal polynomials $U_k(x)$ (leading coeff $2^{2k}$ in $t$, $L^2$-norm squared $1$), giving $h_k^{(U)} = 2^{-4k}$ and $\det H_r^{(\mathrm{Cat})} = \prod_{k=0}^{r-1} 2^{-4k} = 2^{-2r(r-1)}$; multiplying row $i$ and column $j$ by $4^i$ and $4^j$ yields $\det(C_{i+j+1}) = 4^{r(r-1)} 2^{-2r(r-1)} = 1$. Part (3) is Kummer's theorem $v_2(\binom{2n}{n}) = s_2(n)$ together with (2). $\square$

### 3.3 Exact Chebyshev–Padé recovery of Pell convergents

**Theorem 3.3 (Chebyshev–Padé approximants recover exact Pell convergents; Paper proof; Finite certificate).** Let $S(z) := \int_0^1 \frac{d\mu(t)}{z - t} = \frac{1}{\sqrt{z(z-1)}}$ ($z \notin [0, 1]$) be the Stieltjes transform of the arcsine measure. For every $r \ge 1$:

1. The $[r-1 / r]$ subdiagonal (Stieltjes-diagonal) Padé approximant (equivalently the $r$-th Jacobi continued-fraction convergent) of $S(z)$ at $z = \infty$ is $\frac{Q_{r-1}(z)}{P_r(z)}$, where $P_r(z) = T_r(2z - 1)$ and
   ```math
   Q_{r-1}(z) := \int_0^1 \frac{P_r(z) - P_r(t)}{z - t}\, d\mu(t) = 2\, U_{r-1}(2z - 1).
   ```
2. Let $(p_1, q_1, \varepsilon_1)$ be a Pell solution $p_1^2 - D q_1^2 = \varepsilon_1 \in \{\pm 1\}$ with powers $p_k + q_k\sqrt{D} = (p_1 + q_1\sqrt{D})^k = \eta_D^k$. Evaluating the Padé approximant of $q_1\sqrt{D} = p_1 z S(z)$ at $z = -\varepsilon_1 D q_1^2$ (so $2z - 1 = -\varepsilon_1 (p_1^2 + D q_1^2)$) gives the **exact identities**
   ```math
   T_r(p_1^2 + D q_1^2) = p_{2r}, \qquad 2 p_1 q_1 U_{r-1}(p_1^2 + D q_1^2) = q_{2r},
   ```
   and hence the Padé approximant to $\sqrt{D}$ is the exact dual Pell convergent $\frac{D q_{2r}}{p_{2r}}$ (satisfying $p_{2r}^2 - D q_{2r}^2 = +1$).
3. In particular, at $(D, p_1, q_1, \varepsilon_1) = (2, 1, 1, -1)$ ($z = 2$, $2z - 1 = 3$), the Padé approximants are $\frac{4 U_{r-1}(3)}{T_r(3)} = \frac{4}{3}, \frac{24}{17}, \frac{140}{99}, \frac{816}{577}, \dots = \frac{2 q_{2r}}{p_{2r}}$, with exact Padé remainder
   ```math
   T_r(3)\sqrt{2} - 4 U_{r-1}(3) = \sqrt{2}\,(3 - 2\sqrt{2})^r = \sqrt{2}\,(\sqrt{2} - 1)^{2r}.
   ```

*Proof.* (1) With $x = 2z - 1$ and $y = 2t - 1$, $\frac{1}{\pi}\int_{-1}^1 \frac{T_r(x) - T_r(y)}{(x-y)/2}\frac{dy}{\sqrt{1-y^2}} = 2 U_{r-1}(x)$ by the classical Chebyshev Hilbert identity (immediate by induction from $T_{r+1}(x) = 2x T_r(x) - T_{r-1}(x)$ and orthogonality of $T_r$). (2) Set $u = \eta_D^2 = (p_1^2 + D q_1^2) + 2 p_1 q_1 \sqrt{D}$. Since $u^{-1} = \bar{\eta}_D^2 = (p_1^2 + D q_1^2) - 2 p_1 q_1 \sqrt{D}$ (because $\varepsilon_1^2 = +1$), we have $\frac{u + u^{-1}}{2} = p_1^2 + D q_1^2$ and $u - u^{-1} = 4 p_1 q_1 \sqrt{D}$. By $T_r\bigl(\frac{u+u^{-1}}{2}\bigr) = \frac{u^r + u^{-r}}{2} = p_{2r}$ and $U_{r-1}\bigl(\frac{u+u^{-1}}{2}\bigr) = \frac{u^r - u^{-r}}{u - u^{-1}} = \frac{2 q_{2r}\sqrt{D}}{4 p_1 q_1 \sqrt{D}} = \frac{q_{2r}}{2 p_1 q_1}$, substituting into $\frac{p_1}{q_1} \cdot z \cdot \frac{2 U_{r-1}(2z-1)}{T_r(2z-1)}$ (using parity $T_r(-x) = (-1)^r T_r(x)$ and $U_{r-1}(-x) = (-1)^{r-1} U_{r-1}(x)$) yields $\frac{D q_{2r}}{p_{2r}}$. (3) Follows from $p_{2r} - q_{2r}\sqrt{2} = \bar{\eta}_2^{2r} = (3 - 2\sqrt{2})^r$ multiplied by $\sqrt{2}$: $p_{2r}\sqrt{2} - 2 q_{2r} = \sqrt{2}(3 - 2\sqrt{2})^r$. $\square$

### 3.4 Exact structural contrast with $\ln 2$ (`GF-50`) and rational-function transforms

**Theorem 3.4 (Structural contrast with `GF-50` & rational-transform obstruction; Paper proof; Finite certificate).**

1. *(Absence of odd-prime pole mechanism)* In `GF-50`, $\ln 2 = \int_0^1 \frac{dt}{2-t}$ uses the Lebesgue base measure $dt$, whose moments $\int_0^1 t^n dt = \frac{1}{n+1}$ inject **every** prime $p \le N$ as a simple pole, producing the prime-centered Hankel pole $v_p(\det H^{(\ln 2)}) = -r$ and unconditional nonvanishing $\det H^{(\ln 2)} \ne 0$ for every prime $p$ and shift array $m$. By contrast, for $\sqrt{2}$'s arcsine measure $\frac{dt}{\pi\sqrt{t(1-t)}}$, the Beta factor cancels $\Gamma(n+1)$ into the **integer** $\binom{2n}{n}$, leaving moments $m_n \in \mathbb{Z}[1/2]$ with **zero odd-prime poles** ($v_p(m_n) \ge 0$, $v_p(\det H_r) = 0$ for all odd $p$); moreover, the shifted partial sums $s_n^{(\sqrt{2})} = \sum_{j=0}^n \binom{2j}{j} 2^{3(n-j)}$ are **integers** ($\operatorname{den} = 1$ at every prime including $p = 2$).
2. *(Rational-function transforms cannot manufacture growing prime sets)* Let $R(t) = P(t)/Q(t) \in \mathbb{Q}(t)$ be any rational function without poles on $[0, 1]$ and define modified moments $\tilde{m}_n := \frac{1}{\pi}\int_0^1 t^n R(t)\frac{dt}{\sqrt{t(1-t)}}$. By partial fractions over $\overline{\mathbb{Q}}$, $R(t) = A(t) + \sum_{\alpha} \sum_{j=1}^{e_\alpha} \frac{c_{\alpha,j}}{(t - \alpha)^j}$. Integrating $t^n A(t)$ gives $\mathbb{Q}$-linear combinations of $m_n \in \mathbb{Z}[1/2]$ (only prime $2$ plus the finite set of primes dividing $\operatorname{den}(A)$). Expanding $t^n = \sum_{s=0}^n \binom{n}{s} \alpha^{n-s}(t - \alpha)^s$ reduces $\frac{t^n}{(t - \alpha)^j}$ to a $\mathbb{Z}[\alpha]$-linear combination of the $j$ fixed integrals $\frac{1}{\pi}\int_0^1 \frac{dt}{(t-\alpha)^\ell\sqrt{t(1-t)}}$ ($1 \le \ell \le j$) plus a polynomial in $t$ with $\mathbb{Z}[\alpha]$-coefficients, whose arcsine integral lies in $\mathbb{Z}[1/2, \alpha]$. Thus, in each number field $\mathbb{Q}(\alpha)$ (and in $\mathbb{Q}$ after summing over Galois-conjugate poles $\alpha$), the denominators of the algebraic polynomial terms and integral coefficients in $\tilde{m}_n$ have prime support confined exclusively to the **fixed finite set of primes** dividing $2$ and the denominators of $A$, the residues $c_{\alpha, j}$, and the poles $\alpha$ in $\mathbb{Q}(\alpha)$ — never a growing prime band $p \in (M, M+2r-1]$.
3. *(Exact missing arithmetic ingredient)* Even if one forms an algebraic Uvarov–Christoffel determinant from $K^{(\mathrm{arc})}(M, r)$, Theorem 3.3 shows that its analytic decay collapses directly to the classical Pell Padé linear form $p_{2r}\sqrt{2} - 2 q_{2r} = \sqrt{2}(\sqrt{2}-1)^{2r}$, which yields only $\mu(\sqrt{2}) = 2$ (already captured by Liouville's inequality and compatible with $K_2$ by `GF-28`). Extracting any non-trivial distributional bound for $\sqrt{2}$ from a positive-moment determinant would require either: **(a) positive numerator divisibility** (an exponentially growing integer $G_r \mid \operatorname{num}(\det H_r)$ — strictly absent here, since $\operatorname{num}(\det H_r) = 1$ identically!), or **(b) an independent nonvanishing theorem on a multi-scale radix-coupled determinant** that does not collapse to a single-block Padé approximant. $\square$

---

## 4. D4: Primary-Source Audit of Published Algebraic Digit Bounds and Signed-Digit Complexity

### 4.1 Primary-source audit table (`[R]` / `[A]` / `[S]` / `[M]`)

Every published theorem below is audited with its exact reading label, exact quantity bounded, and strict separation between **Hamming weight** ($s_2(\lfloor 2^N x \rfloor)$, number of `1`-bits), **subword complexity** ($p(n, x, b)$), **digit transitions / changes** ($\chi_N(x) = \operatorname{nbdc}(N, x, b)$), and **signed-digit complexity** ($\sigma_1(x; N)$).

| Source | Citation & Reading Label | Scope (Algebraic Class & Base) | Quantity Bounded | Exact Published Bound | Applies to $\sqrt{2}$? | Implications for $D^+ < 1$? |
| --- | --- | --- | --- | --- | --- | --- |
| **BBCP (2004)** | D. H. Bailey, J. M. Borwein, R. E. Crandall, C. Pomerance, *J. Théor. Nombres Bordeaux* **16** (2004), 487–518, Thm 7.1 (**`[R]`** §9 / **`[A/S]`** Thm 7.1) | All real algebraic irrationals $y$ of degree $D > 1$; base $2$ | Binary `1`-bit count $\#(|y|, N)$ (Hamming weight; complementation gives `0`s) | $\#(|y|, N) > (1-\varepsilon)(2A_D)^{-1/D} N^{1/D}$ (all large $N$) | **Yes** ($\ge (\frac{1}{\sqrt{2}}-\varepsilon)\sqrt{N}$ ones; NOT transitions!) | **None** ($N^{1/D}/N \to 0$; single block of $N^{1/2}$ ones has $\chi = 2$) |
| **Adamczewski–Bugeaud (2007)** | B. Adamczewski, Y. Bugeaud, *Ann. of Math.* (2) **165** (2007), 547–565 (**`[A/S]`**) | All real algebraic irrationals $\xi$; every integer base $b \ge 2$ | Subword / block complexity $p(n, \xi, b)$ | $\liminf_{n \to \infty} p(n, \xi, b)/n = +\infty$ (rules out $b$-automaticity) | **Yes** | **None** ($K_b$ contains elements of arbitrarily fast subword complexity) |
| **Bugeaud (2007)** | Y. Bugeaud, *Rend. Sem. Mat. Univ. Padova* **118** (2007), 217–233 (**`[A/S]`** Numdam) | All real algebraic irrationals $\xi$; every base $b \ge 2$ | Digit changes $\operatorname{nbdc}(N, \xi, b)$ | $\operatorname{nbdc}(N, \xi, b) \gg (\log N)^{1 + 1/(\omega(b)+4)} (\log\log N)^{-1/4}$ | **Yes** (superseded by Bugeaud–Evertse 2008) | **None** (polylogarithmic; $1 - D_N \to 0$) |
| **Bugeaud–Evertse (2008)** | Y. Bugeaud, J.-H. Evertse, *Acta Arith.* **133** (2008), 221–250; `arXiv:0709.1560`, Thm 3.1 (**`[A/S]`**, audited in `notes/phase17/classical-approximants.md`) | All real algebraic irrationals $\xi$; every base $b \ge 2$ | (a) Digit changes $\operatorname{nbdc}(N, \xi, b)$; (b) block complexity $p(n, \xi, b)$ | (a) $\operatorname{nbdc}(N, \xi, b) \ge C(\xi, b)\,\frac{(\log N)^{3/2}}{(\log\log N)^{1/2}}$; (b) $p(n)/(n(\log n)^\eta)$ unbounded for $\eta < 1/11$ | **Yes** — **strongest published general digit-change bound for $\sqrt{2}$ and `BC-01`…`BC-07`** | **None** ($1 - D_N \gg \frac{(\log N)^{3/2}}{N(\log\log N)^{1/2}} \to 0$) |
| **Stephan (2026)** | R. Stephan, `arXiv:2610.30937` (Oct 2026, **unrefereed preprint**) (**`[A]`**) | All real algebraic irrationals $\xi$; every base $b \ge 2$ (+ CF & $(3/2)^n$) | Block complexity $p(n, \xi, b)$ (claims Lean 4 verification) | $p(n, \xi, b)/(n(\log n)^\eta)$ unbounded for every $\eta < 1/4$ (lifts $1/11 \to 1/4$) | **Yes** (block complexity only; does not improve $\operatorname{nbdc}$) | **None** |
| **Kaneko (2010, 2012)** | H. Kaneko, *J. Aust. Math. Soc.* **89** (2010), 233–244 (**`[A/S]`**); *Uniform Distribution Theory* **7**(2) (2012), 141–168 (**`[A/S]`**) | Non-integral algebraic irrationals satisfying a $b$-coprime minimal-polynomial divisibility hypothesis (e.g. $1/\sqrt{3}, 1/\sqrt{5}$) | Digit changes $\gamma_b(\xi, N)$ and symmetric signed-digit / NAF nonzero digits | $\gamma_b(\xi, N) \gg N^{1/D}$; secondary/abstract sources (`[A/S]`, unverified against full primary journal texts) report $\gamma_2(1/\sqrt{3}, N) \ge \frac{1-\varepsilon}{\sqrt{2}}\sqrt{N}$ and $\gamma_2(1/\sqrt{5}, N) \ge \frac{1-\varepsilon}{\sqrt{2}}\sqrt{N}$ | **NO** — hypothesis fails for ALL algebraic integers (`BC-01`…`BC-07`; proved exact in Thm 4.3!) | **None** ($\sqrt{N}/N \to 0$, density zero) |
| **Kaneko (2015–2022)** | H. Kaneko, *ETDS* (2015); *Padova* (2016); Kaneko–Kawashima, *J. Number Theory* (2022) (**`[A/S]`**) | Algebraic irrationals in Pisot, Salem, quasi-Pisot, and rotational $\beta$-expansions | Nonzero digits & digit exchanges in $\beta$-expansions | Quantitative lower bounds / max zero-run upper bounds in non-integer $\beta$-bases | Not integer-base $\sqrt{2}$ | **None** |
| **Vandehey (2018)** | J. Vandehey, *Integers* **18** (2018), Paper A30; `arXiv:1711.01722` (**`[A/S]`**) | $\sqrt{2}$ specifically; base $2$ | Binary `1`-bit count $\operatorname{nz}(N)$ (**Hamming weight ONLY**, not transitions!) | $\operatorname{nz}(N) \ge \sqrt{2} N^{1/2}(1+o(1))$ eventually (matches `GF-40` Thm 2.2(3)); $\ge \bigl(\frac{2}{\sqrt{2\sqrt{2}-1}} - \varepsilon\bigr) N^{1/2}$ ($\approx 1.479\sqrt{N}$) i.o. | **Yes** (Hamming weight only) | **None** |

### 4.2 Benchmark audit flags for `BC-01`…`BC-07` and `BF-22` (recorded for review only; zero TOML edits)

Inspecting [`docs/benchmarks/classical-constants.toml`](../../docs/benchmarks/classical-constants.toml) (`BC-01`…`BC-07`) and [`docs/benchmarks/arithmetic-families.toml`](../../docs/benchmarks/arithmetic-families.toml) (`BF-22`) reveals **four concrete understatements / omissions** in the prose descriptions and external-source citations (none of which changes any distributional status field, which all remain `"open"`):

1. **Missing Bugeaud–Evertse (2008) digit-change bound across ALL SEVEN constants `BC-01`…`BC-07` and `BF-22`:** Currently `BC-01`…`BC-07` and `BF-22` cite only BBCP (2004) ($\gg N^{1/d}$ ones) and Adamczewski–Bugeaud (2007) ($p(n)/n \to \infty$), omitting Bugeaud–Evertse (2008)'s strongest published general digit-change lower bound $\operatorname{nbdc}(N, \xi, b) \ge C(\xi, b) (\log N)^{3/2} (\log\log N)^{-1/2}$ in every integer base $b \ge 2$ (and its finite-prefix discrepancy gap consequence $1 - D_N(\xi; 2) \gg (\log N)^{3/2}/(N(\log\log N)^{1/2})$ via Theorem 4.1 below). Recommended update: add Bugeaud–Evertse (2008) (and Stephan 2026, clearly labelled as an **unrefereed preprint**, for block complexity $\eta < 1/4$) to `external_sources` and `discrepancy_summary` of `BC-01`…`BC-07` and `BF-22`.
2. **Missing Vandehey (2018) on `BC-01` ($\sqrt{2}$):** `BC-01` cites only BBCP's generic $c\sqrt{N}$ ones, omitting Vandehey (2018)'s explicit constant $\sqrt{2N}(1+o(1))$ eventually (also proved elementarily in `GF-40` Thm 2.2(3)) and $\approx 1.479\sqrt{N}$ infinitely often. Recommended update: add Vandehey (2018) to `BC-01` `external_sources` (explicitly noting Hamming weight only).
3. **Missing Kaneko (2010, 2012) nuance on `BC-02`, `BC-03`, `BC-04`, and `BF-22`:** Worth noting in `BF-22` (and `BC-02`/`BC-03`/`BC-04` notes) that non-integral field conjugates such as $1/\sqrt{3}, 1/\sqrt{5}, \sqrt{2}/3$ achieve $\Omega(\sqrt{N})$ binary transitions (Kaneko 2010/2012 `[A/S]`; our unconditional *Paper proof* in Theorem 4.2 below gives the explicit constant $1$ for $1/\sqrt{3}$ and $1/\sqrt{5}$, with any constant comparison against Kaneko 2010/2012 provisional pending primary-text `[R]` verification), whereas all seven algebraic integers `BC-01`…`BC-07` fail polynomial signed-digit forcing (Theorem 4.3) and remain at the Bugeaud–Evertse $(\log N)^{3/2}/(\log\log N)^{1/2}$ transition bound.
4. **Barrier-metadata inconsistency on `BC-03`, `BC-05`, `BC-06`, `BC-07`:** Currently `BC-03` ($\sqrt{5}$), `BC-05` ($\sqrt[3]{2}$), `BC-06` ($\rho$), and `BC-07` ($\sqrt{2}+\sqrt{3}$) have `barrier_status = "no_barrier_recorded"` and `registry_ids = []`, even though `CC-50` (window–denominator barrier for finite $\mu$; every algebraic irrational has $\mu = 2$ by Roth 1955) and `GF-18` apply to all of them, and `GF-40` Theorem 2.2(2) explicitly covers $\sqrt{5}$ (`BC-03`).

### 4.3 New sharp deductions from `GF-44`: two-sided sandwich, self-contained Kaneko bound, and $p$-adic forcing barrier

**Theorem 4.1 (Two-sided signed-digit discrepancy sandwich; Paper proof; Finite certificate).** For **every** real number $x \in \mathbb{R}$ and **every** integer $N \ge 1$,
```math
2\left|\frac{\sigma_1(x; N)}{N} - \frac{1}{3}\right| - \frac{2}{N}
\;\le\; D_N(x; 2)
\;\le\; \max\!\left(\frac{2}{3},\ 1 - \frac{\sigma_1(x; N) - 1}{N}\right).
```
In particular, $1 - D_N(x; 2) \ge \min\!\bigl(\frac{1}{3},\ \frac{\sigma_1(x; N) - 1}{N}\bigr)$ for all $x \in \mathbb{R}$ and $N \ge 1$ (attained asymptotically at $x = 1/3$, where $\sigma_1/N \to 1/2$ and $D_\infty = 2/3$). Combined with Bugeaud–Evertse (2008, *External input*) and `GF-47` Lemma 4.1 ($\sigma_1 \ge \frac{1}{3}(\chi_N - 1)$), every real algebraic irrational $\xi$ (including $\sqrt{2}$ and all of `BC-01`…`BC-07`) satisfies
```math
\sigma_1(\xi; N) \ge \frac{c(\xi)}{3}\, \frac{(\log N)^{3/2}}{(\log\log N)^{1/2}} - O(1), \qquad
K_{[1/6, 5/6)}(\xi; N) \ge \frac{2 c(\xi)}{3}\, \frac{(\log N)^{3/2}}{(\log\log N)^{1/2}} - O(1), \qquad
1 - D_N(\xi; 2) \ge \frac{c(\xi)}{3}\, \frac{(\log N)^{3/2}}{N (\log\log N)^{1/2}} - O\!\left(\frac{1}{N}\right).
```

*Proof.* The lower bound is `GF-44` Theorem 2.3 (from $-2 \le 2\sigma_1(x; N) - K_{[1/6, 5/6)}(x; N) \le 1$). For the upper bound, write $t_n = \{2^n x\}$ and $I_2 = [1/3, 2/3)$, and let $S = \{0 \le n \le N - 2 : t_n \in I_2\}$. By `GF-44` Theorem 1.2(2), $\sigma_1(x; N) \le K_{I_2}(x; N) \le |S| + 1$, so $|S| \ge \sigma_1(x; N) - 1$. Observe that whenever $n \in S$:
- If $t_n \in [1/3, 1/2)$, then $t_{n+1} = 2 t_n \in [2/3, 1) \notin I_2$, and $t_{n+1} - t_n = t_n \ge 1/3$; moreover the three complementary gaps $[0, t_n)$, $(t_n, t_{n+1})$, $(t_{n+1}, 1)$ have lengths $< 1/2$, $< 1/2$, $\le 1/3$.
- If $t_n \in [1/2, 2/3)$, then $t_{n+1} = 2 t_n - 1 \in [0, 1/3) \notin I_2$, and $t_n - t_{n+1} = 1 - t_n > 1/3$; moreover the three complementary gaps $[0, t_{n+1})$, $(t_{n+1}, t_n)$, $(t_n, 1)$ have lengths $< 1/3$, $\le 1/2$, $\le 1/2$.

Since $n \in S \implies n + 1 \notin S$, the pairs $\{n, n + 1\}$ ($n \in S$) are **pairwise disjoint** subsets of $\{0, \dots, N - 1\}$. Fix any interval $[u, v) \subseteq [0, 1)$ of length $\ell = v - u$:
- If $\ell \le 1/3$: since $|t_{n+1} - t_n| \ge 1/3$, $[u, v)$ contains at most one of $\{t_n, t_{n+1}\}$ for each $n \in S$, so $F_N([u, v)) \le 1 - |S|/N$, while $\ell - F_N \le 1/3$. Hence $|F_N - \ell| \le \max(1/3, 1 - |S|/N)$.
- If $1/3 < \ell \le 1/2$: $F_N - \ell < 1 - 1/3 = 2/3$ and $\ell - F_N \le 1/2 < 2/3$, so $|F_N - \ell| < 2/3$.
- If $\ell > 1/2$: $F_N - \ell < 1/2$, while every complementary gap of $\{t_n, t_{n+1}\}$ has length $\le 1/2 < \ell$, so $[u, v)$ contains at least one point from each pair $\{t_n, t_{n+1}\}$ ($n \in S$), giving $F_N([u, v)) \ge |S|/N$ and $\ell - F_N \le 1 - |S|/N$.

Taking the supremum over $0 \le u < v \le 1$ yields $D_N(x; 2) \le \max(2/3, 1 - |S|/N) \le \max(2/3, 1 - (\sigma_1(x; N) - 1)/N)$. The algebraic corollaries follow immediately from `GF-47` Lemma 4.1 and `GF-44` Theorem 1.2(3). $\square$

**Theorem 4.2 (Self-contained signed-digit and transition lower bound for non-dyadic-divisor algebraic irrationals via `GF-44`; Paper proof, ZERO external inputs; Finite certificate).** Let $\alpha \in \mathbb{R}$ be an algebraic irrational of degree $d \ge 2$ satisfying an integer-coefficient polynomial identity
```math
\sum_{h=1}^{d} \tilde{a}_h \alpha^h = r, \qquad \tilde{a}_h \in \mathbb{Z}\ (\tilde{a}_d \ge 1),\qquad r = \frac{A}{q} \in \mathbb{Q} \setminus \mathbb{Z}[1/2]
```
(i.e. reduced $q = 2^e q_{\mathrm{odd}}$ has $q_{\mathrm{odd}} \ge 3$). Let $T = \operatorname{ord}_{q_{\mathrm{odd}}}(2)$ and let
```math
c(r) := \frac{1}{T} \#\left\{0 \le j < T : \left\{2^{e+j} r\right\} \in \left[\frac{1}{3}, \frac{2}{3}\right)\right\} \in \left(0, \frac{1}{2}\right]
```
be the exact periodic orbit density of $r$ in $I_2 = [1/3, 2/3)$. Then $c(r) \ge 1/T > 0$ unconditionally, and:

1. *(Quadratic specialization $d = 2$: $\tilde{a}_2 \alpha^2 + \tilde{a}_1 \alpha = r$)* For all sufficiently large $N$,
   ```math
   \chi_N(\alpha) \;\ge\; \sigma_1(\alpha; N) \;\ge\; \left(\sqrt{\frac{2 c(r)}{w_\pm(\tilde{a}_2)}} - o(1)\right)\sqrt{N}, \qquad
   1 - D_N(\alpha; 2) \;\ge\; \left(\sqrt{\frac{2 c(r)}{w_\pm(\tilde{a}_2)}} - o(1)\right) N^{-1/2}.
   ```
   Explicit consequences (all unconditional *Paper proofs* with zero external inputs):
   - $\alpha = 1/\sqrt{3}$ ($\alpha^2 = 1/3$, $c(1/3) = 1/2$): for every $N \ge 5$, $\chi_N(1/\sqrt{3}) \ge \sigma_1(1/\sqrt{3}; N) \ge \frac{-3 + \sqrt{4N - 19}}{2} = (1 - o(1))\sqrt{N}$ (provisional comparison: compared with the constant $1/\sqrt{2}$ reported for Kaneko 2010 in secondary sources `[A/S]`, unverified against the primary journal text).
   - $\alpha = 1/\sqrt{5}$ ($\alpha^2 = 1/5$, $c(1/5) = 1/2$): $\chi_N(1/\sqrt{5}) \ge \sigma_1(1/\sqrt{5}; N) \ge (1 - o(1))\sqrt{N}$ (provisional comparison: compared with the constant $1/\sqrt{2}$ reported for Kaneko 2012 in secondary sources `[A/S]`, unverified against the primary journal text).
   - Inside $\mathbb{Q}(\sqrt{2})$ (normality-equivalent to $\sqrt{2}$ by Theorem 1.1): $\alpha = \sqrt{2}/3$ ($c(2/9) = 1/3$) gives $(\sqrt{2/3} - o(1))\sqrt{N} \approx 0.8165\sqrt{N}$; $\alpha = \sqrt{2}/17$ ($c(2/289) = 23/68 > 1/3$) gives $(\sqrt{23/34} - o(1))\sqrt{N} \approx 0.8225\sqrt{N}$; $\alpha = \sqrt{2} + 1/3$ ($3\alpha^2 - 2\alpha = 17/3$, $w_\pm(3) = 2$, $c(2/3) = 1/2$) gives $(\frac{1}{\sqrt{2}} - o(1))\sqrt{N}$.
2. *(Cubic specialization $d = 3$ and general $d \ge 2$)* Using the sharp cubing NAF inequality $w_\pm(x^3) \le \frac{w^3 + 3w^2 - w}{3}$ (and general submultiplicativity $w_\pm(x^h) \le w^h$), for $\tilde{a}_3 \alpha^3 + \tilde{a}_2 \alpha^2 + \tilde{a}_1 \alpha = r$:
   ```math
   \chi_N(\alpha) \;\ge\; \sigma_1(\alpha; N) \;\ge\; \left(\left(\frac{3 c(r)}{w_\pm(\tilde{a}_3)}\right)^{1/3} - o(1)\right) N^{1/3},
   ```
   giving $\chi_N(1/\sqrt[3]{3}) \ge \sigma_1(1/\sqrt[3]{3}; N) \ge ((3/2)^{1/3} - o(1)) N^{1/3} \approx 1.1447 N^{1/3}$, and for general $d \ge 2$, $\chi_N(\alpha) \ge \sigma_1(\alpha; N) \ge \bigl((c(r)/w_\pm(\tilde{a}_d))^{1/d} - o(1)\bigr) N^{1/d}$.

*Proof.* First check $c(r) > 0$: every orbit point $u/q_{\mathrm{odd}} \in (0, 1)$ either lies in $[1/3, 2/3)$ or else repeatedly doubling $u/q_{\mathrm{odd}}$ (if $< 1/3$) or $1 - u/q_{\mathrm{odd}}$ (if $\ge 2/3$; note $2 \cdot (2/3) \bmod 1 = 1/3 \in I_2$) lands inside $[1/3, 2/3)$ before crossing $2/3$, so the periodic orbit visits $I_2$ at least once ($c(r) \ge 1/T$). Also $t \in I_2 \implies \{2t\} \notin I_2$, so $c(r) \le 1/2$.

Let $a' = (a'_m)_{m \ge 1}$ be an admissible signed binary representation of $\alpha$ attaining $k = \sigma_1(\alpha; N)$ with integer part $A_0 \in \mathbb{Z}$ ($|\alpha - A_0| \le 1$), and set $x'_N = A_0 2^N + \sum_{m=1}^N a'_m 2^{N-m} \in \mathbb{Z}$, so $w := w_\pm(x'_N) \le k + w_\pm(A_0) = k + O_\alpha(1)$ and $|2^N \alpha - x'_N| < 1$. Form the integer
```math
Y_N := \sum_{h=1}^{d} \tilde{a}_h 2^{(d-h)N} (x'_N)^h \in \mathbb{Z}.
```
Dividing by $2^{d N}$ and comparing with $r = \sum_{h=1}^d \tilde{a}_h \alpha^h$, since $|\alpha - x'_N / 2^N| < 2^{-N}$, the mean value theorem gives
```math
\left| r - \frac{Y_N}{2^{d N}} \right| = \left| \sum_{h=1}^d \tilde{a}_h \bigl(\alpha^h - (x'_N 2^{-N})^h\bigr) \right| < C_0(\alpha)\, 2^{-N}
```
for an explicit constant $C_0(\alpha) = \sum_{h=1}^d h |\tilde{a}_h| (|\alpha| + 1)^{h-1}$. Choose $C_1 = \lceil \log_2 C_0(\alpha) \rceil + 2$ and put $M = N - C_1$, so $\left|r - Y_N / 2^{d N}\right| < 2^{-(M + 2)} = \frac{1}{4} 2^{-M}$.

Write $Y_N = \sum_{j \ge 0} \eta_j 2^j$ in canonical Reitwiesner NAF ($\eta_j \in \{-1, 0, 1\}$, $\eta_j \eta_{j+1} = 0$, $\sum |\eta_j| = w_\pm(Y_N)$), divide by $2^{d N}$, and split at position $M$:
```math
\frac{Y_N}{2^{d N}} = I + \sum_{m=1}^{M} \eta_{dN - m} 2^{-m} + \tau_M, \qquad I \in \mathbb{Z}, \qquad |\tau_M| < \frac{2}{3} 2^{-M}
```
(by the strict NAF tail bound, kernel-verified in `NafGeometricTransfer.abs_nafLow_div_lt`). By the triangle inequality,
```math
\left| r - I - \sum_{m=1}^{M} \eta_{dN - m} 2^{-m} \right| < \left(\frac{1}{4} + \frac{2}{3}\right) 2^{-M} = \frac{11}{12} 2^{-M} < 2^{-M}.
```
Hence the residual $2^M(r - I - \sum_{m=1}^M \eta_{dN-m} 2^{-m}) \in (-1, 1)$ admits a signed binary tail, so $(\eta_{dN-1}, \dots, \eta_{dN-M})$ extends to an admissible signed binary representation of $r$. By `GF-44` Theorem 1.2(2) and periodicity of $r$,
```math
w_\pm(Y_N) \;\ge\; \#\{1 \le m \le M : \eta_{dN - m} \ne 0\} \;\ge\; \sigma_1(r; M) \;\ge\; K_{I_2}(r; M) - 1 = c(r) N - O_\alpha(1).
```
On the other hand, subadditivity and shift-invariance of $w_\pm$ give $w_\pm(Y_N) \le \sum_{h=1}^d w_\pm(\tilde{a}_h)\, w_\pm((x'_N)^h)$. For $h = 2$, writing $x'_N = \sum_{j=1}^w \varepsilon_j 2^{e_j}$ combines each unordered cross pair into a single signed power $2\varepsilon_i\varepsilon_j 2^{e_i + e_j} = \varepsilon_i\varepsilon_j 2^{e_i + e_j + 1}$, yielding the sharp inequality $w_\pm((x'_N)^2) \le \frac{w(w+1)}{2}$. For $h = 3$, the multinomial coefficients $1, 3, 6$ have $w_\pm(1) = 1$ and $w_\pm(3) = w_\pm(6) = 2$, yielding the sharp inequality $w_\pm((x'_N)^3) \le w + 2 w(w-1) + 2\binom{w}{3} = \frac{w^3 + 3w^2 - w}{3}$. Solving for $w$ and combining with `GF-47` Lemma 4.1 ($\chi_N \ge \sigma_1$) and Theorem 4.1 completes the general proof.

For the explicit all-$N$ bound on $\alpha = 1/\sqrt{3}$ ($\alpha^2 = 1/3$, $N \ge 5$), set $\beta := x'_N 2^{-N}$. Since $|\alpha - \beta| < 2^{-N}$, we have $|\alpha + \beta| = |2\alpha + (\beta - \alpha)| < \frac{2}{\sqrt{3}} + 2^{-N} \le \frac{2}{\sqrt{3}} + \frac{1}{2} < 2$ for every $N \ge 1$ (equivalently $(3/2)^2 = 9/4 > 4/3$). Hence
```math
\left|\frac{1}{3} - \frac{Y_N}{4^N}\right| = |\alpha - \beta|\,|\alpha + \beta| < 2 \cdot 2^{-N} = \frac{1}{4}\, 2^{-(N-3)},
```
so $C_1 = 3$ and $M = N - 3 \ge 2$ apply directly without invoking the coarser $C_0(\alpha)$ bound. Since $1/\sqrt{3} \in (0, 1)$ and $|\alpha - A_0| \le 1$, we must have $A_0 \in \{0, 1\}$, so $w \le \sigma_1 + 1$. Because the doubling orbit of $1/3$ alternates $1/3, 2/3, 1/3, \dots$, we have $K_{I_2}(1/3; M) = \lceil M / 2 \rceil$ exactly, whence
```math
\frac{(\sigma_1 + 1)(\sigma_1 + 2)}{2} \;\ge\; \frac{w(w + 1)}{2} \;\ge\; w_\pm(Y_N) \;\ge\; \left\lceil\frac{N - 3}{2}\right\rceil - 1 \;\ge\; \frac{N - 5}{2}.
```
Expanding gives $(\sigma_1 + 3/2)^2 \ge (4N - 19)/4$, so $\chi_N(1/\sqrt{3}) \ge \sigma_1(1/\sqrt{3}; N) \ge \frac{-3 + \sqrt{4N - 19}}{2}$ for every $N \ge 5$. $\square$

**Theorem 4.3 (Exact $p$-adic criterion for polynomial signed-digit forcing — why `BC-01`…`BC-07` fail; Paper proof; Finite certificate).** Let $\alpha \in \mathbb{R}$ be an algebraic irrational of degree $d \ge 2$ with primitive minimal polynomial $P(X) = \sum_{h=0}^d A_h X^h \in \mathbb{Z}[X]$ ($\gcd(A_0, \dots, A_d) = 1$, $A_d > 0$). The following are equivalent:

1. There exists a polynomial $Q(X) \in X \mathbb{Z}[X]$ such that $Q(\alpha) \in \mathbb{Q} \setminus \mathbb{Z}[1/2]$ (activating Theorem 4.2).
2. There exists an odd prime $p$ such that $p \mid A_h$ for all $1 \le h \le d$ and $p \nmid A_0$.
3. There exists an odd prime $p$ such that **every** root $\beta \in \overline{\mathbb{Q}}_p$ of $P$ satisfies $|\beta|_p > 1$.

In particular, **every $\mathbb{Z}[1/2]$-algebraic integer** (every $\alpha$ with $A_d = 2^k$, including **all seven algebraic benchmark constants `BC-01`…`BC-07`**: $\sqrt{2}, \sqrt{3}, \sqrt{5}, \varphi, \sqrt[3]{2}, \rho, \sqrt{2} + \sqrt{3}$, as well as every dyadic translate $\alpha - m/2^j$) fails (1)–(3) at every odd prime $p$.

*Proof.* $(2) \Rightarrow (1)$: Set $Q(X) = \sum_{h=1}^d (A_h / p) X^h \in X\mathbb{Z}[X]$; then $Q(\alpha) = -A_0 / p \in \mathbb{Q} \setminus \mathbb{Z}[1/2]$.

$(1) \Rightarrow (3)$: Suppose $Q(\alpha) = r \in \mathbb{Q} \setminus \mathbb{Z}[1/2]$ with $Q \in X\mathbb{Z}[X]$, and pick an odd prime $p$ with $v_p(r) < 0$. For any root $\beta \in \overline{\mathbb{Q}}_p$ of the irreducible polynomial $P$, the $\mathbb{Q}$-embedding $\alpha \mapsto \beta$ sends $Q(\alpha) = r$ to $Q(\beta) = r$. If $|\beta|_p \le 1$, then $Q \in \mathbb{Z}[X]$ forces $|r|_p = |Q(\beta)|_p \le 1$, contradicting $v_p(r) < 0$. Hence $|\beta|_p > 1$ for every root $\beta$ of $P$.

$(3) \Rightarrow (2)$: Write $P(X) = A_0 \prod_{j=1}^d (1 - \beta_j^{-1} X)$ in $\overline{\mathbb{Q}}_p[X]$. Since $|\beta_j^{-1}|_p < 1$ for all $j$, every elementary symmetric polynomial $A_h / A_0$ ($1 \le h \le d$) lies in the maximal ideal of $\mathcal{O}_{\overline{\mathbb{Q}}_p} \cap \mathbb{Q} = \mathbb{Z}_{(p)}$, so $v_p(A_h) > v_p(A_0)$ for all $1 \le h \le d$. Primitivity $\gcd(A_0, \dots, A_d) = 1$ forces $v_p(A_0) = 0$ and $v_p(A_h) \ge 1$ for all $1 \le h \le d$. Finally, if $A_d = 2^k$, no odd prime divides $A_d$, so (2) fails everywhere. $\square$

---

## 5. D5: Exact Remainder Dynamical System $E_{N+1} = 4 E_N - d_{N+1}(4 A_N + d_{N+1})$

Fix a nonsquare integer $D \ge 2$ and define, for every $N \ge 0$,
```math
A_N := \lfloor 2^N \sqrt{D} \rfloor, \qquad E_N := D \cdot 4^N - A_N^2, \qquad d_{N+1} := A_{N+1} - 2 A_N \in \{0, 1\}.
```

### 5.1 Exact dynamics, block iteration, and normalized residual shadowing

**Theorem 5.1 (Exact remainder dynamics & orbit shadowing; Paper proof; Finite certificate).** For every nonsquare $D \ge 2$ and every $N \ge 0$:

1. *(State bounds and exact bit-decision rule)* $1 \le E_N \le 2 A_N$, $d_{N+1} = 1 \iff E_N > A_N$, and
   ```math
   A_{N+1} = 2 A_N + d_{N+1}, \qquad E_{N+1} = 4 E_N - d_{N+1}(4 A_N + d_{N+1}) = \begin{cases} 4 E_N & \text{if } E_N \le A_N, \\ 4(E_N - A_N) - 1 & \text{if } E_N > A_N. \end{cases}
   ```
2. *(Exact $k$-step block iteration)* For every $k \ge 1$, letting $T_{N,k} := A_{N+k} - 2^k A_N = \sum_{j=1}^k d_{N+j} 2^{k-j} \in [0, 2^k - 1]$,
   ```math
   E_{N+k} = 4^k E_N - 2^{k+1} A_N T_{N,k} - T_{N,k}^2.
   ```
3. *(Normalized residual shadowing & integrality-protected threshold)* Set $\theta_N := \{2^N \sqrt{D}\} \in (0, 1)$ and $\xi_N := \frac{E_N}{2 A_N} \in (0, 1]$. Then
   ```math
   \xi_N = \theta_N + \frac{\theta_N^2}{2 A_N}, \qquad 0 < \xi_N - \theta_N < \frac{1}{2 A_N} = O_D(2^{-N}),
   ```
   and **$\xi_N > \frac{1}{2} \iff \theta_N > \frac{1}{2} \iff d_{N+1} = 1$** identically (the positive overshoot $\theta_N^2/(2A_N)$ can NEVER cross $1/2$!). Moreover $\xi_N$ obeys the exact perturbed doubling map
   ```math
   \xi_{N+1} = \begin{cases} 2 \xi_N & \text{if } \xi_N \le 1/2, \\ (2\xi_N - 1) - \dfrac{2\xi_N - 1/2}{2 A_N + 1} & \text{if } \xi_N > 1/2. \end{cases}
   ```
   Consequently, $\sqrt{D}$ is base-$2$ normal $\iff$ $(\xi_N)_{N \ge 0}$ is uniformly distributed in $[0, 1]$, and $D^+(\sqrt{D}; 2) < 1 \iff \liminf_{N \to \infty} \frac{1}{N}\#\{n < N : \frac{1}{2} A_n < E_n < \frac{3}{2} A_n\} > 0$.

*Proof.* (1) $A_N < 2^N\sqrt{D} < A_N + 1 \implies A_N^2 < D\cdot 4^N < A_N^2 + 2A_N + 1 \implies 1 \le E_N \le 2A_N$. Next, $d_{N+1} = 1 \iff (2A_N + 1)^2 < D\cdot 4^{N+1} = 4(A_N^2 + E_N) \iff 4A_N + 1 < 4E_N \iff E_N > A_N$ (since $E_N, A_N \in \mathbb{Z}$). Expanding $E_{N+1} = 4(A_N^2 + E_N) - (2A_N + d_{N+1})^2$ gives the recurrence. (2) Expand $E_{N+k} = 4^k(A_N^2 + E_N) - (2^k A_N + T_{N,k})^2$. (3) $E_N = (2^N\sqrt{D} - A_N)(2^N\sqrt{D} + A_N) = \theta_N(2A_N + \theta_N)$; dividing by $2A_N$ gives $\xi_N = \theta_N + \theta_N^2/(2A_N)$. If $\theta_N < 1/2$, then $E_N < \frac{1}{2}(2A_N + \frac{1}{2}) = A_N + \frac{1}{4}$, so integrality forces $E_N \le A_N$, i.e. $\xi_N \le 1/2$; conversely $\theta_N > 1/2 \implies \xi_N > \theta_N > 1/2$. For the perturbed doubling map, substituting $E_N = 2A_N\xi_N$: if $\xi_N \le 1/2$ ($d_{N+1} = 0$), $\xi_{N+1} = \frac{4E_N}{4A_N} = 2\xi_N$; if $\xi_N > 1/2$ ($d_{N+1} = 1$), $E_{N+1} = 8A_N\xi_N - 4A_N - 1 = 2(2A_N + 1)(2\xi_N - 1) - (4\xi_N - 1)$, so dividing by $2A_{N+1} = 2(2A_N + 1)$ yields $\xi_{N+1} = (2\xi_N - 1) - \frac{2\xi_N - 1/2}{2A_N + 1}$. Since $|\xi_N - \theta_N| = O(2^{-N}) \to 0$, $(\xi_N)$ and $(\theta_N)$ have identical weak limit measures, discrepancy, and $[1/4, 3/4)$ lower density (`CC-04`). $\square$

### 5.2 Exact prime-local valuations, quadratic reciprocity, and Ramanujan–Nagell floor

**Theorem 5.2 (Exact $2$-adic, quadratic-reciprocity, and norm-form invariants of $E_N$; Paper proof; External input for Nagell/Ridout in (4); Finite certificate).** Let $D \ge 2$ be nonsquare, and let $z_N \ge 0$ be the length of the trailing run of `0`s in $d_1, \dots, d_N$ ending at $N$.

1. *(Exact $2$-adic valuation & mod-8 law)* Whenever $d_N = 1$, $E_N \equiv 3 \pmod 4$ (so $v_2(E_N) = 0$); whenever $d_N = 1$ and $N \ge 2$, **$E_N \equiv 7 \pmod 8$**. Consequently, for every $N$ after the first `1`-bit at index $n \ge 2$:
   ```math
   v_2(E_N) = 2 z_N, \qquad \operatorname{odd}(E_N) = E_{N - z_N} \equiv 7 \pmod 8.
   ```
   More generally, $E_N \equiv -A_N^2 \pmod{4^k}$ for every $N \ge k \ge 1$.
2. *(Exact quadratic-reciprocity & ramified-prime laws)* Let $p$ be an odd prime dividing $E_N$:
   - If $p \nmid D$, then $p \nmid A_N$ and **$\left(\frac{D}{p}\right) = +1$**.
     - For $D = 2$: every odd prime $p \mid E_N$ satisfies $p \equiv \pm 1 \pmod 8$, AND for every $N \ge 2$, the number of prime factors $p \equiv 7 \pmod 8$ dividing $E_N$ (counted with multiplicity) is **always odd** (so $E_N$ always has at least one prime factor $p \equiv 7 \pmod 8$).
     - For $D = 3$: every prime $p \ge 5$ dividing $E_N$ satisfies $p \equiv \pm 1 \pmod{12}$.
     - For $D = 5$: every prime $p \notin \{2, 5\}$ dividing $E_N$ satisfies $p \equiv \pm 1 \pmod 5$.
   - If $D$ is squarefree and $p \mid D$ is an odd prime, then **$v_p(E_N) \in \{0, 1\}$** for every $N \ge 0$.
3. *(Two-valued split-prime parabola collapse)* Modulo every odd prime $p \nmid D$, $(A_N \bmod p, E_N \bmod p)$ lies on the parabola $E_N \equiv D\cdot 4^N - A_N^2 \pmod p$; in particular, $p \mid E_N \iff A_N \equiv \pm 2^N r_p \pmod p$ (where $r_p^2 \equiv D \pmod p$).
4. *(Norm-form floor & Ramanujan–Nagell exact minimum for $\sqrt{2}$)* $E_N = -N_{\mathbb{Q}(\sqrt{D})/\mathbb{Q}}(A_N + 2^N\sqrt{D})$. For **every** nonsquare $D \ge 2$ and every $N \ge 1$, $E_N \ne 1$ (since $A_N^2 \equiv -1 \pmod 4$ is impossible). For $D = 2$ and every $N \ge 2$, **$E_N(\sqrt{2}) \ge 7$**, with equality $E_N(\sqrt{2}) = 7$ occurring **exclusively at $N \in \{2, 3, 7\}$** (since $A_N^2 + 7 = 2^{2N+1}$ is the Ramanujan–Nagell equation; Nagell 1948, *External input*). Globally, $E_N(\sqrt{D}) \ge c(D, \varepsilon)\, 2^{(1 - \varepsilon) N}$ for every $\varepsilon > 0$ (Ridout 1957, *External input*).

*Proof.* (1) $E_N = D\cdot 4^N - A_N^2$. If $d_N = 1$, $A_N$ is odd, so $A_N^2 \equiv 1 \pmod 8$; for $N \ge 1$, $4 \mid 4^N$ gives $E_N \equiv 3 \pmod 4$, and for $N \ge 2$, $8 \mid 4^N$ gives $E_N \equiv -1 \equiv 7 \pmod 8$. If $d_N = 0$, Theorem 5.1(1) gives $E_N = 4 E_{N-1}$, multiplying by $4$ and preserving $\operatorname{odd}(E_N)$ while adding $2$ to $v_2(E_N)$. Inducting over the trailing run of $z_N$ zeros gives $v_2(E_N) = 2 z_N$ and $\operatorname{odd}(E_N) = E_{N - z_N} \equiv 7 \pmod 8$.

(2) $p \mid E_N \implies A_N^2 \equiv D\cdot 4^N \pmod p$. If $p \nmid D$, then $p \mid A_N$ would force $p \mid D\cdot 4^N$ (contradiction since $p$ is odd), so $(A_N \cdot 2^{-N})^2 \equiv D \pmod p$, proving $\left(\frac{D}{p}\right) = +1$. For $D = 2$, every odd prime factor of $\operatorname{odd}(E_N)$ is $\equiv 1$ or $7 \pmod 8$, while $\operatorname{odd}(E_N) \equiv 7 \pmod 8$ ($N \ge 2$, since $d_2 = 1$ for $\sqrt{2}$), forcing an odd number of factors $\equiv 7 \pmod 8$. If $D$ is squarefree and odd $p \mid D$ divides $E_N$, then $p \mid A_N^2 \implies p \mid A_N \implies p^2 \mid A_N^2$, whereas $v_p(D\cdot 4^N) = 1$, so $v_p(E_N) = 1$.

(3) Immediate from $E_N = D\cdot 4^N - A_N^2$. (4) At $N \ge 1$, $D\cdot 4^N - A_N^2 = 1 \implies A_N^2 \equiv -1 \pmod 4$, impossible. For $D = 2$, $d_1 = 0, d_2 = 1, E_2 = 7$, so for all $N \ge 2$ we have $\operatorname{odd}(E_N) \equiv 7 \pmod 8 \implies \operatorname{odd}(E_N) \ge 7 \implies E_N \ge 7$. Equality $E_N = 7 \iff A_N^2 + 7 = 2^{2N+1}$ has, by Nagell (1948), only the odd-exponent solutions $2N + 1 \in \{3, 5, 7, 15\}$; $2N + 1 = 3$ gives $A_1 = 1 \ne \lfloor 2\sqrt{2}\rfloor = 2$, leaving exclusively $N \in \{2, 3, 7\}$ ($A_2 = 5, A_3 = 11, A_7 = 181$). Finally, $E_N = \theta_N(2^N\sqrt{D} + A_N) \ge 2^N\sqrt{D}\, \|2^N\sqrt{D}\|$, and Ridout's theorem gives $\|2^N\sqrt{D}\| \ge c'(D, \varepsilon) 2^{-\varepsilon N}$. $\square$

### 5.3 Exact structural barrier: Local-Law Universality

**Theorem 5.3 (Local-Law Universality Barrier for $E_N$; Paper proof; Finite certificate).** Let $D \ge 2$ be squarefree and let $\tilde{d} = (\tilde{d}_j)_{j \ge 1} \in \{0, 1\}^{\mathbb{N}}$ be **ANY** binary digit sequence (defining $\tilde{\alpha} = \lfloor\sqrt{D}\rfloor + \sum_{j \ge 1} \tilde{d}_j 2^{-j}$, $\tilde{A}_N = \lfloor \sqrt{D}\rfloor 2^N + \sum_{j=1}^N \tilde{d}_j 2^{N-j}$, and $\tilde{E}_N := D \cdot 4^N - \tilde{A}_N^2 \in \mathbb{Z}$). Then **verbatim**:

1. $\tilde{E}_{N+1} = 4\tilde{E}_N - \tilde{d}_{N+1}(4\tilde{A}_N + \tilde{d}_{N+1})$ for all $N \ge 0$;
2. $v_2(\tilde{E}_N) = 2 \tilde{z}_N$ and $\tilde{E}_N / 2^{v_2(\tilde{E}_N)} \equiv 7 \pmod 8$ for every $N$ after the first `1`-bit at index $\ge 2$ (whenever $\tilde{E}_N \ne 0$);
3. every odd prime $p \mid \tilde{E}_N$ with $p \nmid D$ satisfies $\left(\frac{D}{p}\right) = +1$, every odd $p \mid D$ has $v_p(\tilde{E}_N) \in \{0, 1\}$, and modulo every odd prime $p \nmid D$, $(\tilde{A}_N \bmod p, \tilde{E}_N \bmod p)$ lies on the same split-prime parabola with $p \mid \tilde{E}_N \iff \tilde{A}_N \equiv \pm 2^N r_p \pmod p$ (where $r_p^2 \equiv D \pmod p$).

*Proof.* Every step of Theorem 5.2(1)–(3) used **exclusively** the polynomial identity $\tilde{E}_N = D\cdot 4^N - \tilde{A}_N^2$ together with $\tilde{A}_{N+1} = 2\tilde{A}_N + \tilde{d}_{N+1}$, and **never** used the inequality $1 \le E_N \le 2 A_N$! (Verified in `scripts/phase27_algebraic_quadratic.py` on periodic $1/3$, sparse $K_2$ witness $\sum 2^{-2^k}$, and Champernowne prefixes.) $\square$

**Diagnosis.** Theorem 5.3 proves why the recurrence, $2$-adic valuation, mod-$8$, quadratic-reciprocity, and split-prime parabola laws of Theorem 5.2(1)–(3) leave the long-term orbit measures of $\xi_N$ completely unconstrained: they are algebraic consequences of $D\cdot 4^N - \tilde{A}_N^2$ satisfied by **every** real number (normal, periodic, or in $K_2$). The **sole** constraint isolating $\sqrt{D}$ is the global Archimedean sandwich $1 \le E_N \le 2 A_N$ across all $N \ge 0$ (which forces $E_N = O(2^N)$ rather than $\Theta(4^N)$ and couples $d_{N+1}$ to the global norm-form threshold $E_N > A_N$).

---

## 6. D6: Pell–Ostrowski Numeration for $\sqrt{2}$ and Universal Ostrowski Discrepancy Criteria

### 6.1 Exact Pell–Ostrowski numeration, nearest-integer sandwich, and criterion for $\sqrt{2}$

Let $(P_j)_{j \ge 0}$ be the Pell numbers ($P_0 = 0, P_1 = 1, P_{j+1} = 2 P_j + P_{j-1}$: $0, 1, 2, 5, 12, 29, 70, \dots$), let $(H_j)_{j \ge 0}$ be the half-companion Pell numbers ($H_0 = 1, H_1 = 3, H_{j+1} = 2 H_j + H_{j-1}$: $1, 3, 7, 17, 41, 99, \dots$, so $H_{j-1} = P_{j-1} + P_j$), and let $\delta = 1 + \sqrt{2}$, $\bar{\delta} = 1 - \sqrt{2} = -\delta^{-1}$. Then $H_{j-1} - P_j\sqrt{2} = \bar{\delta}^j = (-1)^j \delta^{-j}$ for every $j \ge 1$.

By Ostrowski's theorem (1922) for $\{\sqrt{2}\} = \sqrt{2} - 1 = [0; \overline{2}]$, every integer $M \ge 1$ has a **unique** canonical **Pell–Ostrowski representation**
```math
M = \sum_{j \ge 1} c_j P_j, \qquad c_1 \in \{0, 1\},\quad c_j \in \{0, 1, 2\}\ (j \ge 2),\quad c_j = 2 \implies c_{j-1} = 0.
```
Write $k_{\mathrm{Pell}}(M) := \min\{j \ge 1 : c_j \ne 0\}$ for its least nonzero Pell–Ostrowski index.

**Theorem 6.1 (Pell–Ostrowski sandwich, parity readout, and discrepancy criterion for $\sqrt{2}$; Paper proof; Finite certificate).** For every positive integer $M \ge 1$, letting $k = k_{\mathrm{Pell}}(M) \ge 1$:

1. *(Exact nearest-integer sandwich & disjoint sub-bands)*
   ```math
   \delta^{-(k + 1)} \;<\; \|M\sqrt{2}\| \;<\; \delta^{-(k - 1)}, \qquad \delta = 1 + \sqrt{2}.
   ```
   Moreover, for every $k \ge 2$, the two nonzero leading digits $c_k \in \{1, 2\}$ partition $(\delta^{-(k+1)}, \delta^{-(k-1)})$ **disjointly** at $\sqrt{2}\,\delta^{-k}$:
   ```math
   c_k = 1 \implies \delta^{-(k+1)} < \|M\sqrt{2}\| < \sqrt{2}\,\delta^{-k}, \qquad
   c_k = 2 \implies \sqrt{2}\,\delta^{-k} < \|M\sqrt{2}\| < \delta^{-(k-1)}.
   ```
2. *(Exact floor & binary digit parity formula)* For every $M \ge 1$,
   ```math
   \lfloor M\sqrt{2} \rfloor = \sum_{j \ge 1} c_j H_{j-1} - \mathbf{1}_{k_{\mathrm{Pell}}(M)\text{ even}}.
   ```
   Since every $H_{j-1}$ is odd ($H_{j+1} \equiv H_{j-1} \pmod 2$), the $(n+1)$-st fractional binary digit $d_{n+1}(\sqrt{2}) = \lfloor 2^{n+1}\sqrt{2} \rfloor \bmod 2$ ($n \ge 0$) is given by
   ```math
   d_{n+1}(\sqrt{2}) \equiv \left(\sum_{j \ge 1} c_j(2^{n+1})\right) + \mathbf{1}_{k_{\mathrm{Pell}}(2^{n+1})\text{ even}} \pmod 2.
   ```
3. *(Exact Pell–Ostrowski discrepancy/transition criterion for $\sqrt{2}$ — analogue of `CC-07`)*
   ```math
   D^+(\sqrt{2}; 2) < 1 \iff \exists K \ge 1,\ \exists \gamma > 0 \text{ such that } \liminf_{N \to \infty} \frac{1}{N} \#\bigl\{0 \le n < N : k_{\mathrm{Pell}}(2^n) \le K\bigr\} \ge \gamma.
   ```
   Every binary transition ($\|2^n\sqrt{2}\| \ge 1/4$) forces $k_{\mathrm{Pell}}(2^n) \le 2$ (since $\delta^{-2} = 3 - 2\sqrt{2} < 1/4$), so if the condition holds for ANY $K \ge 1$, it already holds at **$K = 2$**. Here $K_{\min} = 2$ is minimal for the **sandwich implication** ($\|2^n\sqrt{2}\| \ge 1/4 \implies k_{\mathrm{Pell}}(2^n) \le K$), since transitions with $k_{\mathrm{Pell}}(2^n) = 2$ genuinely occur (e.g. $n = 2$, where $2^2 = 2 P_2$ and $\|4\sqrt{2}\| = 6 - 4\sqrt{2} > 1/4$; certified in `verify_d6`); we do not claim that the equivalence criterion itself fails at $K = 1$. *(Indexing reconciliation: $k_{\mathrm{Pell}}(M) \ge 1$ is **1-based** on $(P_1, P_2, \dots)$, whereas Theorem 6.2's general Ostrowski index $k_{\{\sqrt{2}\}}(M) \ge 0$ is **0-based** on $(q_0, q_1, \dots) = (P_1, P_2, \dots)$, so $k_{\mathrm{Pell}}(M) = k_{\{\sqrt{2}\}}(M) + 1$ identically; thus $K_{\min} = 2$ here and $K_{\min}(\sqrt{2}) = 1$ in Theorem 6.2(2) express the exact same condition $k_{\mathrm{Pell}}(2^n) \le 2 \iff k_{\{\sqrt{2}\}}(2^n) \le 1$.)*

*Proof.* Set $Z(M) = \sum_{j \ge k} c_j H_{j-1} \in \mathbb{Z}$. Summing $H_{j-1} - P_j\sqrt{2} = \bar{\delta}^j$ yields $Z(M) - M\sqrt{2} = \bar{\delta}^k S$, where $S := c_k + \sum_{r \ge 1} c_{k+r} (-\delta^{-1})^r$.

Because $c_k \ge 1$, the legality rule $c_{k+1} = 2 \implies c_k = 0$ forces **$c_{k+1} \le 1$**. Using $\delta^{-2} + 2\delta^{-1} = 1$ (so $\frac{2\delta^{-2}}{1 - \delta^{-2}} = \delta^{-1}$ and $\frac{2\delta^{-3}}{1 - \delta^{-2}} = \delta^{-2}$) and finiteness of the sum (making all bounds strict):
- Lower bound: $S > c_k - \delta^{-1} - 2\sum_{m \ge 1} \delta^{-(2m+1)} = c_k - \delta^{-1} - \delta^{-2} = (c_k - 1) + \delta^{-1}$. Thus $S > \delta^{-1}$ when $c_k = 1$, and $S > 1 + \delta^{-1} = \sqrt{2}$ when $c_k = 2$.
- Upper bound: $S < c_k + 2\sum_{m \ge 1} \delta^{-2m} = c_k + \delta^{-1}$. Thus $S < 1 + \delta^{-1} = \sqrt{2}$ when $c_k = 1$, and $S < 2 + \delta^{-1} = \delta$ when $c_k = 2$.

Now check wrap-around for $|Z(M) - M\sqrt{2}| = \delta^{-k} S$:
- For $k \ge 2$: $\delta^{-k} S < \delta^{-k} \cdot \delta = \delta^{-(k-1)} \le \delta^{-1} < 1/2$, so $Z(M)$ is the unique nearest integer to $M\sqrt{2}$, giving both the universal sandwich and the disjoint sub-bands at $\sqrt{2}\delta^{-k}$.
- For $k = 1$: $c_1 = 1$ is forced, so $\delta^{-2} < |Z(M) - M\sqrt{2}| < \delta^{-1}\sqrt{2} = 2 - \sqrt{2} < 1$. Even if $Z(M) - M\sqrt{2}$ wraps past $1/2$, $1 - |Z(M) - M\sqrt{2}| > \sqrt{2} - 1 = \delta^{-1} > \delta^{-2}$, so $\delta^{-2} < \|M\sqrt{2}\| \le 1/2 < 1 = \delta^{0}$.

For (2), $|Z(M) - M\sqrt{2}| \in (0, 1)$ for every $M \ge 1$ with sign $(-1)^k$: if $k$ is odd then $M\sqrt{2} \in (Z(M), Z(M) + 1)$ so $\lfloor M\sqrt{2} \rfloor = Z(M)$; if $k$ is even then $M\sqrt{2} \in (Z(M) - 1, Z(M))$ so $\lfloor M\sqrt{2} \rfloor = Z(M) - 1$. Reducing mod $2$ using $H_{j-1} \equiv 1 \pmod 2$ gives the binary digit parity formula.

For (3), combine (1) with `CC-04` ($D^+(\sqrt{2}; 2) < 1 \iff \liminf_N \frac{1}{N}\#\{n < N : \|2^n\sqrt{2}\| \ge 1/4\} > 0$): if $\|2^n\sqrt{2}\| \ge 1/4$, then $\delta^{-(k-1)} > 1/4 \implies k - 1 < \log_\delta 4 \approx 1.573 \implies k \le 2$. Conversely, if $k_{\mathrm{Pell}}(2^n) \le K$ on lower density $\ge \gamma$, then $\|2^n\sqrt{2}\| > \delta^{-(K+1)}$ on those $n$; choosing $m \ge 0$ with $2^{-(m+2)} \le \delta^{-(K+1)}$, every such $n$ triggers a transition at some $n + j$ ($0 \le j \le m$), giving transition lower density $\ge \gamma / (m + 1) > 0$ and $D^+(\sqrt{2}; 2) < 1$. $\square$

### 6.2 Universal Ostrowski discrepancy criterion for EVERY quadratic irrational $\sqrt{D}$ and EVERY base $b \ge 2$

**Theorem 6.2 (Universal Ostrowski sandwich & all-base discrepancy criterion; Paper proof; Finite certificate).** Let $\alpha \in \mathbb{R} \setminus \mathbb{Q}$ be **any** irrational number with fractional part $\{\alpha\} = [0; a_1, a_2, \dots]$, convergents $p_n/q_n$ ($q_0 = 1, p_0 = 0; q_1 = a_1, p_1 = 1$), and approximation errors $\theta_n := q_n\{\alpha\} - p_n = (-1)^n |\theta_n|$ ($|\theta_{-1}| := 1$). For every $M \ge 1$, let $M = \sum_{j \ge 0} c_{j+1} q_j$ be its unique canonical Ostrowski $\{\alpha\}$-representation ($0 \le c_1 < a_1$; $0 \le c_{j+1} \le a_{j+1}$ for $j \ge 1$; $c_{j+1} = a_{j+1} \implies c_j = 0$) and let $k_{\{\alpha\}}(M) := \min\{j \ge 0 : c_{j+1} \ne 0\}$.

1. *(Universal two-sided nearest-integer sandwich & exact floor formula)* For EVERY $M \ge 1$, setting $k = k_{\{\alpha\}}(M) \ge 0$:
   ```math
   |\theta_{k+1}| \;<\; \|M\alpha\| \;<\; |\theta_{k-1}|, \qquad
   \lfloor M\{\alpha\} \rfloor = \sum_{j \ge 0} c_{j+1} p_j - \mathbf{1}_{k\text{ odd}}.
   ```
   *(Specialization to `CC-07`: for $\varphi$, $\{\varphi\} = [0; \overline{1}]$ has $a_1 = 1 \implies c_1 = 0$ always, so $q_j = F_{j+1}$ ($j \ge 1$), $k_{\mathrm{Zeck}}(M) = k_{\{\varphi\}}(M) + 1 \ge 2$, $|\theta_j| = \varphi^{-(j+1)}$, recovering `CC-07`'s bounds $\varphi^{-(k_{\mathrm{Zeck}}+1)} \le \|M\varphi\| \le \varphi^{1-k_{\mathrm{Zeck}}}$ with strict inequalities!)*
2. *(Universal binary discrepancy criterion — all $\sqrt{D}$)* Since $|\theta_n| \to 0$ strictly monotonically,
   ```math
   D^+(\alpha; 2) < 1 \iff \exists K \ge 0,\ \exists \gamma > 0 \text{ such that } \liminf_{N \to \infty} \frac{1}{N} \#\bigl\{0 \le n < N : k_{\{\alpha\}}(2^n) \le K\bigr\} \ge \gamma,
   ```
   with smallest sandwich-implied transition cutoff $K_{\min}(\alpha) := \max\{k \ge 0 : |\theta_{k-1}| > 1/4\}$ in **0-based** Ostrowski indexing (explicitly $K_{\min}(\sqrt{2}) = 1$ [equivalent to 1-based Pell $k_{\mathrm{Pell}} = k_{\{\sqrt{2}\}} + 1 \le 2$], $K_{\min}(\sqrt{3}) = 2$, $K_{\min}(\sqrt{5}) = 0$, $K_{\min}(\varphi) = 2$ [equivalent to Zeckendorf $k_{\mathrm{Zeck}} = k_{\{\varphi\}} + 1 \le 3$]). For every quadratic $\sqrt{D} = [a_0; \overline{a_1, \dots, a_L}]$, the errors satisfy exact Floquet/Pell scaling $|\theta_{mL + r}| = \eta_D^{-m} |\theta_r|$.
3. *(Exact extension to EVERY integer radix $b \ge 2$)* Let $F_b := \{j / (b - 1) : 0 \le j \le b - 2\}$ be the $b - 1$ fixed points of $T_b(t) = b t \bmod 1$ on $\mathbb{T}$. Then
   ```math
   D^+(\alpha; b) < 1 \iff \forall j \in \{0, \dots, b - 2\},\ \exists K_j \ge 0,\ \exists \gamma_j > 0 \text{ s.t. } \liminf_{N \to \infty} \frac{1}{N} \#\bigl\{0 \le n < N : k_{\{\alpha - j/(b-1)\}}(b^n) \le K_j\bigr\} \ge \gamma_j.
   ```

*Proof.* (1) Use the fundamental continued-fraction recursion $|\theta_{m-1}| - |\theta_{m+1}| = a_{m+1}|\theta_m|$ ($m \ge 1$), which telescopes to $\sum_{j=0}^{\infty} a_{n+2j+2}|\theta_{n+2j+1}| = |\theta_n|$ for all $n \ge 0$, and $\sum_{j=1}^{\infty} a_{2j+1}|\theta_{2j}| = |\theta_1| = 1 - a_1\{\alpha\}$. With $Z(M) = \sum_{j \ge k} c_{j+1} p_j$, $(-1)^k(M\{\alpha\} - Z(M)) = c_{k+1}|\theta_k| - c_{k+2}|\theta_{k+1}| + c_{k+3}|\theta_{k+2}| - \cdots$. Since $c_{k+1} \ge 1$, Ostrowski legality forces $c_{k+2} \le a_{k+2} - 1$; dropping positive tail terms and using finiteness gives
```math
(-1)^k(M\{\alpha\} - Z(M)) > |\theta_k| - (a_{k+2} - 1)|\theta_{k+1}| - \sum_{j=1}^{\infty} a_{k+2j+2}|\theta_{k+2j+1}| = |\theta_k| - (|\theta_k| - |\theta_{k+1}|) = |\theta_{k+1}|.
```
Dropping negative tail terms gives, for $k \ge 1$, $(-1)^k(M\{\alpha\} - Z(M)) < \sum_{j=0}^{\infty} a_{k+2j+1}|\theta_{k+2j}| = |\theta_{k-1}|$, and for $k = 0$ (where $c_1 \le a_1 - 1$), $M\{\alpha\} - Z(M) < (a_1 - 1)\{\alpha\} + (1 - a_1\{\alpha\}) = 1 - \{\alpha\}$. Check wrap-around:
- For $k \ge 2$: $|\theta_{k-1}| \le |\theta_1| = 1 - a_1\{\alpha\} < 1/2$ (whether $a_1 = 1$, where $\{\alpha\} > 1/2$, or $a_1 \ge 2$, where $\{\alpha\} < 1/2$), so $Z(M)$ is the unique nearest integer.
- For $k = 1$: $1 - |M\{\alpha\} - Z(M)| > 1 - \{\alpha\} \ge |\theta_1| > |\theta_2|$, so $|\theta_2| < \|M\alpha\| < |\theta_0|$.
- For $k = 0$: $1 - (M\{\alpha\} - Z(M)) > \{\alpha\} = |\theta_0| > |\theta_1|$, so $|\theta_1| < \|M\alpha\| \le 1/2 < 1 = |\theta_{-1}|$.

In all cases $|M\{\alpha\} - Z(M)| \in (0, 1)$ with sign $(-1)^k$, yielding the exact floor formula immediately.

(2) Identical to Theorem 6.1(3) using $|\theta_n| \to 0$.

(3) By compactness of probability measures on $\mathbb{T}$, $D^+(\alpha; b) = 1$ holds if and only if some subsequence of empirical orbit measures $\mu_{N_r}$ converges weakly on $\mathbb{T}$ to a single Dirac mass $\delta_c$ (since a probability measure $\mu$ on $\mathbb{T}$ has extreme interval discrepancy $1$ iff $\mu = \delta_c$ for some $c \in \mathbb{T}$). Every weak limit of empirical $T_b$-orbit measures is $T_b$-invariant, so $T_b(c) = c$, i.e. $c \in F_b = \{j/(b-1) : 0 \le j \le b - 2\}$. Thus $D^+(\alpha; b) < 1 \iff$ for every $c \in F_b$, $\delta_c$ is NOT a weak limit point of $(\mu_N)$ $\iff$ for every $c \in F_b$, there exist $\varepsilon_c, \gamma_c > 0$ with $\liminf_N \frac{1}{N}\#\{n < N : \|b^n(\alpha - c)\| \ge \varepsilon_c\} \ge \gamma_c$. Applying part (1)'s two-sided Ostrowski sandwich to the irrational $\alpha - c$ ($c = j/(b-1)$) for each $0 \le j \le b - 2$ yields the equivalence. $\square$

### 6.3 Unbuilt Lean 4 specification blueprint for Track H4 (`PellOstrowskiOrbit.lean`)

Mirroring [`NormalityChecker/GoldenOrbit.lean`](../../NormalityChecker/GoldenOrbit.lean) (`CC-07`), the following **unbuilt specification blueprint** (statement sketches only, not yet compiled with `lake build`; formatted for the repository's Lean 4 `module` system, where `leastPellIndex`, `turnDistance`, `smallPellFrequency`, and `asymptoticDiscrepancy` are placeholder identifiers to be defined or wired to `NormalityChecker` declarations; estimated ~180 lines when completed) outlines the Track H4 target for Theorem 6.1:

```lean
module

-- Unbuilt specification blueprint for Track H4 (`PellOstrowskiOrbit.lean`); statement sketches only.
public import NormalityChecker.ArithmeticCertificate
public import NormalityChecker.FirstFrequency

@[expose] public section
namespace NormalityChecker.PellOstrowski

def pell : ℕ → ℕ | 0 => 0 | 1 => 1 | n + 2 => 2 * pell (n + 1) + pell n
def halfPell : ℕ → ℕ | 0 => 1 | 1 => 3 | n + 2 => 2 * halfPell (n + 1) + halfPell n

def IsPellOstrowskiRep (c : ℕ → ℕ) : Prop :=
  c 1 ≤ 1 ∧ (∀ j ≥ 2, c j ≤ 2) ∧ (∀ j ≥ 2, c j = 2 → c (j - 1) = 0)

theorem pell_binet_error (j : ℕ) (hj : 1 ≤ j) :
    (halfPell (j - 1) : ℝ) - (pell j : ℝ) * Real.sqrt 2 = (1 - Real.sqrt 2) ^ j

-- Placeholder names: `leastPellIndex`, `turnDistance`, `smallPellFrequency`, `asymptoticDiscrepancy`.
theorem pell_ostrowski_bounds {M : ℕ} (hM : 0 < M) :
    (1 + Real.sqrt 2)⁻¹ ^ (leastPellIndex M + 1) < turnDistance ((M : ℝ) * Real.sqrt 2) ∧
    turnDistance ((M : ℝ) * Real.sqrt 2) < (1 + Real.sqrt 2)⁻¹ ^ (leastPellIndex M - 1)

theorem sqrtTwo_discrepancy_iff_small_pell_index :
    asymptoticDiscrepancy (Real.sqrt 2) < 1 ↔
      ∃ K : ℕ, ∃ γ : ℝ, 0 < γ ∧ ∀ᶠ N in atTop, γ ≤ smallPellFrequency K N

end NormalityChecker.PellOstrowski
```

---

## 7. External inputs and hypothesis verification

| External Input | Exact Statement Used | Where Used | Hypotheses Checked |
| --- | --- | --- | --- |
| **Wall (1949)** | Ph.D. thesis, UC Berkeley: rational-affine invariance of base-$b$ normality | §1.1 (reproved self-containedly in Thm 1.1) | Reproved here via Weyl criterion + orthogonal-shift dilation (`Dilation.lean`) |
| **Fatou (1906) / Pólya–Carlson (1921)** | Irrational algebraic power series in $\mathbb{Z}[[w]]$ have $R < 1$ | §2.3 (reproved self-containedly in Thm 2.4(2)) | Reproved here in 4 lines via Cauchy's root bound + Parseval |
| **Ostrowski (1922)** | Existence & uniqueness of canonical Ostrowski $\alpha$-representation | §6.1–§6.2 (Thms 6.1–6.2) | Greedy CF algorithm verified directly in `ostrowski_encode` for all tested $M$ |
| **Nagell (1948)** | $x^2 + 7 = 2^m$ has only the five solutions $m \in \{3, 4, 5, 7, 15\}$ | §5.2 (Thm 5.2(4) uniqueness of $E_N(\sqrt{2}) = 7$ for all $N$) | Applied to $m = 2N + 1$ odd; $N \le 1000$ also checked directly |
| **Ridout (1957)** | Restricted-denominator Roth theorem: $\|2^N\sqrt{D}\| \ge c_\varepsilon 2^{-\varepsilon N}$ | §5.2 (Thm 5.2(4) lower bound $E_N \ge c_\varepsilon 2^{(1-\varepsilon)N}$) | $\sqrt{D}$ algebraic irrational, $b = 2$ fixed |
| **Bugeaud–Evertse (2008)** (`arXiv:0709.1560`, *Acta Arith.* **133**, Thm 3.1) | $\operatorname{nbdc}(N, \xi, b) \ge C(\xi, b)(\log N)^{3/2}(\log\log N)^{-1/2}$ | §4.1–§4.3 (audit table + Thm 4.1 algebraic corollary) | Every real algebraic irrational $\xi$, every integer base $b \ge 2$ |
| **BBCP (2004), Adamczewski–Bugeaud (2007), Bugeaud (2007), Kaneko (2010, 2012, 2015–2022), Vandehey (2018), Stephan (2026, unrefereed preprint), Barnoff–Bright–Shallit (2024)** | Audited in §4.1 literature table and §6 context; **none** used as a dependency in any proof of Thms 1.1–6.2 (except Bugeaud–Evertse in the final display of Thm 4.1) | §4.1, §4.2, §6 | Reading labels `[R]`/`[A]`/`[S]`/`[M]` strictly separated |
| **Repository inputs** | `CC-04`, `CC-07`, `CC-50`, `GF-03`, `GF-04`, `GF-05`, `GF-28`, `GF-40`, `GF-44`, `GF-47`, `GF-50` | §§1–6 | Cited with exact registry identifiers and scope |

---

## 8. Prior art and attribution

Priority claims are provisional (`docs/research-objectives.md`, Rule 5: absence of a literature hit never proves priority).

- **Classical / external results (zero novelty claimed):** Wall's (1949) rational-affine invariance of normality; Fatou's (1906) $R < 1$ theorem for irrational algebraic power series in $\mathbb{Z}[[w]]$; Chebyshev orthogonal polynomials, Stieltjes–Padé continued fractions, and Wallis/Beta moments of $\frac{dt}{\pi\sqrt{t(1-t)}}$; Ostrowski's (1922) numeration system; Nagell's (1948) solution of $x^2 + 7 = 2^m$; Ridout (1957); BBCP (2004); Adamczewski–Bugeaud (2007); Bugeaud (2007); Bugeaud–Evertse (2008); Kaneko (2010, 2012, 2015–2022); Vandehey (2018); Barnoff–Bright–Shallit (2024, finite-state computation of base-$b$ digits of quadratic irrationals from Ostrowski representations); Stephan (2026, unrefereed preprint).
- **Repository contributions in this note:**
  1. Unified rational-affine invariance taxonomy (including the Baire-category proof for disjunctivity and subsequence orthogonal-shift / measure-level Bessel proof for $D^- = 0$, alongside explicit certified counterexamples for simple normality, $D_\infty$, $D^+ < 1$, $K_b$, $\sigma_1$, $\chi_N$) and unbuilt Lean 4 specification blueprint for Track H4 Priority #7 (§1).
  2. Complete Pell-family carried-complexity & dynamic-$k(P)$ barrier, elementary power-of-2 classification for $D \in \{2, 3, 5\}$, optimal integer Möbius branch-point bound $R_w \le 1/2$ (unique up to $w \mapsto -w$), and quantitative application of the Fatou–Parseval wall to all irrational algebraic series in $\mathbb{Z}[[w]]$ (§2).
  3. Exact structural diagnosis contrasting $\sqrt{2}$'s arcsine/Chebyshev Hankel determinants ($\det H_r = 2^{-(2r-1)(r-1)}$, zero odd-prime poles, exact recovery of dual Pell convergents $D q_{2r}/p_{2r}$, rational-transform prime-set obstruction in $\mathbb{Q}(\alpha)$) with `GF-50`'s prime-centered BBP Hankel determinant for $\ln 2$ (§3).
  4. The two-sided signed-digit discrepancy sandwich $2|\sigma_1/N - 1/3| - 2/N \le D_N(x; 2) \le \max(2/3, 1 - (\sigma_1 - 1)/N)$ (Thm 4.1), the zero-external-input `GF-44` proof of Kaneko-type $\Omega(N^{1/d})$ signed-digit & transition bounds giving the unconditional constant $1$ for $1/\sqrt{3}, 1/\sqrt{5}$ (provisional comparison against the constant $1/\sqrt{2}$ reported for Kaneko 2010/2012 in secondary sources `[A/S]`, pending primary-text `[R]` verification) and explicit bounds on $\sqrt{2}/3, \sqrt{2}/17, \sqrt{2}+1/3, 1/\sqrt[3]{3}$ (Thm 4.2), and the exact $p$-adic polynomial forcing criterion classifying why all seven algebraic integers `BC-01`…`BC-07` fail (Thm 4.3).
  5. Exact $2$-adic / mod-8 / quadratic-reciprocity invariants and the Local-Law Universality Barrier for the remainder dynamical system $E_{N+1} = 4E_N - d_{N+1}(4A_N + d_{N+1})$ (§5).
  6. Exact Pell–Ostrowski sandwich with disjoint $c_k \in \{1, 2\}$ sub-bands, binary digit parity readout, and discrepancy criterion for $\sqrt{2}$ with smallest sandwich-implied transition cutoff $K_{\min} = 2$ in 1-based Pell indexing (equivalent to 0-based Ostrowski $K_{\min}(\sqrt{2}) = 1$) (Thm 6.1), together with the Universal Ostrowski Sandwich and all-base ($b \ge 2$) fixed-point Ostrowski discrepancy criterion for every irrational $\alpha$ (Thm 6.2).

---

## 9. Standing objectives advanced

| Result | Objective (`docs/research-objectives.md`) |
| --- | --- |
| Thm 1.1, Prop. 1.2 (§1) | **3 & 4** (exact invariance vs non-invariance map for quadratic fields; unbuilt Lean 4 specification blueprint for Track H4 Priority #7) |
| Thms 2.1–2.4, Prop. 2.2 (§2) | **4** (excludes ALL Pell-binomial, Pell-Catalan, Euler/Möbius-transformed, and irrational algebraic $\mathbb{Z}[[w]]$ series from subexponential-mass / sublinear-width transfers) |
| Thms 3.1–3.4 (§3) | **4** (exact moment-matrix diagnosis showing why arcsine/Chebyshev Hankel matrices lack `GF-50`'s odd-prime pole mechanism and collapse to Pell Padé approximants) |
| Thms 4.1–4.3 (§4) | **3 & 4** (universal two-sided $\sigma_1$–$D_N$ sandwich; unconditional self-contained $\Omega(\sqrt{N})$ transition/$\sigma_1$ bounds for $1/\sqrt{3}, 1/\sqrt{5}, \sqrt{2}/17, \sqrt{2}/3$ and $\Omega(N^{1/3})$ for $1/\sqrt[3]{3}$; exact $p$-adic barrier explaining why `BC-01`…`BC-07` escape polynomial forcing; primary-source audit & benchmark flags) |
| Thms 5.1–5.3 (§5) | **3 & 4** (exact prime-local/QR invariants of $E_N$; Local-Law Universality Barrier proving the local/QR laws of Thm 5.2(1)–(3) alone cannot constrain orbit measures of $\sqrt{D}$) |
| Thms 6.1–6.2 (§6) | **3** (exact arithmetic equivalence for $D^+(\sqrt{2}; 2) < 1$ via Pell–Ostrowski indices with 1-based $K_{\min} = 2$ / 0-based $K_{\min}(\sqrt{2}) = 1$, extended to every irrational $\alpha$ and every base $b \ge 2$) |

---

## 10. Reproduction, exact finite certificates, and isolated finite measurements

Run on Windows (standard library only, no WSL):

```sh
python -B scripts/phase27_algebraic_quadratic.py
```

Exits `0` in ~2.1 s with **57,202 verified assertions** (**57,132 `[exact]`** + **70 `[encl]`**), AST-verified **zero-float clean** across all **36** audited top-level functions (plus module-level statements, excluding only the isolated `run_isolated_finite_measurements`):

| Section | `[exact]` Checks | `[encl]` Checks | What Is Certified |
| --- | ---: | ---: | --- |
| **D1** | `70` | `0` | Exact periodic orbits, $f_1$, and $D_\infty$ for $1/3, 1, 1/7, 10/21$; exact $1024$-bit irrational Kempner-perturbed witness $1/3 + \Lambda$ ($\Lambda = \text{BC-45} - 1/2$); minimal polynomials, $\mathbb{Z}[1/2]$-integrality, and Kaneko prime tests across 19 representatives of $\mathbb{Q}(\sqrt{2}), \mathbb{Q}(\sqrt{3}), \mathbb{Q}(\sqrt{5})$ |
| **D2** | `968` | `70` | Pell solutions ($D \in \{2,3,5,6,7,10,11,13\}$, $k \le 12$); $>50$-bit exact rational enclosures (`[encl]`) for BOTH Pell-binomial ($18$ enclosures + $18$ width checks) and Pell-Catalan ($17$ enclosures + $17$ width checks) series ($D \in \{2,3,5\}$, $k \le 6$); power-of-2 classification ($k \le 40$) & $D=5$ mod-4 invariant ($k \le 50$); Kummer $v_2(\binom{2n}{n}) = s_2(n)$ ($n \le 250$); quadratic width $W_{U, B_k}(120) > 3 W_{U, B_k}(60)$; Euler and optimal balanced Möbius series identities through degree $40$ |
| **D3** | `472` | `0` | Pure $2$-power denominators of $m_n$ ($n \le 40$); exact Bareiss Hankel determinants $\det H_r$, $\det H_r^{(1)}$, $\det H_r^{(\mathrm{Cat})}$, $\det(C_{i+j+1})$ ($r \le 12$); Chebyshev orthogonality ($j, k \le 10$); $Q_{r-1}(z) = 2 U_{r-1}(2z-1)$ ($r \le 10$); exact Padé–Pell recovery for $D \in \{2,3,5\}$ ($r \le 12$) and exact $\mathbb{Q}(\sqrt{2})$ remainder $T_r(3)\sqrt{2} - 4U_{r-1}(3) = \sqrt{2}(3-2\sqrt{2})^r$; prime-local contrast vs `GF-50` $\ln 2$ Hankel ($p \le 29$); exact arcsine tail recurrence $T_M^{(\mathrm{arc})}(1/2)$ ($M \le 20$) |
| **D4** | `4,251` | `0` | Exact `GF-44` orbit densities $0 < c(A/q) \le 1/2$ for all coprime $A/q$ ($3 \le q \le 55$ odd) and $c(2/q^2)$ ($q \le 99$ odd, certifying $c(2/289) = 23/68$); sharp $w_\pm(x^2) \le w(w+1)/2$ ($x \le 2000$) and $w_\pm(x^3) \le (w^3+3w^2-w)/3$ ($x \le 500$); exact tail-constrained DP checks of `GF-44` & our two-sided sandwich; exact Theorem 4.2 explicit bound $(\sigma_1+1)(\sigma_1+2) \ge N-5$ and $2/\sqrt{3} + 2^{-N} < 2$ check on $1/\sqrt{3}$ for all $5 \le N \le 64$ and $N \in \{128, 256, 512\}$; quadratic bounds on $1/\sqrt{3}, 1/\sqrt{5}, \sqrt{2}/3, \sqrt{2}/5, \sqrt{2}/17, \sqrt{2}+1/3$ at $N \in \{64, 128, 256, 512\}$ and cubic $1/\sqrt[3]{3}$ at $N \in \{64, 128, 256\}$; algebraic-integer check across all 7 benchmark constants `BC-01`…`BC-07` |
| **D5** | `29,342` | `0` | Exact $(A_N, E_N, d_{N+1})$ dynamics ($D \in \{2,3,5\}$ to $N = 1000$; $D \in \{6,7,10\}$ to $N = 300$); exact `Fraction` check of BOTH branches ($\xi_N \le 1/2$ and $\xi_N > 1/2$) of Theorem 5.1(3)'s perturbed doubling map across $300$ steps per $D \in \{2,3,5,6,7,10\}$ ($1,800$ step checks + $6$ branch-coverage checks); $k$-step block identity ($k \le 8$); $v_2(E_N) = 2 z_N$ and $\operatorname{odd}(E_N) \equiv 7 \pmod 8$; deterministic exact prime factorization & QR checks ($N \le 55$), odd count of $p \equiv 7 \pmod 8$ ($D = 2$), ramified $v_p \in \{0, 1\}$; Ramanujan–Nagell exact hits $E_N(\sqrt{2}) = 7 \iff N \in \{2,3,7\}$ ($N \le 1000$); Local-Law Universality Barrier on periodic $1/3$, sparse $K_2$, and Champernowne sequences |
| **D6** | `22,028` | `0` | Pell–Ostrowski Binet error, oddness of $H_{j-1}$, exact sandwich $\delta^{-(k+1)} < \|M\sqrt{2}\| < \delta^{-(k-1)}$, disjoint sub-bands at $\sqrt{2}\delta^{-k}$, and floor formula ($1 \le M \le 2000$); binary digit parity readout, $K_{\min} = 2$ transition check, and non-vacuity of $k_{\mathrm{Pell}}(2^n) = 2$ transitions ($2^n, n \le 400$); Universal Ostrowski sandwich & floor formula across $D \in \{2,3,5,6,7,10,11,13\}$ ($1 \le M \le 300$, $2^n$ for $n \le 150$); exact `CC-07` $\varphi$ specialization ($M \le 300$); base-3 fixed-point translate $\sqrt{2} - 1/2$ ($3^n, n \le 50$) |
| **AST** | `1` | `0` | Automated AST self-audit confirming zero `float`/`complex` literals, zero `/` or `/=` true-division, zero negative `**`, zero `float`/`complex`/`round`/2-arg `pow` calls, and `math.*` restricted to `{floor, isqrt, comb, gcd, lcm}` across all **36** audited top-level functions and module-level statements |
| **TOTAL** | **`57,132`** | **`70`** | **`57,202` total checks; exit code `0`** |

**Isolated `[finite]` measurements (bear on NO asymptotic limit):**
- *Pell–Ostrowski least-index counts for $\sqrt{2}$ on $0 \le n < 2000$:* $P(k_{\mathrm{Pell}}(2^n) \le K) = 0.4090, 0.7375, 0.8800, 0.9570, 0.9950, 1.0000$ for $K = 1, 2, 3, 4, 6, 8$ ($\max_{n < 2000} k_{\mathrm{Pell}}(2^n) = 8$).
- *Binary prefixes at $N = 2048$:* $(f_1, \chi_N/N, \sigma_1/N) = (0.5088, 0.4814, 0.3237)$ for $\sqrt{2}$; $(0.5044, 0.5176, 0.3369)$ for $\sqrt{2}/3$; $(0.5176, 0.5254, 0.3491)$ for $\sqrt{2} + 1/3$; $(0.4980, 0.4937, 0.3408)$ for $1/\sqrt{3}$; $(0.4990, 0.5132, 0.3394)$ for $1/\sqrt{5}$.

---

## 11. Open questions

1. **Polynomial-order signed-digit / transition lower bound for algebraic integers (`BC-01`…`BC-07`):** Prove $\sigma_1(\sqrt{2}; N) \gg N^\delta$ (equivalently $\chi_N(\sqrt{2}) \gg N^\delta$ by `GF-47` Lemma 4.1) for any $\delta > 0$, breaking past Bugeaud–Evertse (2008)'s $(\log N)^{3/2}(\log\log N)^{-1/2}$ without the $p$-adic polynomial forcing hypothesis of Theorem 4.3.
2. **Pell–Ostrowski positive lower density for $\sqrt{2}$:** Prove $\liminf_{N \to \infty} \frac{1}{N}\#\{n < N : k_{\mathrm{Pell}}(2^n) \le 2\} > 0$ (which is equivalent to $D^+(\sqrt{2}; 2) < 1$ by Theorem 6.1(3), paralleling `CC-07` for $\varphi$).
3. **Archimedean coupling in the remainder system $E_N$:** Establish any non-trivial global consequence of the Archimedean sandwich $1 \le E_N \le 2 A_N$ for the orbit distribution of $\xi_N = E_N / (2 A_N)$ (e.g. $\liminf \frac{1}{N}\#\{n < N : \frac{1}{2}A_n < E_n < \frac{3}{2}A_n\} > 0$), overcoming the Local-Law Universality Barrier of Theorem 5.3.
4. **Sharp optimal `GF-44` orbit constant in $\mathbb{Q}(\sqrt{2})$:** Determine $\sup\{c(2 a^2 / q^2) : a \ge 1, q \ge 3\text{ odd}, \gcd(a, q) = 1\}$ (we certified $23/68 > 1/3$ at $q = 17$, giving $\chi_N(\sqrt{2}/17) \ge (\sqrt{23/34} - o(1))\sqrt{N}$; is the supremum strictly below $1/2$?).
5. **Track H4 Lean 4 formalization:** Formalize `normal_affine_rat_iff` / `quadratic_field_normal_iff` (§1.4, Priority #7) and `PellOstrowskiOrbit.lean` (§6.3) in `NormalityChecker/`.

---

## References

- B. Adamczewski and Y. Bugeaud, On the complexity of algebraic numbers I. Expansions in integer bases, *Ann. of Math.* (2) **165** (2007), no. 2, 547–565.
- D. H. Bailey, J. M. Borwein, R. E. Crandall, and C. Pomerance, On the binary expansions of algebraic numbers, *J. Théor. Nombres Bordeaux* **16** (2004), no. 3, 487–518.
- A. Barnoff, C. Bright, and J. O. Shallit, Computing the base-$b$ representation of quadratic irrationals using automata, arXiv:2405.02727 (2024).
- Y. Bugeaud, On the $b$-ary expansion of an algebraic number, *Rend. Sem. Mat. Univ. Padova* **118** (2007), 217–233.
- Y. Bugeaud, *Distribution Modulo One and Diophantine Approximation*, Cambridge Tracts in Math. **193**, Cambridge Univ. Press, 2012.
- Y. Bugeaud and J.-H. Evertse, On two notions of complexity of algebraic numbers, *Acta Arith.* **133** (2008), 221–250 (arXiv:0709.1560).
- P. Fatou, Séries trigonométriques et séries de Taylor, *Acta Math.* **30** (1906), 335–400.
- H. Kaneko, On the binary digits of algebraic numbers, *J. Aust. Math. Soc.* **89** (2010), no. 2, 233–244.
- H. Kaneko, On the number of digit changes in base-$b$ expansions of algebraic numbers, *Uniform Distribution Theory* **7** (2012), no. 2, 141–168.
- H. Kaneko, On the $\beta$-expansions of $1$ and algebraic numbers for a Salem number $\beta$, *Ergodic Theory Dynam. Systems* **35** (2015), 1243–1262; On the number of nonzero digits in the $\beta$-expansions of algebraic numbers, *Rend. Sem. Mat. Univ. Padova* **136** (2016), 205–223; H. Kaneko and M. Kawashima, The digit exchanges in the rotational $\beta$-expansions of algebraic numbers, *J. Number Theory* (2022).
- T. Nagell, Løsning til oppgave nr 2, 1943, s. 29, *Norsk Mat. Tidsskr.* **30** (1948), 62–64 (English version: *Ark. Mat.* **4** (1961), 185–187).
- A. Ostrowski, Bemerkungen zur Theorie der Diophantischen Approximationen, *Abh. Math. Sem. Univ. Hamburg* **1** (1922), 77–98.
- G. W. Reitwiesner, Binary arithmetic, in *Advances in Computers* **1**, Academic Press, 1960, 231–308.
- D. Ridout, Rational approximations to algebraic numbers, *Mathematika* **4** (1957), 125–131.
- R. Stephan, The exponent $1/4$ in three complexity bounds: integer bases, continued fractions, and the $(3/2)^n$ steering word, arXiv:2610.30937 (2026, unrefereed preprint).
- J. Vandehey, On the binary digits of $\sqrt{2}$, *Integers* **18** (2018), Paper A30 (arXiv:1711.01722).
- D. D. Wall, *Normal Numbers*, Ph.D. thesis, University of California, Berkeley, 1949.
- Repository: [`CC-04`](../../docs/results.md#cc-04), [`CC-07`](../../docs/results.md#cc-07), [`CC-50`](../../docs/results.md#cc-50), [`GF-40`](../../docs/results.md#gf-40), [`GF-44`](../../docs/results.md#gf-44), [`GF-47`](../../docs/results.md#gf-47), [`GF-50`](../../docs/results.md#gf-50).
