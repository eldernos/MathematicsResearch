# Independent Cross-Family Review · Phase 97 Package E (`notes/phase97/Fluctuations/`)

**Review metadata.**
- **Target package:** `notes/phase97/Fluctuations/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Reviewed base commit (`HEAD`):** `745e74ca343430f421f0bb127d7da56b2fe21764`
- **Scope:** Full independent adversarial proof audit of E1, E2 (isotropic and anisotropic transfers), Section 5 (adaptive local refinement under full universal $\mathcal{U}_{\sqrt{\log}}$), controls and `GF-700` compatibility, and exact replay/mutation audit of `verify.py`.
- **Evidence and review-status disclaimer:** Sections 1–9 of [README.md](../../notes/phase97/Fluctuations/README.md) are **Paper proofs** (with the classical Prime Number Theorem and Prime Number Theorem in Arithmetic Progressions for fixed modulus isolated as **External inputs** for the prime-winner equivalents `1/(NL)` and `1/(\varphi(m)NL)`). Section 10 and [verify.py](../../notes/phase97/Fluctuations/verify.py) are a separate **Finite certificate** verifying only the tested finite integer/rational instances and implying no asymptotic limit or Fourier-decay hypothesis. Unproved converses, single-fixed-constant `(U)` full transfers, uniform-order adaptive laws, infinitely-often prime winners, and critical saturation (`H2`) remain **Open**. Cross-model review is **not** independent human peer review.

---

## Verdicts and Finding Summary

| Component | Verdict | Blocker | Major | Minor |
| --- | --- | ---: | ---: | ---: |
| **Overall (`Package E`)** | **ACCEPT WITH MINOR NOTES** | **0** | **0** | **4** |
| `E1` (Small-base cone & very-late persistence) | **ACCEPT** | 0 | 0 | 0 |
| `E2-Isotropic-Anisotropic` (Fejér, boundary bands, direct transfers, §6–§7) | **ACCEPT** | 0 | 0 | 0 |
| `S5-Universal-SqrtLog` (Adaptive local refinement under `(U)`, log multiplier `1`) | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 2 |
| `Controls-and-GF700` (Measure controls, `GF-700` floors, scope/H2) | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |
| `Verifier` (`verify.py`, `expected.txt`, AST, replay, corruptions) | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |

**Headline conclusion on Section 5 (`S5-Universal-SqrtLog`):** After an adversarial line-by-line stress test of every step in [README.md §5](../../notes/phase97/Fluctuations/README.md#L239-L337) and the matching adaptive coarse time cut in [README.md §6](../../notes/phase97/Fluctuations/README.md#L366-L370), **Section 5 holds rigorously without circularity or hidden uniformity assumptions**. The local triangular-hat partition of unity genuinely bypasses the unweighted density row count $(2K_p+1)^{kd}$ in `(9)`, replacing it by $2^{\sum_{l=1}^k \sum_{i\le d} l_{l,i}} \le \exp(k C_2 (\log 2)\sqrt{Nd})$ in `(14)` while never taking a union bound over tree leaves. The log multiplier `1` under full universal `(U)` ($\mathcal{U}_{\sqrt{\log}}$) is justified for all six fixed-tolerance tests.

---

## 1. Base Pin and File Hygiene Audit

- **Base pin:** `git rev-parse HEAD` verified as `745e74ca343430f421f0bb127d7da56b2fe21764` on a clean working tree (`git status --short` empty). Note that [README.md:69](../../notes/phase97/Fluctuations/README.md#L69) cites `87d33095c1904ea84eb27f3fddd7d357d1d0782e`, which is confirmed in repository history as the prior E0 blind-audit commit (`Add Phase 97 E0 blind stretched-exponential fluctuation audit`).
- **Line endings (pure LF):** All four files in `notes/phase97/Fluctuations/` contain `0` CR bytes in both the working copy and the `HEAD` Git blobs, with identical byte lengths:
  - `.gitattributes`: `19` bytes (`* text=auto eol=lf`), `0` CR
  - `README.md`: `53,993` bytes, `0` CR
  - `expected.txt`: `404` bytes, `0` CR
  - `verify.py`: `12,376` bytes, `0` CR
- **Private/host path hygiene:** Regex scans across all four files found zero local filesystem paths, drive letters, home directories, hostnames, or private-file references.

---

## 2. E1 Audit · Small-Base Persistent Cone and Very-Late Persistence

**Verdict: `ACCEPT`.**

1. **Grid majorants and base-adapted progression step ([README.md:81-106](../../notes/phase97/Fluctuations/README.md#L81-L106)):**
   - Outward grid rounding at mesh $1/g$ with $2/g < \epsilon - d - \delta$ (leaving $J$ unrounded) and dropping $s = \lfloor\delta n\rfloor$ samples leaves excess $> d$ on $[s, n)$. Positive trigonometric majorants $Q_A$ of common degree $K_0 \ge 1$ and $L^1$-Fourier sum $\le C_0$ with $\widehat{Q_A}(0) < e^{-\rho}$ are valid by Fejér-convolved Bernoulli tilts.
   - Setting $D_0(b) = 1$ for $b > K_0$ and $D_0(b) = 1 + \lfloor\log_2 K_0\rfloor$ for $2 \le b \le K_0$ guarantees $b^{D_0(b)} > K_0$ down to $b = 2$. Dividing any nonzero signed frequency by $b^{i_0}$ at its least occupied index $i_0 \ge s$ leaves a nonzero residue modulo $b^{D_0(b)}$, certifying $|\text{freq}| \ge b^s$ and block probability $\le e^{-\rho m} + C_0^m T(b^s)$ (`(2)`).
   - Splitting each residue class of length $M > m_0$ into $l - 1$ blocks of length $m_0$ and a final block of length $m_0 + r \in [m_0, 2m_0)$ (keeping $M \le m_0$ intact) yields at most $n - s \le n$ blocks and avoids short-remainder loss.
2. **Universal $\mathcal{U}_{\sqrt{\log}}$ cone bound $O_B(N^{-B})$ ([README.md:107-119](../../notes/phase97/Fluctuations/README.md#L107-L119)):**
   - With $P = B + 3$, $A_0 = P/\rho$, $u = \log b + \log n$, and $m_0 = \lceil A_0 u\rceil$, bounded bases $b \le K_0$ eventually satisfy $(1-\delta)n/D_0(b) - 1 > m_0$, so intact remainders occur only at $D_0(b) = 1$ and pay $e^{-\rho(1-\delta)n}$ once per base ($e^{-a_0 n}$ summed over $b \le e^{\lambda n}$).
   - On $2 \le b \le e^{\lambda n}$ at large $n$ ($s \ge \delta n/2$, $\log n \le \sqrt{n}$), $u/\sqrt{s\log b} \le \sqrt{2/\delta}(\sqrt{\lambda} + 1/\sqrt{\log 2}) = Q$ and $m < 2m_0 \le 2(A_0 + 1)u$ (since $u > 1$). One fixed $A = Q(2(A_0+1)\log C_0 + P)$ in `(U)` applies uniformly down to $2^s$, bounding every Fourier term and split constant term by $(bn)^{-P}$. Summing over $b \ge 2$ and $n \ge N$ gives $O_B(N^{2-P}) = O_B(N^{-(B+1)}) = O_B(N^{-B})$ for every fixed $0 < \lambda < L$ independent of $B$ (`(3)`).
3. **Stretched-exponential ($1/2 < \beta < 1$) and polynomial ($\beta = 1$) upgrades ([README.md:120-128](../../notes/phase97/Fluctuations/README.md#L120-L128)):**
   - With $m_0 = \lceil a(s\log b)^\beta\rceil$ and $2a\log C_0 < c/2$, ceiling rounding adds only $C_0^2$, yielding $O(\exp(-c_1 n^\beta (\log b)^\beta))$. Strict concavity of $u \mapsto c_1 n^\beta u^\beta - 2u$ on $[\log 2, \lambda n]$ gives minimum $\ge c_2 n^\beta$ at endpoints precisely because $2\beta > 1 > \beta$, summing against $b^{-2}$ to $O(e^{-c_* N^\beta})$. At $\beta = 1$, shrinking $a$ so $a\delta\log K_0 < (1-\delta)/(2 D_0(2))$ keeps $b \le K_0$ split and gives $O(e^{-c_* N})$ on the full subcritical cone.
4. **Very-late per-base bound $O(e^{-3LN/2})$ ([README.md:129-139](../../notes/phase97/Fluctuations/README.md#L129-L139)):**
   - For any fixed $\gamma > 0$, $b \ge e^{\gamma N}$ ($D_0(b) = 1$ eventually), and every $n > 3N$, fresh tilts with $(1-\delta)\rho > L/2$ and $m_0 = \lceil (2LN + 5\log n)/\rho\rceil$ satisfy $(N + \log n)/\sqrt{s\log b} \le (N + \sqrt{n})/\sqrt{(\delta\gamma/2)n N} = O_{\gamma,\delta}(1)$ uniformly in $n > 3N$ and $b \ge e^{\gamma N}$ (no circular upper bound on $b$ or $n$). Moreover $s\log b \ge (3\delta\gamma/2)N^2 \ge u_A$ for a single fixed $A$, giving Fourier and split constant charges $\le e^{-2LN} n^{-5}$ and intact charge $e^{-(1-\delta)\rho n}$. Summing over $n > 3N$ yields $O(e^{-3(1-\delta)\rho N} + e^{-2LN} N^{-3}) = O(e^{-3LN/2})$ (`(4)`), and the post-zero variant is equally valid.
5. **Small-base floor corrections to `GF-700` ([README.md:51-58, 444-456, 480-481](../../notes/phase97/Fluctuations/README.md#L51-L58)):**
   - All three `GF-700` $e^{-\Omega(N)}$ small-base remainders (uniform-$t$ early rank tail, uniform-$u$ early naming tail, and nonreduced prime-residue winners) are explicitly replaced by $E_N$ ($O_B(N^{-B})$ under `(U)`/`(U1)`, $O(e^{-c_* N^\beta})$ for $1/2 < \beta < 1$, and $O(e^{-c_* N})$ for polynomial decay).

---

## 3. E2 Audit · Isotropic & Anisotropic Transfers, Deletion, Pair Gain, and Laws

**Verdict: `ACCEPT`.**

1. **Fejér arc-mass modulus and anisotropic boundary lemma ([README.md:147-175](../../notes/phase97/Fluctuations/README.md#L147-L175)):**
   - On $|x| \le 1/(4m)$, $F_{m-1}(x) \ge (8/\pi^2)m \ge (4/\pi^2)m$; splitting the Fourier sum at $\lceil\sqrt{m}\rceil$ proves $\omega(1/(4m)) \ll m^{-1/2} + T(\sqrt{m})$ (`(5)`), establishing atomlessness and preserving `GF-700 §2`'s pointwise convergence $r_N/a_N \to W$ off $\{0, p_*, 1-p_*\}$ and $L^q(\mu)$ convergence (including degenerate mixtures $\mu(J) \in \{0, 1\}$).
   - For the anisotropic boundary lemma (`(6)`) at radii $(2w_0, q_1)$ ($w_0 \le w_1 = o(1/N)$, $q_1 = O(w_1)$): fixed $J$ is direct; star correctly excludes both wraps ($d_{\mathbb{T}}(t,0) \le 2w_0$, $d_{\mathbb{T}}(V_i, 0) \le q_1$) and zero-crossings ($d_{\mathbb{T}}(V_i, t) \le 2w_0 + q_1$), preserving rank $r_0$ and 1-Lipschitz $\ell^\infty$ sorting on each side to produce $O((N\omega(2w_0) + N^2 w_1)a_N)$; extreme correctly bounds circular-arc supremum perturbation by $2\max(2w_0, q_1)$ (avoiding directed-span continuity across crossings), uses distinct endpoints $a \ne b$ so at least one is a free uniform, and bounds the $n-3$ remaining uniforms by Chernoff to get $O(n^3 w_1 e^{-nI}) \asymp O(N^2 w_1 a_N)$.
2. **Shift kernel and direct transfers ([README.md:177-237](../../notes/phase97/Fluctuations/README.md#L177-L237)):**
   - Kernel $\psi_w$ has true degree $K(w) = N(M(w) - 1)$ with $M(w) = \lceil N^2/w\rceil$, $|\widehat{\psi_w}(h)| \le 1$, unnormalized mass $\ge 2^{-2N}/(3M)$ on $|u| \le 1/(6M)$, and leakage $\le 3M N^{-4N} = e^{-\Omega(N\log N)}$.
   - Single shared zeroth shift, rare-event Lebesgue volume $O(a_N^{k+j})$ when integrating $\mathcal{R}$, and posterior coupling $t_0 = t + S_0$ check out cleanly.
   - **Isotropic baseline** ($T(e^u) \le C e^{-c\sqrt{u}(\log u)^2}$, $v_N = (\log N)^2/\log\log N$, $w_0 = w_1 = e^{-v_N}$): $\log\sqrt{m} = v_N/2 + O(1)$ gives $\omega(2w_0) = O_D(N^{-D})$ for all $D$, and $(kd+1)\log(2K+1)/(\sqrt{\xi N d}(\log(\xi N d))^2) \ll_{k,\xi} \sqrt{d/N}/\log\log N = o(1)$ uniformly across $1 \le d \le 2N$.
   - **Anisotropic upgrade** under `(U1)` ($w_0 = \exp(-(\log N)^2)$, $w_1 = N^{-B-4}$, $K_p \le N^{B+7}$): `(U)` already yields $\omega(2w_0) = O_D(N^{-D})$, while $(O_B((\log N)^2) + k(B+8)d\log N)/(\sqrt{\xi N d}\log(\xi N d))$ is uniformly bounded for $1 \le d \le 2N$, closed by choosing $A$ in `(U1)` above this bound plus $1$.
3. **Exceptional tuples, decoupled cutoff/deletion, and strict pair gain ([README.md:339-406](../../notes/phase97/Fluctuations/README.md#L339-L406)):**
   - Shell exceptional $k$-tuple count $M^{k-1} e^{\xi N + o(N)}$ (`(15)`) and unbounded-scale distinct pair count $M e^{\xi N + o(N)}$ via Bernoulli's inequality $j|(u b^i/v)^{1/j} - c| \le 24K$ hold with $K = \max(K_z, K_p) = e^{o(N)}$ without enumerating lower strings.
   - Decoupling the coarse early-time cut ($s_c = \lceil N/\log N\rceil$ under `(U1)`/stronger, or $s_c = \lceil N/j_N\rceil$ under `(U)`) from the Vandermonde block length $\lceil\sqrt{N}\rceil$ fixes `GF-700`'s $\beta \le 2/3$ breakdown, maintains $|c_a| \ge 1/2$ despite signed lower cancellations, preserves cofactor/determinant bounds $e^{\pm o(N)} H^{-m(m-1)/2}$ via `GF-690 (6)`, deletes only $O(\sqrt{N}(1+\log N)^{k-1}) = o(N)$ leaders, and yields `(17)` by letting $\rho \uparrow L$ after $\limsup_N$.
   - Strict pair gain $O(e^{-(L+\eta)N})$ for arbitrary $b > c \ge e^{\gamma N}$: both the $\lambda' \le 3/5$ Cauchy–Schwarz half/full-tilt matching branch (power separation $> 4K_0 + 4 \implies |\text{freq}| \ge \frac{3}{4} c^{s_c} > T_c$) and the $\lambda' > 3/5$ near-equal-base branch ($0 < \log(b/c) \le 2D'$, $O(1)$ differences $i - j$ using $\log b \ge \gamma N$, $O(1)$ positions deleted using $\log(b/c) \ge 1/(2c)$) close with `(16)`.
4. **Passage to all six laws ([README.md:408-481](../../notes/phase97/Fluctuations/README.md#L408-L481)):**
   - Error aggregation `(18)`, Bonferroni factorial-to-void passage (taking $N \to \infty$ at each fixed order before sending truncation order to $\infty$), dyadic Riemann–Darboux extension to $\mathcal{G}_\mu$, lattice-defect survival mixtures and $\theta \in \{0, 1\}$ collapse, arbitrary-order centered variance and Borel–Cantelli windows, plain (`GF-696`) and conditional prefix (`GF-694 §5`) naming windows, and the marked fourth central moment on $(T_0 h, N^2 h]$ (Stirling falling-factorial expansion preserving repeated indices, weight $m_b^j/(m_b a_N)^4 \ll a_N^{-j}$, binomial fourth central moment $\le u + 3u^2$, dyadic $O(1/(Ns))$ prime / $O(1/s)$ integer tail sums, and external PNT / PNT-AP prime equivalents) are all verified.

---

## 4. Adversarial Stress Test of Section 5 · Adaptive Refinement Under Full Universal $\mathcal{U}_{\sqrt{\log}}$

**Verdict: `ACCEPT WITH MINOR NOTES`.**

We attempted to falsify [README.md §5](../../notes/phase97/Fluctuations/README.md#L239-L337) and the matching `(U)` coarse cut in [README.md §6](../../notes/phase97/Fluctuations/README.md#L366-L370) across every potential failure mode. All seven critical mechanisms pass:

1. **Exact Fourier $\ell^1$-to-$L^1$ hat ratio and elimination of $K_p$ from `(14)` ([README.md:241-248, 313-322](../../notes/phase97/Fluctuations/README.md#L241-L248)):**
   - For $H_{l,a}(x) = \max(1 - 2^l \|x - a\|_{\mathbb{T}}, 0)$ ($l \ge 2$), $H_{l,0} = 2^l (\mathbf{1}_{[-2^{-l-1}, 2^{-l-1}]} * \mathbf{1}_{[-2^{-l-1}, 2^{-l-1}]})$ has nonnegative summable Fourier coefficients summing to $H_{l,0}(0) = 1$ and zero mode $\widehat{H_{l,a}}(0) = 2^{-l}$.
   - Because the shifted density remainder $\mathcal{R}(t_0, V)$ is a **finite** trigonometric polynomial supported only on $|h_0| \le K_z$, $|h_{l,i}| \le K_p$, finite linearity swaps integration and summation without truncating the hats. Every nonzero mode obeys the goodness bound `(7)` ($|\text{freq}| \ge e^{\xi N d}$). Bounding $|\widehat{\psi_{w_0}}|, |\widehat{\psi_{w_1}}| \le 1$ and $\sum_{|h_{l,i}|\le K_p} |\widehat{H_{l_{l,i},a_{l,i}}}(-h_{l,i})| \le \sum_{h\in\mathbb{Z}} |\widehat{H_{l_{l,i},a_{l,i}}}(h)| = 1$ at occupied times $1 \le i \le d$ while keeping exact zero modes $2^{-l_{l,i}}$ at $i > d$ cancels the leaf weights $w_{\nu_l}$ and post-$d$ hat integrals identically when dividing by $\int \prod_{l=1}^k P_{\nu_l}\,dV$, leaving exactly $(2K_z+1)\sum_{d=1}^{2N} 2^{\sum_{l=1}^k \sum_{i\le d} l_{l,i}} T(e^{\xi N d})$. There is genuinely no $(2K_p+1)^{kd}$ factor.
2. **Uniform prefix-resolution bound `(11)` across $1 \le d \le 2N$ ([README.md:255-265](../../notes/phase97/Fluctuations/README.md#L255-L265)):**
   - Monotonicity of child boxes ($B' \subset B$) guarantees inactive coordinates stay inactive and all active coordinates at stage $l$ have level $l$. Stopping with an error flag **before** refining when $> D_0'(N 2^{-l} + \log N)$ coordinates are active bounds $\#\{1 \le i \le d : l_i \ge l+1\} \le \min(d, D_0'(N 2^{-l} + \log N))$.
   - Summing over $l \in [l_0, l_f - 1]$ ($l_f = \lceil\log_2(1/w_1)\rceil = O_B(\log N)$) yields $l_0 d + \sum_{l=l_0}^{l_f-1} \sqrt{d D_0' N 2^{-l}} + O_{B, D_0'}((\log N)^2) \le C_2\sqrt{Nd}$ uniformly for all $1 \le d \le 2N$ (using $d \le \sqrt{2Nd}$ and $(\log N)^2 = o(\sqrt{N})$), with $C_2$ fixed before $N \to \infty$.
   - In `(14)`, $\log(2K_z + 1) = (\log N)^2 + O(\log N) = o(\sqrt{N})$, so choosing one fixed $A$ in `(U)` with $A\sqrt{\xi} > k C_2 \log 2 + 2$ yields $O(e^{-\sqrt{N}})$ across all $1 \le d \le 2N$ (including $d = 1$, intermediate $d$, and $d = N, 2N$).
3. **Reset lemma preserving both failure and passage on unflagged leaves ([README.md:301-312](../../notes/phase97/Fluctuations/README.md#L301-L312)):**
   - On an unflagged leaf $\nu$ containing $V$, every inactive coordinate $i$ has $B_i \cap \partial W = \emptyset$ for every possible box witness $(n, W)$ (allowing arbitrary point zero), so $\mathbf{1}_W$ is constant on $B_i$ (as $B_i$ is a proper connected closed circular arc for $l_0 \ge 2$). Every remaining active coordinate has level $l_f$, hence enlarged diameter $2 r_{l_f} + 2 w_1 \le 4 w_1$.
   - Resetting all inactive coordinates of any $y' \in B$ to $V_i \in B_i$ produces $y'' \in B$ within $4w_1$ of $V$. Because **both** $y'$ and $y''$ lie in $B$, any witnessing arc for either $(x'_0, y')$ or $(x'_0, y'')$ is a possible witness on $B$, proving both $u_\nu(t_0) \le \mathcal{U}_{w_0, 4w_1}(t_0, V)$ and (by contrapositive) $\mathcal{L}_{w_0, 4w_1}(t_0, V) \le \ell_\nu(t_0)$.
   - Since $P_\nu \ge 0$ and $\sum_\nu P_\nu(V) = 1$, flagged leaves contribute at most $\mathbf{1}_{E_{\mathrm{flag}}}(V)$ pointwise, and summing the leaf-by-leaf $\mathcal{R}$ bounds recovers $\prod_{l=1}^k \int \sum_{\nu_l} u_{\nu_l}(t_0) P_{\nu_l}\,dV = O(a_N^k)$ without any disjointness assumption or union bound over tree leaves. Auxiliary rows $U_{m,\bullet}$ integrate out cleanly at fixed $t_0$ to $O(a_N^j)$, and $u_\nu(t_0), \ell_\nu(t_0)$ are finite unions of intervals (hence Borel).
4. **Uniform-in-$t_0$ flag probability $O(N^{-P} a_N)$ across all stages $l_0 \le l < l_f$ ([README.md:267-299](../../notes/phase97/Fluctuations/README.md#L267-L299)):**
   - Checked explicitly at the extreme stage $l = l_0$ (where $D_{l_0} = 2^{-l_0} N + \log N$ is linear in $N$) as well as fine stages $l \approx l_f - 1$ ($D_l \approx \log N$).
   - Expanding any witness $W$ by $5 r_l$ and rounding outward to the $1/N$ grid covers all active displacements ($< 3 r_l$) and gives `(12)` on the first $m = N - 1$ coordinates with $C_3$ independent of $l_0, D_0'$.
   - For scans, the stationary equation $\Phi'(p_*) = 0$ gives $\tau = \epsilon/(p_*(1-p_*)) = (e^\tau - 1)/(1 - p_* + p_* e^\tau)$, so $f'(p_*) = 0$ and $f''(v) = (e^\tau - 1)^2/(1 - v + v e^\tau)^2 \ge (1 - e^{-\tau})^2 > 0$ on $[0, 1]$, guaranteeing a strict gap $\Delta_0 > 0$ outside a compact interior interval $K_{\mathrm{int}} \subset (0, 1)$ and $O(e^{-NL - c_3 N})$ exterior probability once $l_0$ is chosen large relative to $\tau C_3 / \Delta_0$.
   - For two interior arcs $A, A' \in K_{\mathrm{int}}$, $\int \sqrt{q_A q_{A'}} = 1 - \frac{1}{2}\int (\sqrt{q_A} - \sqrt{q_{A'}})^2 \le \exp(-c_4'|A\triangle A'|)$ proves `(13)` and restricts all qualifying arcs to $|A\triangle A'| \le C_5 D_l / N$ outside probability $O(e^{-NL} N^{-Q})$. The equal-length symmetric-difference identity $|A\triangle A''| = 2\min(\mathrm{dist}(\text{starts}), v, 1-v)$ confines all active $V_i$ to two endpoint bands of total length $\le C_7 D_l / N$ around an anchor $A$.
   - Under $q_A^{\otimes m}$ ($\|q_A\|_\infty \le e^\tau$), $\Pr_{q_A}(V_i \in \text{band}) \le \min(1, e^\tau C_7 D_l/N) \le e^\tau C_7 D_l/N$ holds even if $C_7 D_l / N \ge 1$, giving $\mathbb{E}_{q_A^{\otimes m}}[e^Y] \le e^{C_8 D_l}$ unconditionally. Charging the $O_{C'}(\log N) \le C_9 D_l$ later coordinates deterministically and choosing $D_0' > C_4 + C_8 + C_9 + Q + 4$ (with $Q > P + 4$) bounds the anchor probability by $e^{-NL} N^{-(Q+4)}$, and summing over $\le N^2$ anchors and $O_B(\log N)$ stages yields $O(N^{-P} a_N)$ (accounting for $e^{-NL} \ll N^{1/2} a_N$ across all three tests).
5. **Quantifier order, constant dependency DAG, and non-circularity in `(U)`:**
   - Every constant in §5 is fixed in a strictly acyclic order before $N \to \infty$:
     $(\epsilon, p, \gamma, \xi, k, j, B, C') \to C_3 \to (K_{\mathrm{int}}, \Delta_0, c_4) \to l_0 \to C_4 \to (P, Q) \to (C_5, C_6, C_7, C_8, C_9) \to D_0' \to C_2 \to A \to u_A \to N_0$.
   - In §7, Bonferroni passes to $N \to \infty$ at each **fixed** moment order before sending the truncation order to $\infty$, and the arbitrary-order and marked fourth-moment arguments use only fixed $k \le 2$ and $k \le 5$. No step sends $k \to \infty$ simultaneously with $A$ or requires a growth rate on $u_A$.
6. **Adaptive coarse cut $s_c = \lceil N / j_N\rceil$ under `(U)` ([README.md:366-370](../../notes/phase97/Fluctuations/README.md#L366-L370)):**
   - Defining $j_N = \max\{1 \le j \le \log N : u_j \le \gamma N / 2\}$ ensures $j_N \to \infty$ without any assumption on the growth of $u_j$, $s_c = o(N)$, $\log T_c = \frac{\gamma}{2} N s_c \ge \gamma N / 2 \ge u_{j_N}$ (so `(U)` at $A = j_N$ legitimately applies!), $j_N\sqrt{\log T_c} \ge \sqrt{\gamma/2}\,N\sqrt{j_N} = \omega(N)$ (proving `(16)`), and $j_N \le \log N \implies T_c/P \le e^{-\gamma N^2/(2\log N)} \ll H^{-D}$.

**Minor notes on Section 5 & §6 `(U)` cut:**
- **Minor 1 ([README.md:249-300](../../notes/phase97/Fluctuations/README.md#L249-L300)):** Although the constant selection in §5 is strictly acyclic, stating the exact dependency chain ($C' \to C_3 \to l_0 \to C_4 \to (P,Q) \to C_5\text{–}C_9 \to D_0' \to C_2 \to A$) in one explicit sentence would make the absence of circularity between $l_0$, $D_0'$, and $A$ immediately verifiable to a first-time reader.
- **Minor 2 ([README.md:367-370](../../notes/phase97/Fluctuations/README.md#L367-L370)):** In the adaptive `(U)` coarse cut $s_c = \lceil N/j_N\rceil$, explicitly noting the one-line threshold check $\log T_c = \frac{\gamma}{2} N s_c \ge \frac{\gamma}{2} N \ge u_{j_N}$ (justifying invoking `(U)` at $A = j_N$) and $j_N \le \log N \implies \frac{\gamma}{2} N s_c \ge \frac{\gamma N^2}{2\log N} \gg D\log H$ (justifying $T_c/P \le H^{-D}$ on line 372) would make the deduction completely self-contained.

---

## 5. Controls, `GF-700` Preservation, and Scope Audit

**Verdict: `ACCEPT WITH MINOR NOTES`.**

- **Explicit controls ([README.md:482-496](../../notes/phase97/Fluctuations/README.md#L482-L496)):** Independently verified:
  - Nonuniform $C^2(\mathbb{T})$ density $\frac{1}{2} + 15x^2(1-x)^2$: total mass $1$, $\theta = 181/1024$, mean intensity $103/128$ at $J = [0,1/4), \epsilon = 1/2$, matched derivatives through order $2$.
  - `GF-665` curved ternary Cantor laws $X_1 = \sqrt{1+Y}-1$ ($\theta = 1/2$, mean $5/3$) and $X_2 = \{1/(1+Y)\}$ ($\theta = 0$, mean $1/3$), both purely singular with $\sigma = 1/36$.
  - Concentrated small-base control (`GF-700` dyadic mixture with $S_m = \exp(-\sqrt{m}\log(m+2))$): Fourier bound $2^{1-j/2} + S_{\lfloor j/2\rfloor}$ satisfies `(U)`, while $\Pr(F = 2) \ge S_{N-2+k_0}$ refutes exponential small-base decay.
  - Purely singular stretched-exponential witness $\mu_{\beta,\mathrm{sing}}$ ($1/2 < \beta < 1$, mixing $2^{-m} X_1$ with $S_m = e^{-c_0 m^\beta}$): both the upper Fourier bound $O(e^{-c u^\beta})$ ($c < c_0/(\log 2)^\beta$) and the lower bound $\mathrm{Re}\,\widehat{\mu_{\beta,\mathrm{sing}}}(2^k) \ge S_{k+1}/3$ via the derivative bound $(S_{m-1}-S_m)/S_{k+1} \le a_k e^{a_k(r+2)}$ and $\Pr(F = 2) \ge S_{N-3+k_0}$ are verified.
- **Preservation of `GF-700` and scope boundaries:** `GF-700` is explicitly preserved in the summary table ([README.md:56](../../notes/phase97/Fluctuations/README.md#L56)) and dependency table ([README.md:65](../../notes/phase97/Fluctuations/README.md#L65)), and Package E honestly disclaims converses/optimality, single-constant `(U)` full transfers, uniform-order adaptive search laws, infinitely-often prime winners, Lean verification, and benchmark promotions ([README.md:58, 69, 497-501](../../notes/phase97/Fluctuations/README.md#L497-L501)).
- **Minor 3 ([README.md:497-501](../../notes/phase97/Fluctuations/README.md#L497-L501)):**
  1. Per `docs/phase97-dispatch.md` (§ H2), Package E should include an explicit one-sentence disclaimer that its results under `(U)`, `(U1)`, or stretched-exponential decay do **not** settle critical saturation (`H2` / `GF-699` / `BA-373`); currently neither `README.md` §1 nor §8 mentions critical saturation.
  2. At [README.md:497-498](../../notes/phase97/Fluctuations/README.md#L497-L498), *"Its invariant-rank step requires excluding both wraps and crossings"* is slightly ambiguous, since [E0-blind.md §3.3](E0-blind.md) items (1)–(2) already excluded both wraps and crossings; clarifying that E0's proof satisfies this requirement would avoid implying an omission. (By contrast, Package E's remark cautioning against blanket necessity claims from smoothing symmetry or limiting jumps is mathematically fair.)

---

## 6. Verifier Audit (`verify.py` & `expected.txt`)

**Verdict: `ACCEPT WITH MINOR NOTES`.**

1. **Static AST check on [verify.py](../../notes/phase97/Fluctuations/verify.py):**
   - `0` `float` literals or calls, `0` `complex` literals or calls, `0` true-division `/` (`ast.Div`) operators, `0` `assert` statements. Uses only `fractions.Fraction`, `itertools.product`, `math.comb`, `math.isqrt`, and `sys.stdout`. All checks use `require(...)` raising `ValueError`.
2. **Isolated replay verification:**
   - Copied `verify.py` alone into an isolated temporary directory and executed:
     - `python -I -B verify.py`: exit `0`, empty stderr, stdout `404` LF bytes, SHA-256 `35c9b675992a4b8ab9d4850652ece6f18597caedafcc3719f66338464a4f16ca` (byte-identical to [expected.txt](../../notes/phase97/Fluctuations/expected.txt)).
     - `python -I -B -O verify.py`: exit `0`, empty stderr, stdout `404` LF bytes, identical SHA-256 `35c9b675992a4b8ab9d4850652ece6f18597caedafcc3719f66338464a4f16ca`.
3. **Mathematical check of verifier modules & deliberate scratch corruptions:**
   - Audited all 9 modules (`progression_controls`, `block_controls`, `measure_controls`, `rank_controls`, `scales`, `box_controls`, `refinement`, `fourth`, `negative_controls`): exact rational formulas (including the 96-term `atanh(1/3)` enclosure of $\log 2$ with conservative geometric tail $\frac{9}{4\cdot 3^{193}}$, the `(143/144)^72 >= 1/2` geometric-ratio enclosure for $\mu_{\beta,\mathrm{sing}}$, the exhaustive `1,536` 8-point-circle box checks for the §5 reset lemma, and all `13` built-in `ValueError` controls) are mathematically sound.
   - Tested `8` deliberate scratch mutations of `verify.py` in isolated temp files (without modifying repository files):
     - Weakening `step` to `1` $\to$ `ValueError: degree` (exit `1`)
     - Weakening cone constant `32` to `10` $\to$ `ValueError: cone` (exit `1`)
     - Changing hat weight `F(1, 2)` to `F(1, 3)` $\to$ `ValueError: hat refinement` (exit `1`)
     - Replacing `s` by `isqrt(n)` in `cutoff(n, s)` $\to$ `ValueError: three fifths cutoff` (exit `1`)
     - Changing fourth-moment multiplier `3` to `2` $\to$ `ValueError: marked fourth` (exit `1`)
     - Calling `box_controls(False)` $\to$ `ValueError: unsafe reset` (exit `1`)
     - Moving singular Fourier split to `2**40 - 1` $\to$ `ValueError: singular Fourier split` (exit `1`)
     - Tightening `prefix cost` constant `32` to `5` $\to$ `ValueError: prefix cost` (exit `1`)
- **Minor 4 ([verify.py:258, 274-298](../../notes/phase97/Fluctuations/verify.py#L258)):** In `refinement()`, `load**2 <= 32**2 * n * d` has substantial headroom (the exact maximum of $\text{load}/\sqrt{nd}$ over $1 \le d \le 8192$ at $n = 4096$ is $\approx 5.893$, so weakening `32` to `16` still exits `0`), and `negative_controls()` does not include a dedicated corruption tripping `"prefix cost"`. While the inequality is completely valid as a finite check, tightening the constant or adding a negative control for `"prefix cost"` would sharpen test sensitivity.

---

## 7. Actionable Summary of Findings

- **Blockers (`0`):** None.
- **Majors (`0`):** None.
- **Minors (`4`):**
  1. [README.md:249-300](../../notes/phase97/Fluctuations/README.md#L249-L300) (`S5`): Add one sentence listing the explicit acyclic constant dependency order in §5 ($C' \to C_3 \to l_0 \to C_4 \to (P,Q) \to C_5\text{–}C_9 \to D_0' \to C_2 \to A$).
  2. [README.md:367-370](../../notes/phase97/Fluctuations/README.md#L367-L370) (`S5` / §6 `(U)` cut): Explicitly state $\log T_c = \frac{\gamma}{2} N s_c \ge \frac{\gamma}{2} N \ge u_{j_N}$ and $j_N \le \log N \implies T_c/P \le H^{-D}$.
  3. [README.md:497-501](../../notes/phase97/Fluctuations/README.md#L497-L501) (`Controls-and-GF700`): Add an explicit one-sentence scope disclaimer that Package E does not settle critical saturation (`H2` / `GF-699` / `BA-373`), and clarify that `E0-blind.md` §3.3 already excludes both wraps and crossings.
  4. [verify.py:258, 274-298](../../notes/phase97/Fluctuations/verify.py#L258) (`Verifier`): Optional tightening of the `32` constant in `refinement()` (actual max $\approx 5.893$) or adding a `"prefix cost"` negative control.
