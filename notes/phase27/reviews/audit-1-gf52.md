# Phase 27 Stage 0.2 — Independent Deep Mathematical Audit 1: `GF-52` (Theorem C5.3 and the Related-Radix Base-$2^s$ Transfer)

**Audit date:** 28 November 2026
**Worktree:** `C:\Users\chaos\.t3\worktrees\MathematicsResearch\research-phase-20-gener-b08235755636abff`. The audit was read-only apart from this report. No other repository file was modified and nothing was committed. Python 3.13 ran directly on Windows (no WSL). All verification code ran in memory and left no temporary files. One read-only `grep` of the pinned Mathlib copy was run on `hail`.

**Audited targets:**
- [`notes/phase26/mesoscopic-carry-correlations.md`](../../phase26/mesoscopic-carry-correlations.md): §0 definitions (lines 35–44), Theorem C5.3 statement and proof (lines 600–704), attribution (lines 612, 720), reproduction table (line 741), proposed entry (line 756).
- [`scripts/phase26_mesoscopic_carries.py`](../../../scripts/phase26_mesoscopic_carries.py): §6.6, C5.3 checks (lines 2612–2749).
- [`docs/registry/GF.toml`](../../../docs/registry/GF.toml): entry `GF-52` (lines 936–947), plus `GF-36`, `GF-40`, `GF-44` for the corollaries.
- [`docs/benchmarks/classical-constants.toml`](../../../docs/benchmarks/classical-constants.toml): `BC-37` (line 908), `BC-38` (line 936), `BC-39` (line 962).
- Cross-checked: `GF-42` Open Question 4 ([`notes/phase25/generalized-lambert-and-eplus.md`](../../phase25/generalized-lambert-and-eplus.md) §8.2); `GF-36` Theorem 6.1 ([`notes/phase24/dense-digit-mass-and-lambert.md`](../../phase24/dense-digit-mass-and-lambert.md) line 270); Lean infrastructure in `NormalityChecker/` (`Basic.lean`, `SimpleNormalityKernel.lean`, `DigitMassTransfer.lean`, `NafGeometricTransfer.lean`, `Phase22Cores.lean`, `Phase24Cores.lean`, `HigherOrderTower.lean`).

> **Cross-model review is not independent human peer review.** An AI model (Claude Opus 5.5) wrote this audit of proofs and scripts that AI models drafted and reviewed earlier. It does not replace refereeing by an independent human specialist. Nothing in it changes any benchmark status.

---

## 1. Verdict: **`VALIDATED WITH REFINEMENTS`**

- **Theorem C5.3 is mathematically correct as stated.** I re-derived every step from scratch (§3) and found **0 Critical** and **0 Major** defects. The coefficient identities, square-modulus CRT planting, odd-target guard-bit lemma, good-candidate counting with the constant $\frac{79}{150} \ge \frac12$, isolation of the planted coefficient, containment inside $[0, N)$, distinctness of reading positions and the exponent constant $37/k$ all check out. They hold simultaneously for $E(2^k)$, $E_{\mathrm{odd}}(2^k)$ and $E_+(2^k)$ with one shared $m_0(t)$.
- **The independent verification agrees with the proof (§4):** 125,904 in-memory assertions, 0 failures. They include 1,399/1,399 predictions confirmed against *true* globally computed digits for $k = 1, 2, 3$ across all three series (147 of them with a negative tail $\varepsilon$), and 156/156 correct word readings across 13 toy CRT plantings for $k = 2, 3, 4$ in all three series.
- **The Phase 27 related-radix corollary is valid (§5).** Binary disjunctivity is equivalent to disjunctivity in every radix $2^s$. GF-52's quantitative bound transfers with *no* change to the exponent constant: white-box $N' \exp(-(37/k)(\log\log N')^3)$; black-box, one extra constant factor $e^{-37/k}$. The alignment loss (a factor $1/s$) is cancelled exactly by the change of prefix length $N = sN'$. The block-length loss affects only the threshold $N_0$.
- **Refinements (§2, §6):** six Minor findings (unneeded prime lower bound $3^{W-1}$ inflating $N_0$; unnamed classical inputs, Chebyshev and Mertens; the $E_+$ nonnormality citation; an overstated evidence label; registry wording; novelty phrasing). Five nits. Two optional constant improvements: R1 removes Mertens and gives $19/k$; R2 gives $9/k$. Neither is needed for validity.
- **Attribution:** the repository records consistently give Captain Sude (external Lean release `erdos-borwein-disjunctivity-elementary`, 8 September 2026, commit `d51e93e`) priority for $E(2)$. I **could not locate the external release** by web search, so this audit cannot independently confirm it (§7).

---

## 2. Findings Table

| ID | Severity | Location | Finding | Recommended action |
|---|---|---|---|---|
| — | **Critical** | — | None. | — |
| — | **Major** | — | None. | — |
| `m1` | Minor | note l. 631 | The requirement that planted primes exceed $3^{W-1}$ is **never used**: primes $\ge 5$ already give coprimality to $6$, and $p > S + S_2 + 10$ gives everything else. It is harmless for the qualitative theorem but forces $4\log_2 X \ge 3^{W-1}$ before "every planted prime is $\ll \log X$" holds. That makes $N_0(k, w)$ at least $2^{3^{W-1}/4}$, triple-exponential in $\ell$. Already at $\ell = 3$ ($W \le 31$) this term dominates the asymptotic threshold $X \ge \exp(e^{13})$. It is worse still for the base-$2^s$ super-word of length $s^2 L + s - 1$ (§5). | Replace with "primes $p \ge 5$" (keep $p > \max(4\log_2 X,\, S + S_2 + 10)$). |
| `m2` | Minor | note l. 635, 660 | "Zero external inputs" quietly relies on two classical elementary estimates. The first is a **Chebyshev-type prime supply**: at least $T_{\mathrm{pr}} = O(L^2)$ primes in $(y, Cy]$ with $y \asymp \log X$. The second is **Mertens' second theorem**, $\sum_{p \le Y} 1/p \le \log\log Y + O(1)$, used in condition (2). Neither is deep, but each should be named. For Lean, the pinned Mathlib (rev `fc4f59e`, checked on `hail`) has Chebyshev $\theta/\psi$ bounds, Bertrand and the weak PNT `Chebyshev.tendsto_theta_div_atTop`, but **no Mertens theorem**. | Name both inputs in the proof and the registry scope ("zero external inputs beyond the classical Chebyshev and Mertens estimates"), or adopt R1 (§6), which removes Mertens entirely. |
| `m3` | Minor | note l. 611; `GF.toml` l. 942, 945 | Corollary (1) cites "`GF-40` / `GF-44`" for $D^-(E_+(2^k); 2) > 0$. `GF-40` carries an external input (Topacogullari 2017, Thm 1.2). `GF-44` alone suffices: it is kernel-verified with zero external inputs and gives $D_N \ge 21/500$ eventually for every $k \ge 3$. Note also that the evidence is uneven. For $E(2^k)$, $D^- > 0$ is kernel-verified (`GF-36`). For $E_{\mathrm{odd}}(2^k)$ it is a paper proof with a finite certificate (`GF-36` Thm 6.1, $\limsup f_1 \le 0.38689$ at $k = 3$). | Cite `GF-44` as the source for $E_+$, and record which evidence level backs each family's nonnormality. |
| `m4` | Minor | note l. 604, 623; `GF.toml` l. 943 | The label "Paper proof + Finite certificate (zero-float)" overstates the role of computation. The proof needs no finite certificate beyond the trivial numerical inequality $(2/\ln 2 + 3)^2 < 35$. The script's toy plantings (l. 2689–2739) cover only $k = 3$, $\ell = 1$, isolation margin $2^{\ell+2}$ (the proof uses $2^{\ell+4}$), with a single bit read. | Relabel as "Paper proof (with finite sanity checks)", or widen the toys to the configurations in §4D. |
| `m5` | Minor | `GF.toml` l. 943 | The scope line "does not settle … base-$2^k$ disjunctivity for $k \ge 2$" reuses $k$, which is the stretch parameter everywhere else. If the §5 corollary is registered, the line also becomes false. | Write "base $2^s$ ($s \ge 2$)" now, and update the line if the corollary is registered. |
| `m6` | Minor | note l. 612, 720 | The novelty claims for the "unified $3^{W-1}$ planting" and the "odd-target guard-bit lemma" should be worded more modestly until someone compares them with Sude's source, which I could not inspect. Two points to note. The guard bit is only needed for the **signed** tail of $E_+$: the tails of $E$ and $E_{\mathrm{odd}}$ are nonnegative, so $\lfloor W + \varepsilon \rfloor = W$ anyway. The negative near-below terms of $E_+$ are handled by integer divisibility, not by the guard bit. | State novelty as (i) all $k \ge 1$ (closing `GF-42` OQ4), (ii) $E_{\mathrm{odd}}$ and $E_+$, (iii) a two-line signed-tail remark, and (iv) a paper constant that is not like-for-like with a Lean-verified one. |
| `n1` | Nit | note l. 619–621 | The guard-bit lemma holds on the half-open interval $[-1, 1)$: $\varepsilon = -1$ gives $W - 1$, while $\varepsilon = 1$ fails, e.g. $W = 111_2 \mapsto 1000_2$. It needs only $2^{\ell+2} \mid A$, so the proof's $2^{\ell+4}$ is two bits of slack. The leading `1` in $W$ is unnecessary. | Optional tightening. |
| `n2` | Nit | note l. 697 | "$\sum_{j > S_2} 2\sqrt{X + j}\,2^{-kj} \le 4\sqrt{X}\cdot X^{-1}$" treats $\sqrt{X + j}$ as uniform in $j$. Splitting $j \le X$ and $j > X$ gives $2\sqrt 2\, X^{-1/2} + (\text{negligible})$. The claim is true; I checked it numerically for $X = 2^{20}, \ldots, 2^{320}$ and $k \le 6$. | Add the split. |
| `n3` | Nit | note l. 627 | In $r = \lceil 2\log_2\log X\rceil$, say that the inner $\log$ is natural. Either convention works asymptotically. | Clarify. |
| `n4` | Nit | note l. 667 | The bound $2\tau(g_j)\log X$ is loose by a factor of 2: the hyperbola sum is $(1 + o(1))\,\tau(g_j)\log X$. | None needed (this slack is what R2 uses). |
| `n5` | Nit | note l. 637–639 | Absorbing $2r(L + O(1))$ and $W\log 3$ into "$(1 + o(1))$" needs $L$ large relative to $k$ and $W$. The constant $37/k$ is therefore *not* uniform in $k$. This is consistent with "$N \ge N_0(k, w)$" in the statement. | Optionally make $N_0(k, w)$ explicit. |

---

## 3. Line-by-Line Reconstruction of Theorem C5.3

Notation: $L = \log\log X$ (natural logarithms), $X = \lfloor N/k \rfloor$, $d_i(F)$ is the $i$-th fractional binary digit under the floor convention, $d_i = \lfloor 2^i F\rfloor - 2\lfloor 2^{i-1}F\rfloor$, and $a \in \{\tau, \tau_{\mathrm{odd}}, a_+\}$.

### 3.1 Coefficient identities (note l. 35–44) — ✓

- $E(2^k) = \sum_n \sum_{j \ge 1} 2^{-knj} = \sum_m \tau(m) 2^{-km}$.
- $E_{\mathrm{odd}}(2^k) = \sum_{d \text{ odd}} \sum_{j} 2^{-kdj} = \sum_m \tau_{\mathrm{odd}}(m) 2^{-km}$, with $\tau_{\mathrm{odd}}(2^e u) = \tau(u)$ for odd $u$.
- $\frac{1}{q^n + 1} = \sum_{j \ge 1} (-1)^{j-1} q^{-nj}$, so $a_+(m) = \sum_{d \mid m} (-1)^{m/d - 1}$. For $m = 2^e u$ ($u$ odd), the divisors with $m/d$ odd are $d = 2^e d'$ ($\tau(u)$ of them), and those with $m/d$ even are $d = 2^f d'$ with $f < e$ ($e\,\tau(u)$ of them). Hence $a_+(m) = (1 - e)\tau(u) = (1 - v_2(m))\,\tau_{\mathrm{odd}}(m)$.
- **Sign and vanishing:** $a_+(m) = 0 \iff e = 1 \iff m \equiv 2 \pmod 4$; $a_+(m) < 0 \iff e \ge 2$.
- **Majorant:** $|a_+(m)| = |1 - e|\,\tau(u) \le (e + 1)\tau(u) = \tau(m)$, and $\tau_{\mathrm{odd}} \le \tau$.
- **Multiplicativity:** all three functions are multiplicative, with local factors $a_+(2^e) = 1 - e$, $a_+(p^e) = e + 1$ ($p$ odd), $\tau_{\mathrm{odd}}(2^e) = 1$.
- **Odd coincidence:** for odd $m$, $\tau(m) = \tau_{\mathrm{odd}}(m) = a_+(m) > 0$.

These match the repository's Lean definitions (`aPlus n = (1 - v_2(n))·tauOdd n`, `aPlus_two_pow`, `aPlus_prime_pow_of_ne_two`, `aPlus_mul_of_coprime`). Verified in §4A.

### 3.2 Step 1, the guard bit and digit extraction (l. 615–623) — ✓ (`n1`)

$W = 2^{\ell+1} + 2\,\mathrm{val}_2(w) + 1$ has binary form `1`$\,w\,$`1` and is odd. For $\varepsilon \in [-1, 1)$, $\lfloor W + \varepsilon\rfloor \in \{W - 1, W\}$, and $W - 1$ differs from $W$ only in the least significant bit.

**Bridge to digits (implicit in the note; made explicit here).** If $2^J F = A + W + \varepsilon$ with $A \in 2^{\ell+2}\mathbb{Z}$ (possibly negative), then
```math
\lfloor 2^J F\rfloor \bmod 2^{\ell+2} = \lfloor W + \varepsilon\rfloor \in \{W - 1, W\}.
```
Since $\lfloor 2^J F\rfloor = 2^J\lfloor F\rfloor + \sum_{i \le J} d_i 2^{J-i}$, bit $p$ of $\lfloor 2^J F\rfloor$ is $d_{J-p}$ for $p < J$. Bit $\ell - i + 1$ of $W$ is $b_i$, so $b_i = d_{J - \ell - 1 + i}$: the word $w$ sits at digits $d_{J-\ell}, \ldots, d_{J-1}$, and its 0-based start is $n = J - \ell - 1$. This agrees with l. 699. The integer part of $F$ (e.g. $E(2) = 1.6067\ldots$) does not interfere once $J \ge \ell + 2$.

### 3.3 Step 2, parameters and planting (l. 625–645) — ✓ (`m1`, `m2`, `n3`, `n5`)

- $r = \lceil 2\log_2\log X\rceil$ gives $2^r \ge (\log X)^2$. Then $R = r + \lfloor 3L\rfloor + \ell + 4 = (2/\ln 2 + 3)L + O_w(1)$ and $S = \lfloor R/k\rfloor$, so $R - kS \ge 0$, and $Q_s = 1$ is allowed when $R = ks$.
- $T_{\mathrm{pr}} = r + SR - kS(S+1)/2 \le r + R^2/(2k)$, since $SR - kS^2/2$ is maximised at $S = R/k$. Checked for all $R \le 300$, $k \le 24$.
- **Prime supply:** $T_{\mathrm{pr}} = O(L^2)$ primes above $y \asymp \log X$, all at most $Cy$, need $\pi(Cy) - \pi(y) \gg y/\log y$ (Chebyshev). Then $\log p \le L + O(1)$. Bertrand alone gives $\log p = O(L^2)$, which is enough for a $(\log\log N)^4$ version; see §6, Lean milestone E1-a.
- $\log M_0 = \log 2 + W\log 3 + 2\sum_{\text{planted}}\log p \le (R^2/k + 2r)(L + O(1)) + O_w(1) = ((2/\ln 2 + 3)^2/k + o(1))L^3$, with $(2/\ln 2 + 3)^2 \le 34.63782 < 35$ (rational enclosure of $\ln 2$). Hence $M_0 \le \exp(35L^3/k) \le X^{1/4}$ for $N \ge N_0(k, w)$. Effective regime: for $k = 1$, the paper's own inequality $35L^3 \le e^L/4$ first holds at $L = 13$, i.e. $X \ge e^{e^{13}} \approx 10^{192{,}000}$ (before the `m1` term). So faithful-scale numerical tests are impossible, and §4D uses scaled-down toys.
- **CRT:** the moduli $2$, $3^W$, $P_0^2$ and $Q_s^2$ are pairwise coprime (disjoint prime sets, none equal to 2 or 3). The residues give: $m_0$ odd; $m_0 \equiv 3^{W-1} \pmod{3^W}$, so $v_3(m_0) = W - 1$; for $p \mid P_0$, $m_0 \equiv P_0 \pmod{p^2}$ with $p \nmid P_0/p$, so $v_p(m_0) = 1$; and $m_0 - s \equiv Q_s \pmod{Q_s^2}$, so $v_p(m_0 - s) = 1$ for $p \mid Q_s$. All of these hold for **every** $t$ because $M_0 \mid m_0(t) - m_*$. One residue system serves all three series, so there is no collision.

### 3.4 Arithmetic progression $u(t)$ (l. 651) — ✓

$\gcd(m_*, M_0) = 3^{W-1}P_0$: $m_*$ is odd and has exactly $3^{W-1}$; $P_0 \,\|\, m_*$; and $p \mid Q_s \Rightarrow m_* \equiv s \not\equiv 0 \pmod p$, since $p > S \ge s$. So $u(t) = a_0 + b_0 t$ with $b_0 = 6P_0\prod_s Q_s^2$ and $\gcd(a_0, b_0) = 1$. Hence $u(t)$ is coprime to $6P_0\prod Q_s$ for every $t$, and $u(t) \ge b_0 > 1$ gives $\omega(u) \ge 1$.

### 3.5 Step 3, candidates and good $t$ (l. 647–677) — ✓

- **Range:** $T = \lfloor (X - S_2)/M_0\rfloor$ and $T' = T - 1$ give $M_0 < m_0(t) < M_0 T \le X - S_2$. With $M_0 \le X^{1/4}$, $T' \ge X/(2M_0) \ge \frac12 X^{3/4}$.
- **(1) Squarefree:** any $p^2 \mid u$ has $p \ge 5$, $p \nmid b_0$ and $p \le \sqrt X$. For $p \le Y = T'^{1/2}$ there are at most $T'/p^2 + 1$ solutions; for $Y < p \le \sqrt X$, at most $1$ (since $p^2 > T'$). The bound $\sum_{p \ge 5} p^{-2} \le \frac1{25} + \sum_{k \ge 3} \frac{1}{(2k-1)(2k+1)} = \frac1{25} + \frac1{10} = \frac{7}{50}$ is a valid telescoping majorant; the true value is $\le 0.091137$. Excluded: $(\frac{7}{50} + o(1))T'$.
- **(2) $\omega(u) \le 3L$:** $Y \ge \frac12 X^{3/8}$ gives $\omega_{>Y}(u) < \log X/\log Y \le \frac83 + o(1)$, hence $\le 2$. Mertens gives $\sum_t \omega(u(t)) \le (1 + o(1))T'L$, and Markov excludes $(\frac13 + o(1))T'$. **Uses Mertens (`m2`).**
- **(3) Near-tail Markov:** planted primes exceed $S + S_2 + 10$, so they divide neither $m_* + j$ (for $p \mid P_0$: $m_* + j \equiv j$) nor anything involving $Q_s$ (where $m_* + j \equiv s + j$). Hence $g_j = \gcd(m_* + j, 2\cdot 3^W)$ divides $2\cdot 3^{\min(W, v_3(j)+1)}$; the three cases $v_3(j) < W - 1$, $= W - 1$, $\ge W$ were checked exhaustively for $W \le 8$. Also $\tau(m_0 + j) \le \tau(g_j)\,\tau(v_j)$, the hyperbola bound gives $\tau(v) \le 2\#\{d < \sqrt X : d \mid v\}$, only $d$ coprime to $b_j$ occur, and each such $d$ divides $v_j(t)$ for at most $T'/d + 1$ values of $t$. The average is $\le 4(W+1)\log X = o_w(2^r)$, so Markov at threshold $2^r/8$ excludes $o_w(T')$.
- **Combination:** $1 - \frac{7}{50} - \frac13 = \frac{79}{150} > \frac12$. ✓

### 3.6 Isolation of the planted coefficient (l. 679–699) — ✓

- $\tau(m_0) = \tau(3^{W-1})\,\tau(P_0)\,\tau(u) = W\cdot 2^r\cdot 2^{\omega(u)}$ because $P_0 u$ is squarefree and coprime to 6. Since $m_0$ is odd, the same value holds for $\tau_{\mathrm{odd}}$ and $a_+$. With $J = km_0 - V_0$, the planted term contributes exactly $W$.
- **Terms $m = m_0 - s$, $1 \le s \le S$:** $Q_s$ is odd and squarefree with $R - ks$ primes, and is coprime to $(m_0 - s)/Q_s$. Multiplicativity gives $a(m_0 - s) = 2^{R-ks}\,a((m_0 - s)/Q_s)$ for all three $a$, including the even $m_0 - s$ where $a_+$ may be $0$ or negative. The term is then $2^J a(m_0 - s)2^{-k(m_0 - s)} = a(\cdot)2^{ks - V_0} \in 2^{R - V_0}\mathbb{Z} \subseteq 2^{\ell+4}\mathbb{Z}$, using $V_0 \le r + \lfloor 3L\rfloor$ and the integrality of $\omega$.
- **Terms $m < m_0 - S$:** $k(S+1) \ge R + 1$, so the exponent is $\ge R + 1 - V_0 \ge \ell + 5$. ✓
- **Terms $m > m_0$:** $|\varepsilon| \le 2^{-V_0}\left(\frac{2^r}{8} + 4X^{-1/2}\right) \le \frac18 + o(1) < \frac14$ (see `n2`). ✓ So $2^J F = A + W + \varepsilon$ with $A \in 2^{\ell+4}\mathbb{Z}$ and $|\varepsilon| < \frac14$, and §3.2 applies.

### 3.7 Containment and distinctness (l. 699) — ✓

- **Containment:** $n(t) + \ell = J - 1 < k(X - S_2) \le N - kS_2 \le N - \log_2 X$, so $n(t) \le N - \ell - 1$ and every occurrence lies wholly inside $[0, N)$. Also $n(t) \ge 0$.
- **Distinctness (adversarial check):** for $t_1 < t_2$, $J(t_2) - J(t_1) = kM_0(t_2 - t_1) - (V_0(t_2) - V_0(t_1)) \ge kM_0 - \lfloor 3L\rfloor > 0$, because both $V_0$ values lie in $[r + 1, r + \lfloor 3L\rfloor]$ and $M_0 \gg L$. So $n(t_1) = n(t_2)$ is impossible, and the occurrences are in fact at least $kM_0 - 3L$ apart. Confirmed in every toy planting (§4D).

### 3.8 Final count (l. 700–704) — ✓

$\frac12 T' \ge X/(4M_0) \ge \frac{N}{5k}\exp(-\frac{35}{k}(\log\log N)^3)$, using $\lfloor N/k\rfloor \ge 4N/(5k)$ for $N \ge 5k$ and $\log\log X \le \log\log N$. This is $\ge N\exp(-\frac{37}{k}(\log\log N)^3)$ once $\exp(\frac{2}{k}(\log\log N)^3) \ge 5k$. ✓

### 3.9 Corollaries and scope — ✓ (`m3`)

- (1) Disjunctive nonnormality for $k \ge 3$ follows from $D^- > 0$: `GF-36` for $E$ (kernel-verified), `GF-36` Thm 6.1 for $E_{\mathrm{odd}}$ (paper proof with finite certificate), and `GF-44` for $E_+$ (kernel-verified).
- (2) Base-2 disjunctivity at $k = 1$ for `BC-37`/`BC-38`/`BC-39`. ✓
- The result resolves `GF-42` OQ4 (disjunctivity of $E(2^k)$, $k \ge 3$). ✓
- Benchmark entries `BC-37`–`BC-39` record `disjunctivity = "proved_disjunctive"` with `evidence = "paper"` and cite `GF-52`. This is consistent with the registry.

---

## 4. Independent In-Memory Verification

Everything below ran in memory through `python -B -` heredocs. Exact integer and `Fraction` arithmetic was used throughout, except for the explicitly marked floating or `Decimal` sanity checks in F. Factorisation used `sympy.factorint`; primality used `sympy.isprime` (deterministic below $2^{64}$, BPSW above). **Total: 125,904 assertions, 0 failures** (A 21,843; B 49,107; C 1,399; D 2,659; E 157; F 36,814; G 13,925).

| Block | Content | Result |
|---|---|---|
| **A** | Brute-force divisor sums from the Lambert definitions for all $m \le 3000$: $\tau$, $\tau_{\mathrm{odd}}$, $a_+ = \sum_{d \mid m}(-1)^{m/d-1}$; checks of $a_+ = (1 - v_2)\tau_{\mathrm{odd}}$, $a_+ = 0 \iff m \equiv 2 \pmod 4$, $\lvert a\rvert \le \tau$, odd coincidence, and 3,000 random coprime multiplicativity checks. Series identity: direct $\sum 1/(2^{kn} \mp 1)$ against $\sum a(m)2^{-km}$ to about 3,000 bits for $k = 1, 2, 3$ and all three series. | 21,843 pass |
| **B** | Guard-bit lemma, exhaustive over **all** words with $\ell \le 10$; $\varepsilon \in \{-1,\ -1 + 2^{-200},\ -\frac12,\ \pm 2^{-200},\ 0,\ \frac12,\ 1 - 2^{-200}\}$; $A \in \{0,\ \pm 2^{\ell+2}c,\ -2^{\ell+4}c\}$ with random 100-bit $c$. Sharpness: $\varepsilon = 1$ fails; $A = 2^{\ell+1}$ breaks the guard; an **even** target with $\varepsilon < 0$ fails (borrow), which shows why the target must be odd. | 49,107 pass (49,104 cases + 3 sharpness demos) |
| **C** | **True global digits.** The binary expansions of all nine series ($k = 1, 2, 3$) were computed exactly to 40,000 / 40,000 / 42,000 bits with rigorous tail intervals. Whenever a coefficient $a(m_0) = T\cdot 2^{V_0}$ ($T$ odd, $\ge 5$) happened *naturally* to satisfy isolation ($2^{\mathrm{bitlen}(T)} \mid$ every near-below term) and $\lvert\varepsilon\rvert < 0.9$, the middle bits of $T$ were compared with the true digits at $J - \ell, \ldots, J - 1$, $J = km_0 - V_0$. This independently tests §3.2 plus §3.6 against the real expansion. | **1,399/1,399 matched**; word lengths up to 4; 147 with $\varepsilon < 0$ |
| **D** | **Toy CRT plantings** with the exact structure of Step 2 ($P_0$, triangular $Q_s$, square moduli, $3^{W-1}$), scaled down so that $m_0 \le 10^{33}$. Each candidate $t$ is fully factored: $m_0 - s$ for $s \le S$ and $m_0 + j$ up to $j \approx (\log_2 m_0/2 + 40)/k$, with a rigorous $\tau(n) \le 2\sqrt n$ tail. Checks: $\gcd(m_*, M_0) = 3^{W-1}P_0$; $Q_s \,\|\, m_0 - s$; $2^{R-ks} \mid a(m_0 - s)$; $a(m_0) = W\,2^{V_0}$ for all three series; the near-below sum lies in $2^{\ell+2}\mathbb{Z}$; the planted window is read directly as $\lfloor\cdot\rfloor \bmod 2^{\ell+2}$ for **all three series at the same $t$**; distinct $J$ with gap $\ge kM_0 - \mathrm{cap}$. | **156/156 readings correct** (13 configurations × 4 good $t$ × 3 series), 2,659 pass |
| **E** | $k = 1$ planting with the paper's isolation margin $2^{\ell+4}$: $r = 2$, $R = 8$, $S = 8$, 30 planted primes, $M_0$ with 116 digits, 3 instances with $u(t)$ a probable prime. Structural checks only: CRT, gcd, $Q_s \,\|\, m_0 - s$, $\tau(Q_s) = 2^{R-s}$, cofactor coprimality, isolation exponents. At $k = 1$ the noise condition is inherently asymptotic (§3.3) and **cannot** be tested numerically at feasible sizes. | 157 pass |
| **F** | $(2/\ln 2 + 3)^2 \le 34.63782$, $(3/\ln 2)^2 \le 18.7324$, $(2/\ln 2)^2 \le 8.3255$; $\frac{79}{150}$ arithmetic; $\sum_{p \ge 5}p^{-2} \le 0.091137 \le \frac7{50}$; $T_{\mathrm{pr}}$ bound; $g_j$ divisibility; the tail inequality of `n2` (`Decimal`, 60 digits); the hyperbola average. | 36,814 pass |
| **G** | Base-$2^s$ transfer (§5): block identity on 300 random exact rationals; spacer-alignment lemma for $s \le 5$, $L \le 3$ at every embedding offset; the counting inequality $s\cdot\mathrm{Occ}_{2^s} \ge \mathrm{Occ}_2(w^*)$ on periodic, maximal-collision and random strings; the counterexample showing that naive repetition $u^s$ does **not** force alignment; a `[finite]` measurement on 20,000 bits of $E(2)$. | 13,925 pass |

**Block C breakdown** (instances / matched / instances with negative $\varepsilon$):

| $k$ | $E(2^k)$ | $E_{\mathrm{odd}}(2^k)$ | $E_+(2^k)$ |
|---|---|---|---|
| 1 | 0 / 0 / 0 | 0 / 0 / 0 | 47 / 47 / 22 |
| 2 | 171 / 171 / 0 | 91 / 91 / 0 | 126 / 126 / 70 |
| 3 | 649 / 649 / 0 | 198 / 198 / 0 | 117 / 117 / 55 |

At $k = 1$, the natural noise for $E$ and $E_{\mathrm{odd}}$ always exceeded the guard tolerance for $m_0 \le 40{,}000$. That is exactly the gap the planted factor $2^r$ closes asymptotically. For $E_+(2)$, signed cancellation produced 47 natural instances, 22 of them exercising the negative-$\varepsilon$ branch on the **true digits of $E_+(2)$**.

**Block D configurations** ($k$, $w$, $r$, cap on $\omega(u)$, isolation margin $g$ where $R - V_0 \ge \ell + g$; $R$, $S$, number of planted primes, digits of $M_0$; worst $\lvert\varepsilon\rvert$ over good $t$, including noisy ones that were skipped):

| $k$ | $w$ | $r$ | cap | $g$ | $R$ | $S$ | primes | $M_0$ digits | max $\lvert\varepsilon\rvert$ |
|---|---|---|---|---|---|---|---|---|---|
| 3 | `0` | 1 | 1 | 2 | 5 | 1 | 3 | 8 | 1.06 |
| 3 | `1` | 1 | 1 | 2 | 5 | 1 | 3 | 9 | 1.06 |
| 3 | `01` | 1 | 1 | 2 | 6 | 2 | 4 | 13 | 1.27 |
| 3 | `10` | 1 | 1 | 2 | 6 | 2 | 4 | 14 | 3.16 |
| 3 | `11` | 1 | 2 | 2 | 7 | 2 | 6 | 20 | 0.56 |
| 3 | `000` | 1 | 1 | 2 | 7 | 2 | 6 | 21 | 0.79 |
| 3 | `1` | 1 | 1 | **4** | 7 | 2 | 6 | 17 | 0.82 |
| 3 | `0` | 2 | 1 | **4** | 8 | 2 | 9 | 24 | 1.52 |
| 2 | `0` | 1 | 1 | 2 | 5 | 2 | 5 | 13 | 4.14 |
| 2 | `1` | 1 | 1 | 2 | 5 | 2 | 5 | 14 | 6.14 |
| 2 | `10` | 1 | 1 | 2 | 6 | 3 | 7 | 22 | 4.51 |
| 2 | `01` | 2 | 1 | 2 | 7 | 3 | 11 | 33 | 2.02 |
| 4 | `101` | 1 | 1 | **4** | 9 | 2 | 7 | 29 | 0.77 |

Candidates with $\lvert\varepsilon\rvert \ge 1$ arise because the toy $r$ is tiny; they are the toy analogue of excluded condition (3). They were skipped, not counted as failures. Every candidate with $\lvert\varepsilon\rvert < 1$ read the planted word correctly in all three series.

---

## 5. Phase 27 Proposal: Related-Radix Disjunctivity (Base $2^s$) — **VALIDATED**

### 5.1 Definitions

$d^{(b)}_i(x) = \lfloor b^i x\rfloor \bmod b$. For a base-$b$ word $V$ of length $L$, $\mathrm{Occ}_b(x, V, N) = \#\{0 \le q \le N - L : d^{(b)}_{q+1}\cdots d^{(b)}_{q+L}(x) = V\}$, which counts occurrences wholly inside the first $N$ digits. In the repository encoding, $\mathrm{Occ}_b(x, V, N) = $ `wordCount b L x v (N + 1 - L)`, where `wordAt b L x n = ⌊b^L · fract(b^n x)⌋₊`.

### 5.2 Lemmas

**T1 (block identity).** For $s \ge 1$ and $q \ge 0$, $d^{(2^s)}_{q+1}(x) = \sum_{i=1}^{s} d^{(2)}_{sq+i}(x)\,2^{s-i}$. Equivalently, `wordAt (2^s) L x q = wordAt 2 (s*L) x (s*q)`, which is definitional up to `pow_mul`. So a base-$2^s$ occurrence of $V$ at position $q$ is the same thing as a binary occurrence of $\beta(V)$, the concatenated $s$-bit blocks of length $m = sL$, at binary start $sq$.

**T2 (spacer alignment).** Let $u = \beta(V)$, $|u| = m = sL$, and $w^* = (u\,0)^{s-1}u$, so $|w^*| = sm + s - 1 = s^2 L + s - 1$. If $w^*$ occurs in binary at start $n$, then $u$ occurs at $n + j(m+1)$ for **every** $0 \le j < s$. Since $m + 1 \equiv 1 \pmod s$, choosing $j \equiv -n \pmod s$ makes $s \mid n + j(m+1)$.

**T3 (counting).** For every real $x$, $s \ge 1$ and $N' \ge 1$:
```math
s\cdot\mathrm{Occ}_{2^s}(x, V, N') \;\ge\; \mathrm{Occ}_2(x, w^*, sN').
```
*Proof.* Map each binary start $n$ of $w^*$ to $q(n) = (n + j_n(m+1))/s$. The aligned copy ends at $n + j_n(m+1) + m \le n + |w^*| \le sN'$, so $q + L \le N'$. The preimages of $q$ are among $\{sq - j(m+1) : 0 \le j < s\}$, so each fibre has at most $s$ elements. $\square$

The fibre bound $s$ is attained in general (block G tests strings of the form $(u\,0)^{200}$). For GF-52's own occurrences, which are at least $kM_0 - 3L \gg s^2 L$ apart, the fibre size is $1$.

**Necessity of spacers.** Plain repetition $u^s$ does not work. In $x = 0.\overline{10}_2$, the word $0101$ occurs at every odd binary start, yet the base-4 digit $1 = $ `01` never occurs.

### 5.3 Quantitative transfer theorem

**Theorem T4.** Let $k, s \ge 1$, $F \in \{E(2^k), E_{\mathrm{odd}}(2^k), E_+(2^k)\}$, and let $V$ be any base-$2^s$ word of length $L \ge 1$. Then, for $N' \ge N_0(k, s, V)$:
```math
\mathrm{Occ}_{2^s}(F, V, N') \;\ge\; N' \exp\!\left(-\frac{37}{k}(\log\log N')^3\right).
```

*White-box proof.* The C5.3 proof actually yields $\mathrm{Occ}_2(F, w, N) \ge \frac{N}{5k}\exp(-\frac{35}{k}(\log\log N)^3)$ (l. 701). Apply this to $w^*$ at $N = sN'$ and use T3:
```math
\mathrm{Occ}_{2^s}(F, V, N') \ge \frac{1}{s}\cdot\frac{sN'}{5k}\exp\!\left(-\frac{35}{k}(\log\log sN')^3\right),
```
and $\log\log(sN') = \log\log N' + O(\log s/\log N')$, so the right side is eventually $\ge N'\exp(-\frac{37}{k}(\log\log N')^3)$.

*Black-box proof (headline C5.3 only).* $\mathrm{Occ}_{2^s} \ge N'\exp(-\frac{37}{k}(\log\log sN')^3)$, and $(\log\log sN')^3 \le (\log\log N')^3 + 1$ eventually. This gives the bound with an extra factor $e^{-37/k}$, or equivalently with any constant above $37/k$, e.g. $38/k$.

**Loss accounting.**

| Source | Loss |
|---|---|
| Alignment | None in position. Each $w^*$ occurrence yields an aligned $u$ within offset $(s-1)(sL+1)$. |
| Multiplicity | A factor $1/s$ from fibres of size at most $s$, cancelled exactly by measuring the binary prefix as $N = sN'$. |
| Block length $\ell^* = s^2L + s - 1$ | Only $N_0$ changes. With `m1` in place, $N_0 \ge 2^{3^{W^*-1}/4}$ with $W^* \approx 2^{\ell^*+2}$, triple-exponential in $s^2 L$. Without it, the slack $(35 - 34.638)L^3/k$ must absorb $W^*\log 3$, i.e. $L \gtrsim (3kW^*)^{1/3}$, which is "only" doubly exponential. |
| Exponent constant | None. |

### 5.4 Corollaries

- **T5.** For every $s \ge 1$: $x$ is disjunctive in base $2$ $\iff$ $x$ is disjunctive in base $2^s$. ($\Leftarrow$: every binary word is a factor of some aligned base-$2^s$ word.) I believe this equivalence is folklore and claim no novelty for it; I did not verify a specific citation.
- **T6.** $E(2^k)$, $E_{\mathrm{odd}}(2^k)$ and $E_+(2^k)$ are disjunctive in **every** radix $2^s$ for every $k \ge 1$. This includes `BC-37`–`BC-39` in bases $4, 8, 16, \ldots$, so these related radices would need no external inputs.
- **T7.** For $k \ge 3$, all three series are **disjunctively nonnormal in every radix $2^s$**.
  - For $E(2^k)$ this is kernel-verified simple nonnormality in every base $2^j$ (`GF-36`, `erdosBorwein_two_pow_not_simplyNormal_pow`).
  - For $E_{\mathrm{odd}}(2^k)$ it is `GF-36` Thm 6.1, a paper proof covering every base $2^j$.
  - For $E_+(2^k)$, combine `GF-44`'s base-2 order-4 nonnormality with the contrapositive of the existing `orderNormal_of_pow_orderNormal` (`Phase24Cores.lean:752`): $L_2$-normal in base $b^k$ implies $(k(L_2 - 1) + 1)$-normal in base $b$. Order monotonicity is also needed. Alternatively, use the elementary direction "normal in base $2^s$ ⇒ normal in base $2$".
  - Scope: this concerns related radices $2^s$ only. Nothing is implied for bases $3, 5, 6, 10, \ldots$
- The registry scope wording in `m5` would need updating if T4–T7 are registered.

---

## 6. Optional Refinements

These are not needed for validity. They were derived during this audit and need their own review before any registry use. They change no benchmark status.

- **R1 (Mertens-free, constant $19/k$).** Replace condition (2) with condition (2′): $\tau(u(t)) \le 4\log X$. The hyperbola count from condition (3), with $g = 1$, gives $\frac{1}{T'}\sum_t \tau(u(t)) \le (1 + o(1))\log X$, so Markov excludes at most $(\frac14 + o(1))T'$. Then $2^{\omega(u)} \le \tau(u)$ gives $\omega(u) \le \lfloor\log_2\log X\rfloor + 2$. Take $R := r + \lfloor\log_2\log X\rfloor + \ell + 6$, so that $R = (3/\ln 2)L + O_w(1)$ and $(3/\ln 2)^2 \le 18.733$. The good fraction is $\ge 1 - \frac7{50} - \frac14 - o(1) > \frac12$. Distinctness still holds because $\lvert\Delta V_0\rvert \le \log_2\log X + 2 < kM_0$.
- **R2 (constant $9/k$).** Combine R1 with $r := \lceil\log_2\log X\rceil + \lceil\log_2(3200(W+1))\rceil$. Condition (3) then excludes at most $32(W+1)\log X/2^r \le \frac1{100}$, $R = (2/\ln 2)L + O_w(1)$ and $(2/\ln 2)^2 \le 8.3255$. The good fraction is $\ge \frac35 - o(1)$, giving a count $\ge N\exp(-\frac{9}{k}(\log\log N)^3)$.
- **R3 (remark, not audited in detail).** Using squarefree moduli $p$ instead of $p^2$, and excluding the $t$ with $p^2 \mid m_0(t) - s$ (total fraction $\le \sum_{\text{planted}} 1/p = O(L^2/\log X) = o(1)$), would plausibly halve $\log M_0$ again, to about $4.16/k$.

---

## 7. Attribution and Novelty

- **Repository records are consistent.** `BC-37` `external_sources` records "Captain Sude 2026, release `erdos-borwein-disjunctivity-elementary` (8 September 2026, commit `d51e93e`)", a Lean-verified count of at least $N\exp(-70000(\log\log N)^3)$ for $E(2)$. The note (l. 612, l. 720), the `GF-52` statement and scope (Sude "retains priority for $E(2)$"), `CC.toml` l. 559 and `GF-42` OQ4 all agree.
- **External confirmation: not obtained.** A web search for the exact release name found no matching page. The release's existence, commit, exact statement (wholly-contained count versus starts $n < N$, threshold quantifiers) and proof technique therefore **could not be independently checked** in this audit. A human should verify the release URL and commit before any publication-facing priority statement.
- **What GF-52 adds, stated precisely** (see `m6`):
  1. $E(2^k)$ for every $k \ge 2$, which closes `GF-42` OQ4.
  2. $E_{\mathrm{odd}}(2^k)$ and $E_+(2^k)$ for every $k \ge 1$, which upgrades `BC-38` and `BC-39`.
  3. For $E_+$, signed tails are handled by the two-line odd-target guard-bit remark. Negative near-below coefficients are already handled by $2$-adic divisibility, and $E$, $E_{\mathrm{odd}}$ have nonnegative tails.
  4. A **paper** exponent constant $37/k$ (R2 would give $9/k$). It is not like-for-like with Sude's **Lean-verified** $70{,}000$.

  Whether the $\tau(3^{W-1}) = W$ encoding and the triangular $Q_s$ planting differ from Sude's construction cannot be judged without his source. No human literature search (MathSciNet/zbMATH) on disjunctivity of $E_{\mathrm{odd}}(2)$ or $E_+(2)$ has been done.

---

## 8. Lean 4 Formalization Readiness Checklist (Track E1)

### 8.1 Existing infrastructure (verified present in the repository)

- `NormalityChecker.shift`, `wordAt`, `wordCount` (`Basic.lean`, `SimpleNormalityKernel.lean`).
- `erdosBorweinPow`, `erdosBorweinPow_eq_divisor_series` (`DigitMassTransfer.lean:1756, 1770`).
- `erdosBorweinPlusPow`, `erdosBorweinPlusPow_eq_signed_series`, `aPlus`, `aPlus_two_pow`, `aPlus_prime_pow_of_ne_two`, `aPlus_mul_of_coprime` (`NafGeometricTransfer.lean:1123–1381`).
- `ClassicalBarriers.tauOdd`; `Phase22Cores.card_divisors_eq_succ_fac_two_mul_tauOdd`.
- `orderNormal_of_pow_orderNormal` (`Phase24Cores.lean:752`).

**Missing:** a general-$k$ `erdosBorweinOddPow k` and its $\tau_{\mathrm{odd}}$-series identity. Only the $k = 1$ constant `erdosBorweinOdd` exists, via `binaryLambert oddInd`.

### 8.2 Pinned Mathlib (rev `fc4f59e`, grepped on `hail`)

- **Present:** `Chebyshev.theta_le_log4_mul_x`, the $\psi$/`primeCounting` bounds in `NumberTheory/Chebyshev.lean`, `Chebyshev.tendsto_theta_div_atTop` (weak PNT, `LSeries/WeakPNT.lean:96`), and `Nat.exists_prime_lt_and_le_two_mul` (Bertrand).
- **Absent:** Mertens' theorems. Use R1, or formalize Mertens.
- **Expected but not individually confirmed** (check names on `hail`): CRT (`Nat.chineseRemainderOfList`), `Nat.Coprime.card_divisors_mul`, `Squarefree`.

### 8.3 Suggested milestones

| Milestone | Content | Prime input |
|---|---|---|
| **E1-a** (qualitative + $(\log\log)^4$) | Bertrand-only prime supply ($p_{i+1} \le 2p_i$ gives $\log p = O(L^2)$ and $\log M_0 = O(L^4) = o(\log X)$), proving every word occurs with count $\ge N\exp(-C(\log\log N)^4)$. Already enough for `BC-37`–`BC-39` disjunctivity at the **kernel-verified** level. | Bertrand only |
| **E1-b** ($(\log\log)^3$, any explicit constant) | Primes in $(y, 2y]$ from the weak PNT (or $(y, 8y]$ from Chebyshev $\theta$ bounds), giving $\log p \le L + O(1)$; with R1, no Mertens. | weak PNT / Chebyshev |
| **E1-c** (base-$2^s$) | T1–T4 in §5; elementary. | none |

### 8.4 Proposed Lean signatures

These are sketches; the names follow repository conventions.

```lean
namespace NormalityChecker.LambertDisjunctivity
open Real Filter

/-- Occurrences of the length-`L` base-`b` word `v` wholly inside the first `N` digits. -/
noncomputable def occCount (b L : ℕ) (x : ℝ) (v N : ℕ) : ℕ := wordCount b L x v (N + 1 - L)

def Disjunctive (b : ℕ) (x : ℝ) : Prop :=
  ∀ L v : ℕ, 0 < L → v < b ^ L → ∀ M : ℕ, ∃ n ≥ M, wordAt b L x n = v

noncomputable def erdosBorweinOddPow (k : ℕ) : ℝ :=
  ∑' n : ℕ, (1 : ℝ) / (2 ^ (k * (2 * n + 1)) - 1)

theorem erdosBorweinOddPow_eq_tauOdd_series {k : ℕ} (hk : 1 ≤ k) :
    erdosBorweinOddPow k = ∑' n : ℕ, (ClassicalBarriers.tauOdd (n + 1) : ℝ) / 2 ^ (k * (n + 1))

/-- Step 1 (sharp form, `n1`). -/
theorem oddTarget_guardBit {ℓ : ℕ} {A W : ℤ} {ε : ℝ} (hA : (2 : ℤ) ^ (ℓ + 2) ∣ A)
    (hW : Odd W) (hW0 : 0 ≤ W) (hWlt : W < 2 ^ (ℓ + 2)) (hε₁ : -1 ≤ ε) (hε₂ : ε < 1) :
    (⌊(A : ℝ) + W + ε⌋ % 2 ^ (ℓ + 2)) / 2 = W / 2

/-- Floor-to-word bridge (§3.2): reading start `J - ℓ - 1`. -/
theorem wordAt_eq_floor_mod {x : ℝ} {J ℓ : ℕ} (h : ℓ + 1 ≤ J) :
    (wordAt 2 ℓ x (J - ℓ - 1) : ℤ) = (⌊(2 : ℝ) ^ J * x⌋ % 2 ^ (ℓ + 1)) / 2

/-- Target coefficient (§3.6). -/
theorem coeff_threePow_mul_sqfree {W P : ℕ} (hW : 1 ≤ W) (hP : Squarefree P)
    (hP6 : Nat.Coprime P 6) :
    (3 ^ (W - 1) * P).divisors.card = W * 2 ^ P.primeFactors.card ∧
    ClassicalBarriers.tauOdd (3 ^ (W - 1) * P) = W * 2 ^ P.primeFactors.card ∧
    aPlus (3 ^ (W - 1) * P) = W * 2 ^ P.primeFactors.card

/-- Isolation divisibility (§3.6), all three coefficient functions. -/
theorem two_pow_dvd_coeff_of_sqfree_odd_factor {Q c : ℕ} (hQ : Squarefree Q) (hQo : Odd Q)
    (hc : 0 < c) (hQc : Nat.Coprime Q c) :
    2 ^ Q.primeFactors.card ∣ (Q * c).divisors.card ∧
    2 ^ Q.primeFactors.card ∣ ClassicalBarriers.tauOdd (Q * c) ∧
    (2 : ℤ) ^ Q.primeFactors.card ∣ aPlus (Q * c)

theorem abs_coeff_le_tau (m : ℕ) :
    |aPlus m| ≤ m.divisors.card ∧ ClassicalBarriers.tauOdd m ≤ m.divisors.card

/-- Counting lemmas (§3.5). -/
theorem card_filter_dvd_affine_le (a b d T : ℕ) (hd : 0 < d) (hdb : Nat.Coprime d b) :
    ((Finset.Icc 1 T).filter fun t => d ∣ a + b * t).card ≤ T / d + 1

theorem sum_card_divisors_affine_le (a b T X : ℕ) (hab : Nat.Coprime a b)
    (hX : ∀ t ∈ Finset.Icc 1 T, a + b * t < X) :
    (∑ t ∈ Finset.Icc 1 T, ((a + b * t).divisors.card : ℝ)) ≤
      2 * ∑ d ∈ Finset.Icc 1 (Nat.sqrt X), ((T : ℝ) / d + 1)

/-- Main theorem (C5.3); state with explicit constant, white-box intermediate recommended. -/
theorem lambert_occCount_ge {k : ℕ} (hk : 1 ≤ k) {F : ℝ}
    (hF : F = erdosBorweinPow k ∨ F = erdosBorweinOddPow k ∨ F = erdosBorweinPlusPow k)
    {ℓ v : ℕ} (hℓ : 0 < ℓ) (hv : v < 2 ^ ℓ) :
    ∀ᶠ N : ℕ in atTop,
      (N : ℝ) * exp (-(37 / k) * (log (log N)) ^ 3) ≤ occCount 2 ℓ F v N

/-- Related radix (§5). -/
theorem wordAt_two_pow_eq (s L : ℕ) (x : ℝ) (q : ℕ) :
    wordAt (2 ^ s) L x q = wordAt 2 (s * L) x (s * q)

def spacerWord (m v s : ℕ) : ℕ := ∑ j ∈ Finset.range s, v * 2 ^ ((s - 1 - j) * (m + 1))

theorem wordAt_of_spacer {x : ℝ} {m v s n j : ℕ} (hv : v < 2 ^ m) (hj : j < s)
    (h : wordAt 2 (s * m + s - 1) x n = spacerWord m v s) :
    wordAt 2 m x (n + j * (m + 1)) = v

theorem occCount_spacer_le {s L v N' : ℕ} (hs : 0 < s) (hv : v < 2 ^ (s * L)) (x : ℝ) :
    occCount 2 (s * s * L + s - 1) x (spacerWord (s * L) v s) (s * N') ≤
      s * occCount (2 ^ s) L x v N'

theorem disjunctive_two_iff_two_pow {x : ℝ} {s : ℕ} (hs : 0 < s) :
    Disjunctive 2 x ↔ Disjunctive (2 ^ s) x

theorem lambert_occCount_two_pow_ge {k s : ℕ} (hk : 1 ≤ k) (hs : 0 < s) {F : ℝ}
    (hF : F = erdosBorweinPow k ∨ F = erdosBorweinOddPow k ∨ F = erdosBorweinPlusPow k)
    {L v : ℕ} (hL : 0 < L) (hv : v < 2 ^ (s * L)) :
    ∀ᶠ N' : ℕ in atTop,
      (N' : ℝ) * exp (-(37 / k) * ((log (log N')) ^ 3 + 1)) ≤ occCount (2 ^ s) L F v N'

end NormalityChecker.LambertDisjunctivity
```

### 8.5 Readiness

| Component | Status | Difficulty |
|---|---|---|
| Coefficient identities ($\tau$, $a_+$) | ✓ in repo | — |
| $\tau_{\mathrm{odd}}$-series for general $k$ | missing | low (copy of `erdosBorweinPow_eq_divisor_series`) |
| Guard bit + floor/word bridge | new | low |
| Multiplicative planting lemmas | new; `aPlus_mul_of_coprime` available | low–medium |
| CRT with $S + 3$ moduli | Mathlib CRT | medium (list bookkeeping) |
| Affine divisor counting + Markov | new | medium |
| Prime supply | Bertrand (E1-a) / weak PNT (E1-b) | medium |
| Mertens | **absent** | avoid via R1 |
| $o(1)$ absorption to reach $37/k$ | — | high (asymptotic bookkeeping); prove a parametric constant first |
| Base-$2^s$ transfer | new | low |

---

## 9. Summary for the Coordinator

GF-52 / Theorem C5.3 is **VALIDATED WITH REFINEMENTS**: 0 Critical, 0 Major, 6 Minor, 5 nits.

**Classification:** the benchmark classifications `BC-37`/`BC-38`/`BC-39` ("proved_disjunctive", evidence "paper") are supported by a correct elementary proof. Its only unnamed inputs are the classical Chebyshev and Mertens estimates (`m2`).

**Related-radix corollary:** binary disjunctivity is equivalent to base-$2^s$ disjunctivity, with the $37/k$ bound transferring unchanged. It is elementary and valid, and ready for Track E1 alongside C5.3. The recommended first Lean milestone is E1-a (Bertrand-only, $(\log\log N)^4$), which would make all three benchmark disjunctivity results kernel-verified.

> **Cross-model review is not independent human peer review.**
