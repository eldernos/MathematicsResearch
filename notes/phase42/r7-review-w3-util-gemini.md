# Phase 42 Wave II/III Cross-Provider Adversarial Audit (`R7-Wave23-Gemini`)

**Reviewer:** Gemini (`R7-Wave23-Gemini`, cross-provider adversarial review).
**Reviewed branch / commits:** Worktree branched from `research/phase-42-arithmetic-optimization` at `38a7e08` (Wave II utility commit `4505dde`, diff `57433fa..4505dde`; Wave III exploitation commit `38a7e08`).
**Epistemic caveat:** **Cross-provider AI review is not independent human peer review.** Every finite sanity check below is a **Finite certificate** over its stated finite domain; infinite deductions and external analytic inputs remain subject to independent human peer review. This audit modifies none of the reviewed notes, scripts, tests, registries, or benchmark files.

---

## Executive Summary & Verdicts

| Deliverable | Files Audited | Critical | Moderate | Minor | Verdict |
|---|---|---:|---:|---:|---|
| **1. `W3-Exploitation-Astra`** (`gpt-6.2-astra xhigh`, `38a7e08`) | [`notes/phase42/w3-cross-track-exploitation-astra.md`](w3-cross-track-exploitation-astra.md), [`scripts/phase42_exploitation_astra.py`](../../scripts/phase42_exploitation_astra.py) | 0 | 0 | 3 | **Sound with repairs** |
| **2. `W2-Utility-Sol`** (`gpt-6.2-sol xhigh`, `57433fa..4505dde`) | [`scripts/representation_synthesis.py`](../../scripts/representation_synthesis.py), [`scripts/research_tools.py`](../../scripts/research_tools.py), [`scripts/test_representation_synthesis.py`](../../scripts/test_representation_synthesis.py) | 0 | 1 | 4 | **Sound with repairs** |

Both deliverables are mathematically strong and remarkably clean. Across all five sections of `W3-Exploitation-Astra`, every headline theorem, exponent, density bound, carry-avoidance proof, universal lower bound, and unconditional prime certificate survived adversarial line-by-line scrutiny and independent exact Python cross-checks; only two minor precision slips (one mod-32 vs mod-64 statement in the 24-node $\xi$ lifting prose, one missing zero-to-$d$ positive-representative lift in the arbitrary-radix script replay) plus a minor AST-audit hardening gap were found. Across all eight new persistent actions of `W2-Utility-Sol`, 100% zero-float discipline, mathematical correctness, CLI error handling, and non-tautological test coverage all passed independent cross-checks (including direct long division, Bellman–Ford recoding DP, brute-force Stern partial sums, and Sonnet's oscillating polygon tables); the main repair needed is a **Moderate** resource-cap gap (`SearchLimit` missing on large `dyadic-packet` indices, uncapped full-table `stern-residues` enumeration, and large-$c$ `kempner-mahler` vertex bit-growth), alongside four minor metadata, interface, and performance items.

---

## 1. Adversarial Audit of Deliverable 1 (`W3-Exploitation-Astra`)

### 1.1 Track-by-Track Mathematical Verification

1. **24-node & 13-node pre-clearing overhang (`Track A × B`, `w3-cross-track-exploitation-astra.md:7-47`):**
   - **Limsup ratio and depth law (24 nodes, lines 11–36):** Independently verified that all 24 rows of `BEST` satisfy $\prod (1 + j/2^k)^a = 2$ (exact valuation `{2: 1}`), have integer weights $a$ with $h \in \{1, 2\}$, and yield $K = \max kh = 22$, $\kappa = 14$, giving $K/\kappa = 11/7 < 8/5$ (gap $1/35$). For the 8 rows with $kh = 22$, the outer layer at index $ht$ sums exactly to $E(t)/(2t \cdot 2^{22t})$, and submaximal / omitted-odd terms have depth $\le B_n = \max(22n - 11, 21n + \lfloor \log_2(2n)\rfloor)$. Independent exact check confirms $2798 \cdot 225^t$ strictly dominates the sum of absolute values of all other 7 terms already from $t = 2$ onward (hence certainly $t \ge 4$), and $E(1) = 946896$ ($v_2 = 4$), $E(2) = 176973516$ ($v_2 = 2$), $E(3) = 35593828512$ ($v_2 = 5$, i.e. $32 \bmod 64$), giving $\xi \equiv 3567 \pmod{2^{12}}$ ($\xi \equiv 7 \pmod 8$, $\xi \equiv 495 \pmod{512}$).
   - **Even-$n$ density, infinite counterexample family, and $> 997/1000$ density (lines 20–36):** For even $n$, $d(n) = 22n + v_2(n) - 1$; any earlier contender $t = n - i$ requires $v_2(n - i) \ge 22i + v_2(n) \ge 23$, forcing $i = 2r$ even and $n \equiv 2r \pmod{2^{44r + v_2(2r)}}$, whose density sum among all integers is at most $\sum_{r \ge 1} 2^{-(44r + 1)} = 2^{-45}/(1 - 2^{-44})$ (exact). At $n = 2^k + 2$ ($k \ge 46$), $d(2^k) = 22(n-2) + k - 1 = 22n + k - 45 > 22n = d(n)$, $t = n - 1$ is odd ($d(n-1) \le 22n - 24$), and every $t = 2^k - j$ ($1 \le j < 2^k$) has $v_2(2^k - j) = v_2(j) < k$ and $22j > 0$, so $d(2^k)$ uniquely wins and strictly exceeds $B_n$. Discarding $v_2(E(n)) > 11$ removes the single class $n \equiv \xi \pmod{512}$ (density $2^{-9}$); on the complement $d(n) \ge 22n - 10 > B_n$ for $n \ge 16$, and earlier contenders require $v_2(n - i) \ge 22i - 9$ ($i \ge 1$), costing upper density at most $\sum_{i \ge 1} 2^{-(22i - 9)} = 2^{-13}/(1 - 2^{-22})$, leaving lower density $\ge 1 - 2^{-9} - 2^{-13}/(1 - 2^{-22}) > 0.99792 > 997/1000$. The all-index tie decision rule (retaining terms with depth $e > l$, scaling by $2^D \bmod 2^{D-l}$) is exact.
   - **13-node crossing (line 38):** Independently verified `CROSS` sums to $\ln 2$ (exact valuation `{2: 1}`), slowest contraction $\max |x|^h = 2^{-120}$ with nonzero parity leading constants $-182587/480480$ on both parities ($P_n = 120n + \log_2 n + O(1)$), and the two top rows $(8, -7, 24, -532)$ and $(8, -3, 24, 350)$ have $-532 \equiv 0 \pmod 4$, $350 \equiv 2 \pmod 4$, giving $v_2(N(m)) = 1$ identically for all $m \ge 1$. Endpoint depth is $192n + 2 + v_2(n)$, submaximal rows are $\le 190n + 4 + \lfloor\log_2(24n)\rfloor$ (below endpoint for $n \ge 16$, and direct exact checks confirm $n = 1\dots 24$), contenders $24n - 8j$ require $v_2(3n - j) \ge 64j + v_2(j)$ (first possible at $n = (2^{64}+1)/3 > 2^{62}$, upper density $\le 2^{-64}/(1 - 2^{-64})$), and powers of two attain the endpoint cleanly.
   - **CRT splits, masking obstruction, and 86 transition shifts (lines 40–46):** Independently verified depths $195$ (24-node $n=9$) and $194$ (13-node $n=1$) at shift $120$, $Q \cdot \varepsilon_{\mathrm{lo}} > 1$ for all 5 approximants (blocking B3.3 lcm exclusion for every test denominator), and the masking perturbation $S + t/2^P$ ($P = \lfloor P_n \rfloor < a_n$). Audited all three transition-certificate branches in `transitions()` (`phase42_exploitation_astra.py:213-237`):
     - Same-sign $+1$: $R_S, R_T \in [1/4, 3/4]$ with $\lfloor S \rfloor = m$, $\lfloor T \rfloor = m + 1 \implies m + 1 + 1/4 \le X < m + 1 + 3/4 \implies \{X\} \in [1/4, 3/4)$.
     - Same-sign $-1$: $S - X, T - X \in [1/4, 3/4]$ with $\lfloor S \rfloor = m$, $\lfloor T \rfloor = m + 1 \implies m + 1/4 \le X < m + 3/4 \implies \{X\} \in [1/4, 3/4)$.
     - Opposite-sign straddling: $X - S \in [1/4, 3/4]$, $T - X \in [1/4, 3/4]$, $\lfloor S \rfloor = \lfloor T \rfloor = m$ (which already implies $T - S < 1$) $\implies m + 1/4 \le X < m + 3/4 \implies \{X\} \in [1/4, 3/4)$.
     - Verified witnesses $j = 41$ (floors $2, 3 \bmod 4$, diff $1$) and $j = 309$ (equal floors, straddling remainders $(-397,-396)/1024$ and $(431,432)/1024$), and confirmed `(old, new, straddling) = (84, 86, 5)`.

2. **Polylog bank × minimal overlap $\mu = \Omega = 2$, $C_t \le 1$, and selective $\mathbb{Z}[1/\mathcal{S}]$ rescues (`Track C × C`, `w3-cross-track-exploitation-astra.md:48-74`):**
   - **Universal two-open-group lower bound (lines 50–54):** Audited every step for edge cases (singletons, equalities, non-record open groups, finite localizations $S \ni 2$):
     - Record groups $G_i$ ($u_1 < u_2 < \cdots$, $m_1 < m_2 < \cdots$) are infinite since every group is finite and $\bigcup G = \mathbb{N}_{\ge 1}$.
     - Because $M_N = \max_{u_G \le N} M_G$, every $G$ with $u_G < u_{i+1}$ has $M_G \le m_i$, giving $M_{u_{i+1}-1} = m_i$ and $M_{u_{i+1}} = m_{i+1}$ identically.
     - Under Gemini's strict-right definition $\Omega(N) = \#\{G : u_G \le N < M_G\}$, a singleton group is never open; crucially, **assuming $u_{i+2} < m_i$ automatically rules out $G_{i+2}$ being a singleton**, because record monotonicity forces $u_i < u_{i+1} < u_{i+2} < m_i < m_{i+1} < m_{i+2}$, so all three inequalities $u_k \le u_{i+2} < m_k$ ($k \in \{i, i+1, i+2\}$) hold strictly, giving $\Omega(u_{i+2}) \ge 3$! Hence $u_{i+2} \ge m_i$ for all sufficiently large $i$ (even if $u_{i+2} = m_i$, $u_{i+2} - 1 = m_i - 1$ still feeds the next step).
     - Composing the unrestricted lower bound $f(t) = t(\log_2 t - 2\log_2\log_2 t - C_S)$ (`GF-246` / Gemini Thm 3.1(d)) at $N = u_{i+1}$ yields $M_N = m_{i+1} \ge f(u_{i+2} - 1) \ge f(m_i - 1) \ge f(f(N - 1) - 1) = (1 - o(1)) N (\log_2 N)^2$. **Airtight.**
   - **Attainment $M_N \ll N(\log N)^8(\log\log N)^{40}$ with $\max \mu = \max \Omega = 2$, $C_t \in \{0, 1\}$ (lines 56–65):** Verified recursive cutoffs $X_{k+1} = R_k + 1$ with Astra's scalar bank $(X H(X), C X H(X)]$ and power-of-two marker $m_k \in (C X_k H(X_k), 2 C X_k H(X_k)]$: uniqueness of maximal depth gives $R_k = m_k + \log_2 m_k$; two stages later $u_{j+2} \ge X_{j+1} + 1 = R_j + 2$ and $v_{G_{j+2}} < 2^{1 - u_{j+2}}$ gives $\alpha_{j+2} \ge u_{j+2} \ge R_j + 2 > R_j + 1$, ensuring strict two-step disjointness in both chronology and reduced support, raw bit sum $B_{R_j + 1} \le 1$ infinitely often, hence future weighted sum $< 2$ and $C_t \in \{0, 1\}$ everywhere. For $X_{i-1} < N \le X_i$, $M_N \ll X_i H(X_i) \ll N H(N) H(C' N H(N)) \asymp N H(N)^2 \asymp N (\log N)^8 (\log\log N)^{40}$. Taking $N = X_i + 1$ rigorously shows $M_N \asymp N H(N)^2$ on a subsequence for this marker rule.
   - **Selective $\mathbb{Z}[1/\mathcal{S}]$ polylog rescues (lines 67–73):** Verified smooth-singleton compatibility: at every $p \mid u$ outside $\mathcal{S}$, an $\mathcal{S}$-smooth index $n$ satisfies $p \nmid n$ and $p \nmid b$, so $v_p(P_i(n)(u/b)^n/n^{s_i}) \ge n v_p(u) > 0$ (integral, leaving the finite pole test unchanged). Both ordinary banks $q \ell^a m$ ($H(p) \le m < 2 H(p) < p$, $\ell \mid b$) and small-prime shifted-depth Vandermonde banks $p^{e+K}\ell^a$ contain $p \notin \mathcal{S}$, so they never touch $\mathcal{S}$-smooth singletons; any prime $r \mid m$ with $r \mid u, r \notin \mathcal{S}$ occurs at $n > X_0$ where atoms are already $r$-integral; all other unprotected $r \mid m$ satisfy $r^{v_r(m)} \le m < p \le X$ and are cleared later in descending descent. Exact exponents from Astra Thm 2/3: $4s + 5$ with $(\log\log N)^2$, giving **17** for $\operatorname{Li}_3(2/3)$ ($s = 3$) and **21** for $\operatorname{Li}_4(3/4)$ ($s = 4$) at $\mathcal{S} = \{2, 3\}$ (both numerator-prime tests empty), and $(4, 20)$ for $s = 1$ (Stoneham isolation).

3. **Joint rays × super-logarithmic cutoff (`Track B × G`, `w3-cross-track-exploitation-astra.md:75-92`):**
   - Verified that $M \le S$ and $m_i \equiv 1 \pmod 3$ put all four ray seeds inside $F_S$'s native support with $Q \mid D$, and the factor $3$ in $3 k Q U$ keeps every marginal weight $c_m \equiv 1 \pmod 3$, leaving $Z_w \bmod 3$ unchanged ($v_3(Z_w) = 0$, $A = 0$) in Gemini Theorem B4.2(1).
   - Verified that taking $3^u \asymp \sqrt{N}/S$ in B4.1(4) balances $S \cdot 3^{k_0}/N \le 9 S^2 (\sqrt{N}/S)/N = 9S/\sqrt{N}$ against $1/(3^u + 1) \asymp S/\sqrt{N}$ and completion error $O_r(S(1 + T(S))(1 + \log N)^2/\sqrt{N})$, which via $\log T(S) \ll S \log\log S / \log S$ yields $O(N^{-\eta})$ uniformly across $M \le S \le c \log N \log\log N / \log\log\log N$ (for small $c > 0$) and $N^{-1/2+o(1)}$ for fixed $\gamma > 0$.
   - Verified reset-shift uniformity: because $m < M \le S$, every active breakpoint $m 3^j, M 3^j$ inside $[S 3^k, 3 S 3^k)$ has $j > k$ and is already an exact cell boundary, so subprobability Erdős–Turán on guarded reset shifts gives mass $\lambda$ times 1D Haar on the main diagonal.
   - Verified active-shift difference cancellation: completed layers of $Q U$ are integral (since $2^{-m_i 3^\ell} \equiv (-1)^{m_i} \pmod{3^{\ell+1}}$ and $\sum (-1)^{m_i} Q/m_i = 0$); on each partial sub-interval $[m_p 3^j, m_{p+1} 3^j)$, $z_p = \sum_{i \le p} (-1)^{m_i} Q/m_i \ne 0$ gives exact denominator $3^{j - 1 - v_3(z_p)}$ ($C = 1, T = 1$) for large $j$, so B4.1(2) bounds every fixed harmonic $h \ne 0$ by $O_h(\sqrt{3^j}(1 + j))$, summing to $O_h(\sqrt{N}\log N) = o(N)$, forcing $x_2 - x_1$ to have uniform circle measure with zero mass at $0$.
   - Verified sharp diagonal mass interval $[1 - 3\Delta/(2M),\, 1 - \Delta/(2m)]$ (both positive since $M < 2m$) and box discrepancy lower bound $\lambda_N x - x^r - o(1)$ maximized at $x = (\lambda_{\min}/r)^{1/(r-1)} \in (0, 1)$.

4. **Wildcard escalations (`Track D × W`, `w3-cross-track-exploitation-astra.md:93-160`):**
   - **Two binary geometric clocks for EVERY exact binary normality order $k \ge 1$ (lines 95–106):** Verified strictly positive coefficients $A, d - A \in \{1, \dots, d-1\}$; strict exponent ordering $(L-1)c^n < L c^n < (L-1)c^{n+1}$ even at $k = 1, L = 2, c = 4$; exact head alternation $2A \leftrightarrow A \pmod d$ (since $2^{-(L-1)} \equiv 2$ and $L \mid c^n$ for $n \ge 1$); carry avoidance even when $\gcd(A, d) > 1$ (every site $r/d = r'/d'$ with $0 < r < d$ has odd $d' \ge 2$, so $2^h r / d$ is at least $1/d' \ge 1/d$ below the next integer, and the geometric tail stays $< 1/(d 2^h)$ outside a fixed right guard); $O_{k, h}(\log N)$ prefix error; irrationality via $1/(dD)$ separation; exact order $k$ and failure at $k + 1$ ($2^{k+1} > L$); $\operatorname{Dim}_{FS} = 0$. Arbitrary-radix variant (lines 107–111) is sound mathematically once positive representatives are chosen in $\{1, \dots, d\}$ (see **Minor 2** below for the script replay).
   - **Single ternary Kempner–Mahler clock of unconditional exact order 1,000 + GRH Moree density (lines 113–128):**
     - **Unconditional theorem & order-1,000 certificate:** Verified ring identities modulo $2m = d - 1$ ($m$ odd, $9 \mid m$): $e = 1 + m$ obeys $e^2 \equiv e$; $t = 2m/3$ obeys $et \equiv t$ and $t^2 \equiv 0$; hence $c = 1 + 5(d-1)/6 = e + t$ satisfies $c^n \equiv e + n t \pmod{d - 1}$ for $n \ge 1$. With $a = 3^{-1} \bmod d$ and $\zeta = 3^{-t} \bmod d$ of exact order $3$, $3^{-c^n} \equiv -a \zeta^n \pmod d$, so heads cycle cleanly with zero preperiod through $(a, a(1-\zeta), 2a)$ (all nonzero modulo odd prime $d \ge 19$). By Sonnet Thm 2(ii), exact ternary order is $v_3(d - 1)$ and discrepancy is $2/d$. Independently re-verified the Lucas primality + primitive-root certificate for $d = 6446 \cdot 3^{1000} + 1$: $6446 = 2 \cdot 11 \cdot 293$ (all prime), $3 \nmid 6446$, $6446 \equiv 2 \pmod 4$, $3^{d-1} \equiv 1 \pmod d$, and $3^{(d-1)/q} \not\equiv 1 \pmod d$ for all four prime divisors $q \in \{2, 3, 11, 293\}$ of $d - 1$. This proves $\operatorname{ord}_d(3) = d - 1 \implies \varphi(d) = d - 1 \implies d$ is prime with $3$ primitive — **100% unconditional, zero GRH**. Also re-verified the 9-step head cycle directly with true `pow(c, n, d - 1)`.
     - **GRH-conditional Moree density:** Independently derived $\delta_k$ from first principles via Galois intersections $K_f \cap L_n$ for $f = 4 \cdot 3^k$, $a_0 = 1 + 2 \cdot 3^k$: $\mathbb{Q}(\sqrt{3}) \subset K_f$ with $(12/a_0) = -1$ kills all even $n$; for odd squarefree $n$, $K_f \cap L_n = \mathbb{Q}(\zeta_{\gcd(f, n)})$ gives $(1 - 1/3)/\varphi(f) = \frac{2/3}{4 \cdot 3^{k-1}} = \frac{1}{2 \cdot 3^k}$ times $\prod_{q > 3} (1 - 1/(q(q-1)))$ — exact match to line 125 and Moree's formula! Empirical cross-check over all 17,984 primes $\le 200{,}000$ gave ratio `1.0104` at $k = 2$ (906 primes vs predicted `0.049861`) and `1.0171` at $k = 3$ (304 primes vs predicted `0.016620`).
   - **Independent Stern heights on distinct polynomial clocks (lines 129–148):** Verified uniform interval mixing $O_d(B^{1-\eta})$ by tiling with aligned blocks of size $2^{j+e} \asymp \sqrt{B}$ (uniformly in the starting index $u$ because the reversible walk contracts from every reachable state and pushing forward by each fixed $e$-bit suffix preserves TV contraction); verified summation by parts against monotone gaps $\Delta_n \asymp T^{1 - 1/k}$ and Jensen/concavity sum $T^{1 - 1/k} P^\eta (\sum B_p)^{1 - \eta} \ll T^{1 - \eta(1/k - 1/k')}$; verified carry guard $O(\log T)$ per event ($O(T^{1/k_1} \log T) = o(T)$ total); verified exact convolution at $b = 2, d = 3, r = 2$: $\hat{p}_3(1) = -1/8$, $z = (-1/8)^2 = 1/64$, site masses $(11/32, 21/64, 21/64)$, zero frequency $(2 + 1/64)/3 = 43/64$, and arc discrepancy $(1 + 2/64)/3 = 11/32$. Also verified `mixed_digits()` tail bound `2 * (horizon + 2)` ($\sum_{j \ge 1} 2(H+j)2^{-j} = 2H + 4$).
   - **De Bruijn finite-endpoint discrepancy identity (lines 149–160):** Verified $L x_i = i + y_i$ where $\{y_i\} = \{x_i\}$ permutes the rotations, yielding $\max g_+ = (1 - x_0)/L$ and $\min g_- = -x_{L-1}/L$, hence $D_\infty = (1 + x_{L-1} - x_0)/L \in ((2 - 2/L)/L, 2/L)$ strictly.

5. **Lambert pricing obstruction (`Track E/F`, `w3-cross-track-exploitation-astra.md:161-164`):**
   - Verified: for $B = 2^\ell$ ($\ell \ge 2$), shifting by any number of radix-$B$ blocks multiplies value by $B^m \equiv 1 \pmod{B - 1}$, so any finite replacement of $\pm 2^i$ using nonnegative integer prices congruent to signed bit values modulo $B - 1$ has total price a nonnegative integer $\equiv \pm 2^i \pmod{B - 1}$, hence $\ge 2^i$ (for $+$) and $\ge B - 1 - 2^i$ (for $-$), both strictly in $(0, B - 1)$ and attained by the original unit. Scope is properly stated (same radix $B$, single units, leaving collective multi-unit savings intact).

---

### 1.2 Classified Findings for Deliverable 1 (`W3-Exploitation-Astra`)

#### Critical Findings
None.

#### Moderate Findings
None.

#### Minor Findings

- **[W3-M1] Minor — Incomplete congruence stated for $\xi \equiv 7 \pmod 8$ in prose proof**
  - **Location:** [`notes/phase42/w3-cross-track-exploitation-astra.md:32`](w3-cross-track-exploitation-astra.md)
  - **Issue:** Line 32 writes `Substitution gives E(1)=16 mod 32, E(3)=0 mod 32` and later concludes `This proves the formula, including \xi\equiv 7\bmod 8.` From $E(1) \equiv 16 \pmod{32}$, $E(3) \equiv 0 \pmod{32}$, and $E(t + 2^s) - E(t) \equiv 2^{s+3} \pmod{2^{s+4}}$, one deduces $\xi \equiv 3 \pmod 4$, not $\xi \equiv 7 \pmod 8$: distinguishing $3 \bmod 8$ from $7 \bmod 8$ requires $E(3) \equiv 32 \pmod{64}$ (which [`scripts/phase42_exploitation_astra.py:144`](../../scripts/phase42_exploitation_astra.py) actually verifies via `u = endpoint(n, 64)` and `elif n % 8 == 3: assert u == 32`).
  - **Independent check:** Exact evaluation gives $E(3) = 35{,}593{,}828{,}512 = 2^5 \cdot 1{,}112{,}307{,}141 \equiv 32 \pmod{64}$ and $\xi \equiv 3567 \pmod{2^{12}} \equiv 7 \pmod 8$.
  - **Drop-in repair:** In `notes/phase42/w3-cross-track-exploitation-astra.md` line 32, replace `Substitution gives $E(1)=16\bmod32$, $E(3)=0\bmod32$.` with `Substitution gives $E(1)\equiv 16\bmod32$ and $E(3)\equiv 32\bmod64$.`

- **[W3-M2] Minor — Arbitrary-radix replay produces zero coefficients (`a3 = 0` at $(2,1)$ and `a1 = 0` at $(2,2)$) instead of positive representatives**
  - **Location:** [`scripts/phase42_exploitation_astra.py:407-409`](../../scripts/phase42_exploitation_astra.py) (and clarification at [`notes/phase42/w3-cross-track-exploitation-astra.md:107`](w3-cross-track-exploitation-astra.md))
  - **Issue:** Line 107 of the note specifies choosing *positive* representatives $A, B, C$ modulo $d$ (i.e., in $\{1, \dots, d\}$). However, `endpoint_discrepancies()` computes `a2 = (1 - base) * r % d`, `a1 = (base * r - a2 * pow(base, -1, d)) % d`, `a3 = (-a1 - a2) % d`, reducing to $\{0, \dots, d-1\}$ without mapping $0 \mapsto d$ or asserting positivity. Independent check shows two of the 13 replayed pairs hit $0$: `(base=2, k=1)` ($d=3, r=2$) has `(a1, a2, a3) = (2, 1, 0)` (since $1 - 2b = -3 \equiv 0 \pmod 3$), and `(base=2, k=2)` ($d=15, r=12$) has `(a1, a2, a3) = (0, 3, 12)` (since $b^2 + b - 1 = 5 \mid 15$ and $3 \mid r$). The paper proof remains valid with representatives in $\{1, \dots, d\}$ (setting $0 \mapsto d$ keeps all modular heads identical and $A, B, C, A + C \le 2d$ bounded and strictly positive), but the script currently tests zero coefficients in those two cases.
  - **Drop-in repair:** In `scripts/phase42_exploitation_astra.py` lines 407–409, replace with:
    ```python
    a2 = (1 - base) * r % d or d
    a1 = (base * r - a2 * pow(base, -1, d)) % d or d
    a3 = (-a1 - a2) % d or d
    assert a1 > 0 and a2 > 0 and a3 > 0
    ```
    And in `notes/phase42/w3-cross-track-exploitation-astra.md` line 107, optionally note `positive representatives in {1, ..., d} modulo d`.

- **[W3-M3] Minor — Embedded AST audit in `phase42_exploitation_astra.py` is slightly looser on `pow` than `research_tools.audit_zero_float`**
  - **Location:** [`scripts/phase42_exploitation_astra.py:28-33`](../../scripts/phase42_exploitation_astra.py)
  - **Issue:** `audit()` checks `if name == "pow" and len(node.args) != 3`, which would not reject `pow(2, -1, None)`, keyword arguments (`pow(2, -1, mod=None)`), or starred arguments (`pow(*args)`). The script's own code contains zero such calls and is 100% exact integer/`Fraction` arithmetic; this is purely a defensive hardening gap in the embedded self-audit.
  - **Drop-in repair:** Match `research_tools.audit_zero_float` by requiring `not node.keywords`, `not any(isinstance(a, ast.Starred) for a in node.args)`, and `not (isinstance(node.args[2], ast.Constant) and node.args[2].value is None)` whenever `name == "pow"`.

---

## 2. Adversarial Audit of Deliverable 2 (`W2-Utility-Sol`)

### 2.1 Zero-Float Discipline, Action Audits, CLI Handling, and Non-Tautological Tests

- **Zero-float discipline (100% pass):**
  - All 8 new actions (`log-identity`, `log-pareto`, `log-dual`, `dyadic-packet`, `quadratic-word-law`, `coupled-recoding`, `stern-residues`, `kempner-mahler`) and all their helpers reside at `scripts/representation_synthesis.py:3924-4797`, strictly below the `twisted_bank` partition (`line 2986`). `audit_exact_sources()` (`lines 4800-4827`) audits the entire post-`twisted_bank` section with `checked_powers=False, imports=None` (forbidding float/complex literals, true division `/`, dynamic `**`, unguarded `pow`, and all forbidden builtins/attributes).
  - Audited every pre-`twisted_bank` helper called by the 8 new actions (`factor`, `depth`, `log_system`, `log_tail`, `log_near_one`, `log_integer`, `target_enclosure`, `logarithm_prefix`, `cutoff_bands`, `cutoff_error`, `binary_period`, `precision_bits`, `solve_columns`, `cyclic_prices`, `math.{comb, factorial, gcd, isqrt, lcm, prod}`, `research_tools.integer_power`): every operation stays strictly within exact `int` and `Fraction` arithmetic.
  - Verified `research_tools.py` (`lines 727-736, 788, 799`) routes all 8 actions through `load_json(..., parse_float=reject_inexact, parse_constant=reject_inexact, object_pairs_hook=unique_object)` and `BOUNDED_SOURCES` (covering `PHASE40_SOURCES | PHASE41_SOURCES | PHASE42_SOURCES`), temporarily lifting `int_max_str_digits` only for `json.dumps` output inside `try ... finally`.
- **Action-by-action mathematical verification (all 8 actions):**
  1. `log-identity` (`lines 3924-4050`): Verified `log_precision_enclosure` (`1 <= unit < 2` for all `0 < slow < 1`), parity leading-tail sign factor `(-1 if x > 0 and j * h % 2 else 1)`, rational-weight endpoint sum `sum(a / h)`, negative-target handling via `magnitude = max(log_lo, -log_hi)` in `cutoff_bands`, directed-interval monotonicity of `rho`, `delta`, `combined`, and `height_rate` (with `reversed(ln2)`), and sample Weyl bound (`known_primes` covers all odd primes in `shifted.denominator`). Verified edge cases: `target = 1/2`, `slow = 3/4` with omitted `budget` (falls back cleanly to `Fraction` `lower`), `target = 1` cancelling rows, same-$x$ distinct-slope rows, and parity-0 cancellation (`rows = [["1/2", 1, 3], ["-1/2", 1, 1]], target = "27/16"`).
  2. `log-pareto` (`lines 4052-4083`): Verified 15-coordinate dominance logic (endpoint contact `[1, 2]` vs `[2, 3]` gives weak comparison only; strict requires `a[1] < b[0]` or strict superset on `protected_prime_powers`/`templates`; rejects mismatched shifts or incomplete profiles). See **Minor [W2-m3]** regarding Wave I's Metric 1/2 budget-normalization behavior.
  3. `log-dual` (`lines 4085-4144`): Verified both alphabet mode (cell endpoints `h // hi` on right-closed `(lo, hi]`, empty pool, `target = 1` returning `no_exclusion`, full 264-column `depth=191` dual exclusion and `depth=192` non-exclusion) and explicit matrix mode (rectangularity, 0-column matrices, both `y^T M = 0` and `y^T b = 1`).
  4. `dyadic-packet` (`lines 4146-4180`): Verified exact indexing of `deep_tail_gaps` and `deep_tail_bound` against Gemini Theorem 2.2(a) (including multi-way top ties and intermediate ties, plus `[1, 2]` two-power-of-two case). Found missing input upper bound (**Moderate [W2-M1]**) and negative `exponent_gap` when `d != other` (**Minor [W2-m1]**).
  5. `quadratic-word-law` (`lines 4183-4443`): Audited every piece — `rational_root`, `eventual_sign` (Newton forward-difference jet), square-class merging (`end - gamma` is automatically integral at coincident $m$), `span = lcm(d, 2 * clock)` (exact even for half-integer $A_i = (2k+1)/2$), smooth-denominator shift `shifted = (base**stride)**k`, finite overrides via `delta`, `first_clock_volume` (`Counter.update`/`subtract` exact `Fraction` addition/subtraction), and `quadratic_phase_law`. Independently cross-checked against direct exact long division (20,000–24,000 digits) on: (a) two same-class negative-$B$ different-$\gamma$ streams ($Q_1 = (n-2)^2$, $Q_2 = (n-2)^2 + 1$, $d = 3$); (b) smooth-denominator + negative-$B$ + transient sign + rational exception + `stride=2, offset=1` (`d = 6`); (c) composite `base = 6, d = 14, stride = 2, offset = 1, constant = -1/3`; and (d) half-integer $Q_1(2n) = Q_2(n)$ exact even-index cancellation. Every empirical distribution matched the engine's exact prediction within finite-prefix error.
  6. `coupled-recoding` (`lines 4445-4620`): Independently verified `negative_recoding_cost` against an exhaustive Bellman–Ford DP over 4 price vectors (`[1,2,4]/[6,5,3]`, `[1,2]/[2,1]`, `[1,2]/[4,2]`, `[2,3,5]/[7,6,4]`) and all magnitudes $0 \le m \le 64$ and all phases — 100% exact agreement. Verified `finite_recoding` Caro–Wei bound $S^2 / (S + 2E)$, and verified all Track F formulas (`saving_free_distance`, `recoding_sieve_degree`, `tagged_recoding` tag mass, overlap sum $\sum_{t=1}^{n-1} \lambda^{n+t}/((n-t)!(t!)^2)$, active-site cap, and octal/base-four bounds) against `w1-lambert-astra.md` §6.
  7. `stern-residues` (`lines 4623-4646`): Verified exact $p_d(r) = A_d(r) B_d(r)/d$ against Astra Theorem 1 and independently cross-checked brute-force Stern partial sums $H(n) \bmod 12$ over $n < 65{,}536$ (max error `0.000722`, exact 0 counts on $r \equiv 3 \pmod 4$). Found missing cap when `"residue"` is omitted (**Moderate [W2-M1]**).
  8. `kempner-mahler` (`lines 4648-4783`): Audited `mahler_heads`, exact $O(d)$ cyclic discrepancy identity $1/d + \max P_j - \min P_i$ (`centered_prefixes`), convex-hull `envelope_breaks` + `discrepancy_segment`, polygon vertex recursion, and `exact_order` loop (`scale <= d`). Independently verified against Sonnet's oscillating polygon table for `(2, 2, 5)` (`1/5, 16/31`), `(2, 2, 7)` (`2736/16457, 2816/5461`), and `(10, 2, 7)` (`1/7, 2816/5461`), plus composite base `(6, 3, 13)` (`zero_free_reptend`, order 1, discrepancy `2/13`), `d = 1`, and `d = 2`. Found unguarded bit-size blowup on large `(c, len(heads))` (**Moderate [W2-M1]**) and minor `d = 2` reciprocity metadata (**Minor [W2-m2]**).
- **Non-tautological test audit (`scripts/test_representation_synthesis.py:1636-1902`):** Audited all 14 new test methods in `Phase42UtilityTests`. **None are tautological:** every test checks independent mathematical invariants, external Wave I witnesses/enclosures (24-node rates, 191-alphabet dual vector `[-640/441]`, Gemini's $G_{91}/G_{171}/G_{715}$ recomputed via raw `Fraction(1, n << n)`, polygonal/quartic radicals, Track F saving floors, Sonnet's `(2,2,37)`, `(3,2,163)`, `(3,4,1459)`, `(2,2,3)`, `(2,2,57)` exact extrema), and adversarial negative controls (forged dual, budget exceeding slope, invalid cyclic prices, non-coprime `d`, float JSON rejection).
- **CLI error-handling audit:** Independently tested both `scripts/representation_synthesis.py` and `scripts/research_tools.py synthesis` on duplicate JSON keys, `NaN`, malformed JSON syntax, missing input files, float inputs (`4.0`), and booleans masquerading as integers (`{"modulus": true}`): every case exited cleanly with code `2` and an informative error message. Also confirmed `SearchLimit` returns `{"status": "incomplete_search", "source": ...}` cleanly.

---

### 2.2 Classified Findings for Deliverable 2 (`W2-Utility-Sol`)

#### Critical Findings
None.

#### Moderate Findings

- **[W2-M1] Moderate — Missing `SearchLimit` resource caps in `dyadic-packet`, `stern-residues`, and `kempner-mahler`**
  - **Locations:**
    - [`scripts/representation_synthesis.py:4150-4157`](../../scripts/representation_synthesis.py) (`dyadic_packet`)
    - [`scripts/representation_synthesis.py:4626-4645`](../../scripts/representation_synthesis.py) (`stern_residues`)
    - [`scripts/representation_synthesis.py:4744,4758-4768`](../../scripts/representation_synthesis.py) (`kempner_mahler`)
  - **Issue:** All eight Phase 42 actions are registered in `BOUNDED_SOURCES` (which translates `SearchLimit` into structured `incomplete_search` responses), and the other five actions rigorously bound memory/work. Three new actions still allow valid inputs to trigger unbounded memory allocation or hangs:
    1. `dyadic_packet` imposes no bound on `len(raw)` or `max(raw)` before evaluating `odd << E` (`E >= max(raw)`). Passing `{"indices": [1000000000]}` attempts to allocate a ~125 MB integer (and larger values OOM).
    2. `stern_residues` omits an upper bound on `d` so `residue` queries work at $d = 10^{40} + 1$ in $O(1)$ time, but when `"residue"` is omitted, `[weight(r) for r in range(d)]` attempts to construct $d$ `Fraction` objects with no `SearchLimit` check.
    3. `kempner_mahler` bounds `len(heads) * d <= 1_000_000` (line 4744) while allowing `c` up to `100_000` and `len(heads)` up to `75_000`; in the oscillating polygon branch, `denominator = integer_power(c, len(rows)) - 1` produces rationals of bit length $\Theta(q \log_2 c)$ stored across $q \cdot d$ vertex entries, so valid inputs within `len(heads) * d <= 1_000_000` (e.g., $d \approx 200, q \approx 5000, c = 10^5$) can allocate multi-gigabyte vertex tables.
  - **Drop-in repairs:**
    1. In `dyadic_packet` (after line 4152):
       ```python
       if len(raw) > 4096 or max(raw) > 100_000:
           raise SearchLimit("dyadic packet exceeds 4096 terms or maximum index 100000")
       ```
    2. In `stern_residues` (before line 4645):
       ```python
       if d > 100_000:
           raise SearchLimit("full Stern residue table exceeds 100000 entries; pass a specific residue")
       ```
    3. In `kempner_mahler` (at line 4744, or right before line 4758):
       ```python
       if len(rows) * d * c.bit_length() > 1_000_000 or len(rows) * c.bit_length() > 20_000:
           raise SearchLimit("Kempner–Mahler polygon vertex bit size exceeds the exact budget")
       ```

#### Minor Findings

- **[W2-m1] Minor — Negative `exponent_gap` emitted for non-matching odd parts in `dyadic_packet`**
  - **Location:** [`scripts/representation_synthesis.py:4162-4166`](../../scripts/representation_synthesis.py)
  - **Issue:** For two-term packets where `d != other` and `f < e` (e.g., `indices = [4, 5]`, where $f(4) = 6 > 5 = f(5)$), `gap = f - e` evaluates to `-1` and is emitted as `"exponent_gap": -1`. The modular call `pow(2, gap, d)` is safely short-circuited by `d == other and ...` (when `d == other`, $n_1 < n_2 \implies f > e$ strictly), so no runtime error occurs, but returning a negative gap outside the shared-odd-part criterion is misleading.
  - **Drop-in repair:** Emit `"exponent_gap": gap if d == other else None` (or `abs(f - e)`).

- **[W2-m2] Minor — `reciprocity` metadata emitted for even prime `d = 2` in `kempner_mahler`**
  - **Location:** [`scripts/representation_synthesis.py:4730-4738`](../../scripts/representation_synthesis.py)
  - **Issue:** Sonnet's Theorems 2 and 3 (`notes/phase42/w1-wildcard-sonnet.md:116,131,139`) explicitly scope the prime-primitive-root dichotomy and quadratic-reciprocity barrier to *odd* primes (`d > 2`). Because `prime = d > 1 and factor(d) == {d: 1}`, inputs such as `(base=3, c=2, d=2)` set `prime_primitive_root = True` and attach a `"reciprocity"` dictionary. All computed values (`branch="polygon"`, discrepancy `[1/2, 2/3]`, `odd_positive_order_allowed=False`) remain mathematically accurate, so this is purely a theorem-scope metadata slip.
  - **Drop-in repair:** Change line 4730 to `prime = d > 2 and factor(d) == {d: 1}` (since `d = 2` can never enter `zero_free` anyway — every odd `base` has `heads = [1, 0]` or `[0]` mod 2).

- **[W2-m3] Minor — `log-pareto` Metric 1/2 normalization rewards artificially weaker `budget` at `shift = 0` (also exercised in `test_log_pareto`)**
  - **Location:** [`scripts/representation_synthesis.py:4034-4035`](../../scripts/representation_synthesis.py) and [`scripts/test_representation_synthesis.py:1681-1686`](../../scripts/test_representation_synthesis.py)
  - **Issue:** Faithfully implementing Sol's Wave I profile convention (`w1-rep-search-sol.md` Metrics 1–2), `profile["actual_precision"]` stores `(-upper/budget, -lower/budget)` while `profile["guaranteed_precision"]` is constant `(-1, -1)`. Consequently, on the exact same representation (`CC01` at `shift = 0`, where `steps = 1` for both), declaring a *weaker* nominal budget (`budget = 3` vs `budget = 6`) strictly dominates the tighter guarantee (`left_dominates = True`), and `test_log_pareto_uses_all_metrics_and_requires_strict_gain` uses this self-comparison as its primary positive dominance case.
  - **Drop-in repair:** Keep the Wave I 15-coordinate schema if backward compatibility with `w1-rep-search-sol.md` is desired, but add a `test_log_pareto` case comparing two genuinely distinct representations (e.g., `CC01` vs Taylor at a common shift) alongside the single-metric perturbation checks, and document that comparing distinct nominal budgets on the same representation is only meaningful when both budgets are tight (or omit `"budget"` to use the canonical `int(lower)` default).

- **[W2-m4] Minor — Unreduced intermediate `integer_power(base, stride)` in `quadratic_phase_law`**
  - **Location:** [`scripts/representation_synthesis.py:4345`](../../scripts/representation_synthesis.py)
  - **Issue:** Line 4345 computes `radix_order(integer_power(base, stride) % d, d)`, materializing the full integer `base**stride` (up to $256^{4096}$, 32,768 bits) before reducing modulo `d`.
  - **Drop-in repair:** Replace `integer_power(base, stride) % d` with `pow(base, stride, d)` (already permitted by `audit_zero_float` and $O(\log \text{stride})$).

---

## 3. Independent Verification & Replay Log

All required commands and independent adversarial Python scripts were executed on the unmodified worktree at `38a7e08` (leaving zero stray files):

1. `python -B scripts/phase42_exploitation_astra.py` — **EXIT 0**:
   - `AST passed; 10 negative controls`
   - `depth: 64 endpoint residues, 91 unique maxima / 96, 24 crossings, 35 exceptional indices`
   - `transition shifts over 345: 84 86 straddling 5 added witnesses [(41, ('24', 3, 'T', 37, 1, 1)), (309, ('24', 22, 'T', 302, -1, 1))] five CRT and exclusion tests`
   - `packets: one depth-70 marker and 2 selective rescues`
   - `rays: 256 layer and endpoint triples`
   - `wildcards: 8 orders, 1020 cyclic words, 128 heads, 12 mixed-clock laws`
   - `atomic endpoints: 13 radix/order pairs, 12738 cyclic intervals`
   - `mixed quadratic/cubic Stern: 1370 guarded five-bit words`
   - `ternary prime clocks: 18 denominators, 50 order-divisor checks, 180 heads; maximum certified order 1000`
   - `pricing: 108 signed phase checks`
2. `python -m unittest discover -s scripts -p "test_*.py"` — **EXIT 0**: `Ran 400 tests in 61.793s — OK`.
3. `python scripts/portal.py check` — **EXIT 0**: `Portal verified: 443 registered results, 326 Markdown files, links, anchors, identifiers, topics and figures.`
4. **Independent exact sanity checks (ad-hoc stdin Python runs, zero files written):**
   - Verified `BEST` (24-node), `CROSS` (13-node), and `OLD` (12-node) exact prime valuation sums equal `{2: 1}`; verified `CROSS` slowest contraction $2^{-120}$ and both parity leading constants `-182587/480480`; verified `E(t)` dominance from $t \ge 2$, `E(3) = 35593828512 == 32 (mod 64)`, $\xi \equiv 3567 \pmod{2^{12}}$, exact even-$n$ depths for $n = 2\dots 30$, and `CROSS` exact depths for $n = 1\dots 16$.
   - Verified the 5 shift-120 depths (`123, 123, 193, 194, 195`), all 5 `Q * err_lo > 1`, and witnesses $j = 41$ (floors $2, 3 \bmod 4$, diff 1) and $j = 309$ (diff 0).
   - Identified the exact two zero-coefficient pairs in `endpoint_discrepancies`: `(2, 1)` (`a3 = 0`) and `(2, 2)` (`a1 = 0`).
   - Independently verified the order-1,000 Lucas certificate for $d = 6446 \cdot 3^{1000} + 1$ ($q \in \{2, 3, 11, 293\}$) and 9-step true-exponent head cycle; empirically checked Moree's GRH density $\delta_k$ over all 17,984 primes $\le 200{,}000$ (empirical/predicted ratios `1.0104` at $k = 2$, `1.0171` at $k = 3$).
   - Independently cross-checked all 8 `W2-Utility-Sol` actions on edge cases and against independent exact engines: Sonnet's `(2,2,5)`, `(2,2,7)`, `(10,2,7)` polygons; composite base `(6,3,13)`; brute-force Stern $H(n) \bmod 12$ ($N = 65{,}536$, max error `0.000722`, zero hits at $r \equiv 3 \pmod 4$); Bellman–Ford DP verification of `negative_recoding_cost` across 4 price vectors $\times$ 65 magnitudes; direct 10,000–24,000-digit long-division verification of `quadratic-word-law` across negative-$B$, different-$\gamma$, smooth-denominator, composite base 6, rational-exception, and half-integer even-cancellation cases; `SearchLimit` handling; and CLI error handling (duplicate keys, `NaN`, malformed JSON, missing file, boolean-as-int) across both `representation_synthesis.py` and `research_tools.py synthesis`.
