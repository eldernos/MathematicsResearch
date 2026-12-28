# Independent Adversarial Mathematical and Code Review: Phase 94 Package F (`notes/phase94/Coupled/`)

- **Audited commit:** `ab0dcdf03d4011d25e7329ce8d95b7b847955e7d` (`Prove joint slope entropy for two-sided bounded common digits via a carry correction`)
- **Audited files:** `notes/phase94/Coupled/README.md` (787 lines), `notes/phase94/Coupled/verify.py` (484 lines), `notes/phase94/Coupled/expected.txt` (24 lines, 1,863 bytes), `notes/phase94/Coupled/.gitattributes`
- **Cross-checked prerequisites:** `AGENTS.md`, `docs/phase94-dispatch.md` (§F), `notes/phase93/Coupled/README.md` (`GF-668`, `BA-362`), `notes/phase92/Partners/README.md` (`GF-659`, `BA-358`), `notes/phase92/Partners/Editing.md`, `notes/phase92/Partners/Controls.md`
- **Reviewer model & scope:** Independent cross-family adversarial review (Gemini Neon, High) reconstructing every mathematical step from first principles and running isolated verifier and independent exact small-$r$ replays.
- **Verdict:** **`ACCEPT WITH MINOR NOTES`**
- **Finding counts:** **0 Blocker / 0 Major / 4 Minor**

> **Standing Disclaimers:** Finite computations and replay scripts certify finite algebraic tables and finite-horizon identities only; they never establish infinite limits, asymptotic normality, or benchmark status changes. Cross-model review is not independent human peer review. No Lean 4 formalization is claimed in Package F, and nothing in Package F makes any claim about the Collatz conjecture or individual positive-integer orbits.

---

## 1. Executive Summary

Package F proves **Theorem F (`Paper proof`, unconditional for the common digit driver $B$)**, closing the Phase 92/93 `Open` joint slope-entropy premise $\mathrm{Hyp}_{\mathrm{ent}}$ in the digit direction $R = B$ across all three positive-entropy input classes: fixed biased i.i.d. digits ($p \in (0, 1)$, including $p = 1/4$), independent nonidentical bits ($p_i \in [\alpha, 1 - \alpha]$), and general two-sided conditional-bit laws ($\Pr(B_i = b' \mid S_0, B_{-i}) \ge \alpha > 0$ a.s.).

Every step of the proof was attacked from first principles for potential hidden fallacies — in particular: (i) conflation of the common digit driver $B$ with parity drivers $E^{(1)}, E^{(2)}$; (ii) unauthorized multiplication of one-block conditional character contractions across blocks; (iii) failure of uniform stationary measure under biased $p = 1/4$ inputs; (iv) invalid limit interchanges or missing stationarity for nonidentical/dependent bits; and (v) wraparound, integrability, or sign errors in the torus PDE/energy identity. **All core arguments withstand adversarial scrutiny with zero Blocker and zero Major defects.** Four minor expository/verification-tightening notes are recorded in §5.

---

## 2. Hostile Mathematical Audit

### 2.1 Driver Identification and Reproduction of `GF-668` Fair Proof (`README.md:10-139`)

- **Driver separation:** Both transducers are driven by the **same common digit** $b = B_i$ (LSB first) via $e_j = (C_j \bmod 2) \oplus b$, $2C'_j = a_j^{e_j}(C_j + M_j b) + c_j e_j$, $M'_j = a_j^{e_j} M_j$, matching `GF-659` Theorem 1.1 exactly. Section 1 (`README.md:138-139`) explicitly preserves `GF-668` across all three fair directions $R \in \{B, E^{(1)}, E^{(2)}\}$ and restricts the nonfair perturbation proof (§§2–5) strictly to the digit direction $R = B$.
- **Fair-proof reproduction:** Checked line by line against `notes/phase93/Coupled/README.md`:
  - Multiplicative order formula $o_j = 2^{r - h_j + 1}$ for $r > h_j = v_2(a_j^2 - 1)$ holds for every odd integer $|a_j| \ge 3$ (both positive and negative, since $v_2(a_j - 1) < h_j$ always holds whenever $|a_j| \ge 3$ is odd).
  - Shear-coordinate 1-step balance equation (`README.md:88-90`), $Z$-marginal bound $\Pr(Z = z) \le k 2^{k-1}/M$, ABP constant $U^2 \le (96/7) L \sum g^2$ ($k = 3$), Gambler's Ruin hit bound $(2k-1)/L$, incoming-face masses ($108L/M^2$ left, $72/M$ horizontal), flux bound (`README.md:130-133`), and final fair bound $\|\pi\|_2 \le 2^{11}/M$, $H(U_r) \ge 2r - 26$ reproduce `GF-668` accurately without distortion.

### 2.2 Multi-Step Carry Constraint, Exclusion of `BA-362`, and Single-Partner Haar State (`README.md:141-243`)

- **Raw drift failure and `BA-362` exclusion:** Confirmed directly: at $(C_1, C_2) \equiv (0, 1) \pmod 2$, $\mathbb{E}[\Delta Z] = 2p - 1$ ($-1/2$ at $p = 1/4$); at $(0, 1, 0, 1)$ over 2 steps, $\mathbb{E}[\Delta Z] = -p(1 - 2p)$ ($-1/8$ at $p = 1/4$). The multi-step carry-transport consistency equation $\rho_l = \sum_{|w|=d} p^{|w|_1}(1-p)^{d-|w|_1} (T_w)_* \rho_{l+d}$ (`README.md:158-160`) genuinely rules out lifting the `BA-362` mod-8 residue assignment $\{(0, 1), (7, 0)\}$: from $(0, 1) \pmod 8$, digit `0` sends $(C_1, C_2)$ to $(0, 3) \pmod 4 \notin \{(0, 1), (3, 0)\} \pmod 4$, and `00` yields $(0, 0) \pmod 2$ (both even), outside the projected support modulo 2. Support solely on $(7, 0)$ is excluded by the unconditional single-partner Haar marginal. `BA-362` is properly preserved as a method obstruction for marginalized exponent equations (`README.md:175-177`).
- **Single-partner Haar marginal and flip-domination bootstrap (`README.md:179-243`):**
  - The proof that $I(V_r; P^r) \le H(P^r) - r h(P) = o(r)$ works for any stationary finite-alphabet extension $P_i = (B_i, Q_i, W_i)$ because $(P^i, V_t) \leftrightarrow (P^i, V_t^{(i)})$ is a bijection and stationarity of $(P, V_t)$ makes $a_i^{(t)} = H(P_i \mid P^i, V_t)$ nonincreasing with Cesàro limit $h(P)$.
  - One-bit flip recovery of $V_r$ from $(P^r, W^{*r})$, domination by $\gamma = \alpha / (1 - \alpha)$, the mixture entropy bound $H(W^{*r} \mid B^{*r}) \le 1 + \gamma H(W^r \mid B^r) + (1 - \gamma) s r$, and subadditivity of $H(W^r \mid B^r, V_t)$ (converting $V_t$ to $V_t^{(r_1)}$ via $W^{r_1}$) are completely airtight and force $W$ to be $\mathrm{Ber}(1/2)^{\mathbb{N} \times s}$ independent of $(B, V_t)$ for every $t$ whenever $H(V_r) \ge sr - o(r)$.
  - For $s = 1$, 1D slope-cycle stationarity gives $\Pr(U = u, e_j = 1)$ constant over the $o_j$-element coset, yielding $\alpha \Pr(U = u) \le 1/o_j$ and $H(V_r) \ge \log_2(\alpha o_j) = r - O(1)$.
  - **Mixing step and exact $2r - 4$ claim (`README.md:45-52, 233-243`):** Checked carefully against the adversarial concern that biased $B_i \sim \mathrm{Ber}(1/4)$ might yield a nonuniform stationary slope law. It does **not**: once $W = (E^{(1)}, E^{(2)})$ is proved fair product independent of $(B, V_r)$, the $n$-step slope update adds independent $\mathrm{Bin}(n, 1/2)$ exponents conditioned on $(B, V_r)$, so for any nontrivial character $\chi$ on $\langle a_1 \bmod 2^r \rangle \times \langle a_2 \bmod 2^r \rangle$ and bounded $f(B)$, stationarity gives $|\mathbb{E}[\chi(V_r) f(B)]| = |\mathbb{E}[\chi(V_r^{(n)}) f(\mathsf{s}^n B)]| \le \|f\|_\infty \prod_j |(1 + \chi_j(a_j))/2|^n \to 0$. Thus $V_r$ is **exact uniform (Haar)** on the fixed starting coset pair, independent of $B$ — giving **exact slope entropy $\log_2(o_1 o_2) = 2r - 4$ bits for $(3, 1), (5, 1)$ at all $r \ge 4$** (and even $r = 3$). Inverting $q_r^{(j)}(E^{(j)r}) \equiv C_j + M_j [B^r] \pmod{2^r}$ conditional on $(M, B)$ yields independent additive Haar intercepts $(C_1, C_2)$ independent of $(M_1, M_2, B)$, which in turn makes $(M_1, M_2)$ independent of all three future rows $(B, E^{(1)}, E^{(2)})$ on fixed cosets. For mixtures over cosets, the README carefully restricts exact $2r - 4$ and slope-row independence to fixed starting cosets, while retaining $H(U_r) \ge 2r - O(1)$ (by concavity) and the $(E^{(1)}, E^{(2)}) \perp B$ row law (`README.md:45-52`).

### 2.3 Carry Correction and Torus Energy Identity (`README.md:245-429`)

- **$L^2$ convergence of the carry correction (`README.md:245-306`):**
  - For fixed bias $p$, averaging the last digit $b_t$ yields factor $(1 - 2p)/2$. Expanding $\|g_{j, t}\|_2^2$ over two independent length-$t$ prefixes $w, w'$ on single-partner Haar $(C_j, M_j)$: whenever $v = v_2([w'] - [w]) < d = (t + 1 - h_j)_+$, we have $r_0 := t + 1 - v \ge h_j + 1$. Since $\operatorname{ord}_{2^m}(a_j) = 2 \operatorname{ord}_{2^{m-1}}(a_j)$ for all $m \ge h_j + 1$ (confirmed for all odd $|a_j| \ge 3$, including negative multipliers and $h_j \ge 4$), every residue in $m_j \langle a_j \bmod 2^{r_0 - 1} \rangle$ has two equally weighted Haar lifts $\tilde{m}, \tilde{m} + 2^{r_0 - 1}$. Conditioned on $Y = C_j + M_j [w] \bmod 2^{t+1}$ and $M_j \bmod 2^{r_0 - 1}$, the second argument $Y + 2^v u M_j$ flips bit $t$ with probability $1/2$, flipping the time-$t$ parity (by oddness of $a_j$) and making the cross term vanish identically. The surviving pairs agree on $d$ prefix bits with probability $q^d$ ($q = p^2 + (1-p)^2$), giving $\|g_{j, t}\|_2^2 \le \frac{(1-2p)^2}{4} q^d$.
  - Independent verification on $a \in \{3, 5, -3, 7, 9\}$ at $p = 1/4$ (§4.2) confirmed both the bound and the necessity of the $h_j$-shift at $h_j = 4$ ($a = 7, 9$ have $\|g_{j,2}\|_2^2 = 65/2048 > 25/1024$).
  - Because $T_b$ preserves single-partner Haar measure for every fixed $b \in \{0, 1\}$, $F_j = \sum_{t \ge 0} g_{j,t}$ converges in $L^2(\mathrm{Haar})$ and Haar-a.e., hence $\nu_\infty$-a.s., and satisfies the exact Poisson coboundary identity $\chi(\xi) = \mathbb{E}_\lambda[e_1 - e_2 + \chi(\xi') \mid \xi]$, making $D_n = J + \chi(\xi_n) - \chi(\xi)$ conditionally centered: $\mathbb{E}[D_n \mid \xi] = 0$.
- **Zero conditional-character multiplication fallacy (`README.md:317-357`):**
  - Section 3.1 never multiplies conditional character bounds across blocks. Instead, from each fixed $\xi$, it runs an auxiliary **fair comparison** word $W_0 \sim \mathrm{Unif}(\{0, 1\}^n)$ (updating forecasts as $\lambda^{W_0}$), uses martingale orthogonality of one-step fair parity differences together with $k$-step non-collinearity to get $\mathbb{E}_0[J^2 \mid \xi] \ge 2^{1-k} \lfloor n/k \rfloor \ge c n$ ($c = 2^{-k}/k$, $n \ge 2k$), isolates the good-start set $\{\chi(\xi)^2 + \mathbb{E}_0[\chi(\xi_n)^2 \mid \xi] \le cn/8\}$ of complement mass $\le 64 K^2 / (cn)$ via Fubini and single-partner Haar invariance under fixed $T_w$, truncates $|D_n| \le 2n$ without increasing $L^2$ distance to $J$ (since $|J| \le n$), and transfers the lower bounds to the true conditional law $\lambda$ by a **single wordwise comparison factor** $b_n = (2\alpha)^n$. Every constant ($cn/4$, $b_n cn / 4$, $c/(4n)$, $b_n / 4$, $|\chi| \le n$) was re-derived and verified exact.
- **Torus energy identity and collision bound (`README.md:359-429`):**
  - Lifting to the real torus $\mathbb{T}_M^2$, stationarity of $(X, Y) = (X, Z + \chi(\xi)) \bmod M$, FTC in $x$, Taylor's formula with integral remainder in $y$ (verified for both $D > 0$ and $D < 0$), and $\mathbb{E}[D \phi_y(x, y)] = 0$ (justified by $D \in L^2(\nu_\infty)$) yield $0 = F[\phi_x] + G[\phi_{yy}]$ ($\partial_x F = \partial_{yy} G$) with finite nonnegative masses $F[1] \le n$ and $G[1] = \frac{1}{2}\mathbb{E}[D^2] \le n^2 + 16 K^2$.
  - After convolving with a smooth periodic probability density $\eta$, integrating $f_x = g_{yy}$ in $y$ makes the vertical mean of $f$ constant $\bar{f} = F[1]/M^2$, and solving $v_{yy} = f - \bar{f}$ with periodic integration by parts yields $\iint_{\mathbb{T}_M^2} f g = F[1] G[1] / M^2$ identically (independently verified by Parseval/Fourier analysis on $\mathbb{T}_M^2$, where the skew-symmetric $i \alpha_x / \alpha_y^2$ imaginary sum vanishes identically).
  - For a periodized smooth kernel supported in $[-5n, 5n]^2$ and $\ge a/n^2$ on $[-4n, 4n]^2$, all segments from good starts at $(x, z)$ with $|D| \le 2n$ lie within horizontal distance $\le n + 1/2 \le 4n$ and vertical distance $\le 3n + 1/2 \le 4n$ of every point in the unit square centered at $(x, z)$. Integrating over the tiling squares yields $\sum p_g^2 \le 32 n^4 (n^2 + 16 K^2) / (a^2 c b_n^2 M^2)$. Setting $n = \lceil \sqrt{r} \rceil$ for each **fixed** stationary cut limit $\nu_\infty$ (no limit interchange with $N \to \infty$) yields $H(U_r) \ge 2r - O_{\alpha, a_j, c_j}(\sqrt{r} + \log r) = 2r - o(r)$, which §2.1 bootstraps to the exact product Haar law.

### 2.4 Nonidentical Independent Bits and Two-Sided Conditional-Bit Laws (`README.md:432-597`)

- **No hidden stationarity assumption on inputs:** Theorem F makes **no** stationarity or ergodicity assumption on the finite-length input laws $B^N$; stationarity holds for the weak limit $\nu_\infty$ of the **uniformly chosen random cut** $\iota \sim \mathrm{Unif}\{0, \dots, N-1\}$ by telescoping $O(1/N)$ boundary error.
- **Independent nonidentical bits (§4):** Retaining the shifted probability profile $\mathbf{p} \in [\alpha, 1-\alpha]^{\mathbb{N}}$ in the compact cut space and adjoining finite quantizations of $p_i$ to $P_i$ is clean because a first-bit flip leaves $\mathbf{p}$ unchanged. The neighborhood-of-fairness constants $q \le 1/2 + 2\delta^2$ and $K \le \delta(h + 1/(1 - \sqrt{1/2 + 2\delta^2}))$ check out (with slight conservative margin $+1$ on $h - 1$).
- **Two-sided conditional-bit laws (§5):**
  - Padding by independent fair digits preserves the cylinder flip inequalities $\lambda([w^{\oplus j}]) \ge \gamma \lambda([w])$ everywhere, ensuring $\lambda([w]) \ge \alpha^{|w|} > 0$ (no null-conditioning ambiguity), compactness of $\mathcal{M}_\alpha$, continuity of $\lambda \mapsto \lambda^b$, and exact passage of $\mathbb{E}[u(\xi) 1_{\{B^{|w|} = w\}}] = \mathbb{E}[u(\xi)\lambda([w])]$ to the lifted stationary weak limit $\nu_\infty$ (`README.md:478-507`).
  - Recomputing states, outputs, and forecasts from the **same** $\xi$ under $B^{*r} = (B^r)^{\oplus 0}$ gives exact pathwise domination $\mathcal{L}(B^{*r}, Q^{*r}, W^{*r}) \ge \gamma \mathcal{L}(B^r, Q^r, W^r)$ (`README.md:511-515`).
  - The likelihood-ratio process $R_i = \lambda([(B^i)^{\oplus 0}]) / \lambda([B^i]) \in [\gamma, \gamma^{-1}]$ ($i \ge 1$) is a genuine martingale w.r.t. $\sigma(\xi, B^i)$. Along $l$-word extensions, $L^*_i(w)/L_i(w) = R_{i+l}/R_i$, so conditional Cauchy–Schwarz and $L^2$ martingale telescoping yield the $n$-independent bound $\sum_{i=1}^n \mathbb{E}\|L^*_i - L_i\|_1^2 \le \gamma^{-2} \sum_{i=1}^n (\mathbb{E} R_{i+l}^2 - \mathbb{E} R_i^2) \le l \gamma^{-4}$ (`README.md:516-535`).
  - Quantizing $L_i$ by atom-free thresholds drives the expected mismatch fraction $\epsilon_r \to 0$ as $r \to \infty$ and $\eta \to 0^+$, giving $H(Q^{*r} \mid Q^r) \le r h_2(\epsilon_r) + r \epsilon_r \log_2 d_Q = o(r)$. The chain-rule inequality $H(W^{*r} \mid B^{*r}, Q^{*r}) \ge H(V_r \mid P^r) - H(Q^{*r} \mid Q^r) \ge sr - o(r)$ is exact (`README.md:537-574`).
  - For dependent $\lambda$, skipping last-digit averaging and comparing two independent length-$(t+1)$ words from the same $\lambda$ gives $\sum_{|u|=d} \lambda([u])^2 \le q^d$ by induction on $d$ using $\lambda^x([0]) \in [\alpha, 1-\alpha]$, hence $\|g_{j, t}(\cdot, \lambda)\|_2^2 \le q^d/4$ uniformly in $\lambda \in \mathcal{M}_\alpha$ and $K = (h + 1/(1 - \sqrt{q}))/2$ (`README.md:585-593`).
  - Because $[\mathbb{Z}_2^\times : \overline{\langle a_j \rangle}] = 2^{h_j - 2}$ is finite, there are only finitely many starting slope coset pairs; conditioning random initial states on each positive-limit-weight coset pair and including $S_0$ in the finite forecasts preserves all hypotheses (`README.md:594-597`; see Minor 2).

### 2.5 Word Laws, `GF-659` / `Collatz 1.0` Editing Impact, and Boundaries (`README.md:599-698`)

- **Joint word laws (§6):** Compactness + Theorem F yields uniform expectation convergence in the digit direction $R = B$; past-conditioning closure of $\mathcal{A}_\alpha$ feeds directly into `GF-659` Lemma 2.6, giving state-uniform $e^{-bN}$ simultaneous concentration for both $|f_N(E^{(1)}, E^{(2)}; v, w) - 4^{-\ell}| \le \varepsilon$ and $|f_N(B, E^{(1)}, E^{(2)}; u, v, w) - 4^{-\ell} f_N(B; u)| \le \varepsilon$, terminating rational LP certification for rational data in the digit direction, and a.s. base-4/base-8 convergence for infinite inputs satisfying the prefix bounds.
- **Sparse editing (`GF-659` `Editing.md` Theorem 1.1(2)):** Properly discharged because `Editing.md` Theorem 1.1(2) requires $\mathrm{Hyp}_{\mathrm{ent}}$ precisely in the **digit direction $R = B$** for independent bits with $p_i \in \{1/(2j), 1 - 1/(2j)\}$ at fixed $j \ge 2$ ($\alpha = 1/(2j)$ fixed before block length $d \to \infty$). Both ordinary and forced-header editors now have unconditional (`Paper proof`) $o(N)$ edit/header density, $N + o(N)$ single-record recovery, and joint word laws relative to both $B$ and the unedited source $A$.
- **Strict boundary preservation (`README.md:686-698`):** No overclaim is made on nonfair parity drivers $E^{(1)}, E^{(2)}$ (explicitly kept **`Open`**, noting that a uniform two-sided digit bound from biased sampled parity would contradict the fair-output marginal), past-only digit bounds (explicitly refuted by the inverse-parity example), endpoint mixing rates, vanishing $\alpha \to 0$ uniformity, Tier IV same-coset non-power pairs (`1, 11`, kept **`Open`**), or individual integer Collatz orbits / the Collatz conjecture.

---

## 3. Audit of All Six Mandatory Controls (`README.md:652-698`, `verify.py`)

| Control | Mathematical & Code Verification | Status |
|---|---|---|
| 1. Prior rebound (`BA-358`) | Exact fair expectations $(1-i)/4, 0, (1+3i)/128$ of $i^{J_{n,1}+J_{n,2}}$ at $n=3,6,9$ from $(0,1,0,1)$ verified in `verify.py:430-436`; refutes multiplicative scalar contraction. | Pass |
| 2. Gibbs tilt (`BA-358`) | $6 \cdot 127^{256} < 128^{256}$ ($n = 768, N = 769$, weights in $[1,3]$, $\alpha = 1/4$, mean $\ge 1/6$) verified in `verify.py:429`; shorter tilts at $n = 6, 9$ verify `forecast_test` ratio, Cauchy, and $L^2$ telescoping (`verify.py:395-448`) and reject perturbed weights. | Pass |
| 3. Identical partners | Identical maps/states ($a_2 = 3, c_2 = 1$, `ORIGIN`) and scaled opposite-slope diagonal ($(0,1,0,-1), c_2 = -1$) verified $J = 0$ on all $64$ 6-bit words (`verify.py:454-457`). | Pass |
| 4. Equal-multiplier cosets | Disjoint normalized cosets $(3,1), (3,-1)$ on $\{1,3,9,11\}^2 \bmod 16$ verified 4-step escape across all 4,096 mod-16 states; coalescence of $(0,1,1,1)$ on `001` to `(2,3,2,3)` verified (`verify.py:460-469`); same-coset non-power $(1, 11)$ kept `Open`. | Pass |
| 5. Arbitrary initial states vs fixed origin | Uniformity across arbitrary predetermined states and $(0,1,0,1)$ stated accurately; post-selection `(-w, 1, -w, 1)` verified to force `j == k == 0` on all 64 words (`verify.py:458-459`), violating conditional input independence. | Pass |
| 6. Dependence on bias $p$ | Exact drifts $2p - 1$ and $-p(1 - 2p)$ verified at $p \in \{1/4, 1/2, 3/4\}$; carry $L^2$ norms vanish at $p = 1/2$ and decay as $(5/8)^t / 16$ at $p = 1/4$; explicit $\delta$-uniform constants near $p = 1/2$; non-uniformity as $\alpha \to 0$ witnessed by $0^\infty$. | Pass |

Additionally, the unit-box smoothed torus energy check in `verify.py:310-332` (`flux_test`) was audited mathematically: because $F$ is supported on horizontal segments at integer $y = z + d$ and $G$ on vertical segments at integer $x$, the exact continuous inner product $\iint_{\mathbb{T}_M^2} (F * \eta)(G * \eta)$ for $\eta = 1_{[-1/2, 1/2]^2}$ factors **with zero discretization error** into $\sum_{X, Z} \tilde{F}[X, Z] \tilde{G}[X, Z]$ with weights $1/2, 1/2$ on horizontal steps and $h/2 - 1/6, h/2 - 1/3$ on vertical steps (for both $d > 0$ and $d < 0$).

---

## 4. Code Audit, Isolated Verifier Replay, and Independent Small-$r$ Checks

### 4.1 Isolated Replay and Static/Runtime Purity Audit (`notes/phase94/Coupled/verify.py`)

Executed in a freshly created isolated directory containing only `verify.py` (no `expected.txt` present) under Python `3.13.13`:

- **`python -I -B verify.py`:** exit code `0`, `stderr` = `0` bytes, `stdout` = `1,863` bytes (0 CR bytes), byte-identical to `expected.txt`.
  - `SHA-256(stdout)       = d1f728ca0ea26d41ab67654bf80a61027776b765ca32fc1fbcedee30c8558d55`
  - `SHA-256(expected.txt) = d1f728ca0ea26d41ab67654bf80a61027776b765ca32fc1fbcedee30c8558d55`
- **`python -I -B -O verify.py`:** exit code `0`, `stderr` = `0` bytes, `stdout` = `1,863` bytes (0 CR bytes), byte-identical to `expected.txt`.
  - `SHA-256(stdout)       = d1f728ca0ea26d41ab67654bf80a61027776b765ca32fc1fbcedee30c8558d55`
- **Static AST & line-ending audit:**
  - `assert` statements: `0`
  - `float` / `complex` literals: `0`
  - References to `open`, `float`, `complex`, `eval`, `exec`: `0`
  - Imports: stdlib only (`collections`, `fractions`, `hashlib`, `itertools`, `sys`)
  - CR (`0x0d`) bytes in `README.md`, `verify.py`, `expected.txt`: `0` in all three files
- **Runtime division audit:** Instrumenting every `/` (`ast.Div`) node in `verify.py` executed **13,330 divisions** with **0 `float` or `complex` values produced** (all exact `Fraction`).
- **Deliberate corruption tests (under `python -I -B -O`):** All 7 external mutations failed cleanly with exit code `1`:
  - `origin_bias` (`+1` to origin drift): `Failure: origin`
  - `stationary_mass` (`size + 1`): `Failure: stationary mass`
  - `flux_weight` (`Q(1, 6) -> Q(1, 5)`): `Failure: flux identity`
  - `forecast_cauchy` (`9*variance -> variance`): `Failure: forecast Cauchy`
  - `abp_bound_tight` (`96*L*sq -> 0`): `Failure: ABP` (note: see Minor 4 for constant slack)
  - `rebound_val` (`Q(3, 128) -> Q(5, 128)`): `Failure: rebound`
  - `coalescence_val` (`(2, 3, 2, 3) -> (2, 3, 2, 5)`): `Failure: coalescence`
  - In addition, `verify.py` internally runs and records 8 self-rejection checks (`projected carry`, 2× `carry balance`, `centering`, `flux identity`, `barrier drift`, 2× `two-sided tilt`).

### 4.2 Independent Exact Small-$r$ Stationary-Entropy and Carry Checks at $p = 1/4$

Independent scratch computations (using exact `Fraction` and exact integer DFS, deleted after verification) directly tested the $2r - 4$ claim for $(3, 1), (5, 1)$ at $p = 1/4$:

1. **Exact Haar-refreshed Markov chains at $p = 1/4$** on $(C_1 \bmod 2^l, X_1 \bmod 2^{r-2}, C_2 \bmod 2^l, X_2 \bmod 2^{r-2})$ (lifting each intercept by an independent fair top bit at each step and driving both maps by $B_i \sim \mathrm{Ber}(1/4)$):
   - $(r = 3, l = 1)$: 16 states, irreducible = `True`, aperiodic = `True` (8 self-loops), **unique stationary distribution = uniform**, exact slope entropy **$H(U_3) = 2$ bits ($= 2 \cdot 3 - 4$)**.
   - $(r = 3, l = 2)$: 64 states, irreducible = `True`, aperiodic = `True` (8 self-loops), **unique stationary distribution = uniform**, exact slope entropy **$H(U_3) = 2$ bits ($= 2 \cdot 3 - 4$)**.
   - $(r = 4, l = 1)$: 64 states, irreducible = `True`, aperiodic = `True` (32 self-loops), **unique stationary distribution = uniform**, exact slope entropy **$H(U_4) = 4$ bits ($= 2 \cdot 4 - 4$)**.
2. **Exact finite-horizon evolution from `ORIGIN = (0, 1, 0, 1)` under i.i.d. $\mathrm{Ber}(1/4)$** over all $2^{16} = 65,536$ exact weighted paths (finite diagnostic only):
   - $r = 3$ (limit $2r - 4 = 2$ bits): at $t = 16$, $H(U_3) = 1.999740$ bits ($H_2 = 1.999483$, $L^1$ distance to uniform $= 0.015407$); uniform cut $0 \dots 15$ has $H = 1.862327$ bits.
   - $r = 4$ (limit $2r - 4 = 4$ bits): at $t = 16$, $H(U_4) = 3.993647$ bits ($H_2 = 3.987262$, $L^1$ distance to uniform $= 0.081713$); uniform cut $0 \dots 15$ has $H = 3.524872$ bits.
   - $r = 5$ (limit $2r - 4 = 6$ bits): at $t = 16$, $H(U_5) = 5.736879$ bits ($H_2 = 5.518187$); still approaching the $6$-bit limit as expected at horizon $16$ for $M = 8$.
3. **Independent carry-correction $L^2$ check across $h_j \in \{3, 4\}$ and negative multiplier at $p = 1/4$ ($t = 0, \dots, 5$):**
   - $a \in \{3, 5, -3\}$ ($h = 3$): exact $\|g_{j, t}\|_2^2 = \frac{1}{16}, \frac{5}{128}, \frac{25}{1024}, \frac{125}{8192}, \frac{625}{65536}, \frac{3125}{524288} \le \frac{1}{16}(5/8)^{(t-2)_+}$.
   - $a \in \{7, 9\}$ ($h = 4$): exact $\|g_{j, t}\|_2^2 = \frac{1}{16}, \frac{5}{128}, \frac{65}{2048}, \frac{325}{16384}, \frac{1625}{131072}, \frac{8125}{1048576} \le \frac{1}{16}(5/8)^{(t-3)_+}$.

---

## 5. Findings Ledger

**Summary:** **0 Blocker / 0 Major / 4 Minor.**

### Blockers (0)

None.

### Majors (0)

None.

### Minors (4)

1. **`notes/phase94/Coupled/README.md:575-580` (Minor — compressed $\sigma$-field generation step in §5.3):**
   - *Issue:* The passage from $H(W^r \mid B^r, Q^r, V_t) = sr$ across atom-free rectangular partitions $Q$ of length-$l$ cylinder probabilities to full independence of $W$ from $(B, \lambda, V_t)$ is stated in two sentences without naming the algebra/approximation step (e.g., uniform approximation of every continuous function of $L_0^{(l)}$ by functions of $Q_0$ as the atom-free mesh shrinks, followed by Stone–Weierstrass on $\mathcal{M}_\alpha$, or nested atom-free partitions and the $\pi$-$\lambda$ theorem).
   - *Impact:* None on correctness; the argument is valid as written.
   - *Resolution test:* Optional 1–2 sentence clarification naming uniform approximation of continuous functions of $L_0^{(l)}$ (or nested grids + $\pi$-$\lambda$) if the note is later expanded into a manuscript.

2. **`notes/phase94/Coupled/README.md:594-597` and `55-58` (Minor — zero-limit-weight cosets for $N$-varying random starts):**
   - *Issue:* Conditioning on the finitely many ($2^{h_1-2} 2^{h_2-2}$) starting slope coset pairs for random initial states $S_{0, N}$ tacitly passes to a subsequence where each coset's probability $p_N(c)$ converges and drops any coset with $p_\infty(c) = 0$ before conditioning on each positive-limit-weight coset. Likewise, in the equal-multiplier disjoint-coset clause (`55-58`), random incoming states are implicitly restricted to lie a.s. in the allowed disjoint normalized coset pairs.
   - *Impact:* None on correctness; zero-limit-weight cosets vanish in the weak limit and the allowed-state restriction is already reflected in §6 (`README.md:604`).
   - *Resolution test:* Optional one-sentence note stating "pass to convergent coset weights and condition on each coset with positive limit mass (restricted to allowed disjoint normalized cosets when $a_1 = a_2$)."

3. **`notes/phase94/Coupled/README.md:171-173` (Minor — integer representative vs mod-8 residue wording for two-step `BA-362` witness):**
   - *Issue:* Line 172 writes "Even the two-step test fails from $(0, 1)$ on `00`, which yields $(0, 8)$, both even, outside the projected support modulo 2." Starting from the mod-8 residue class $(0, 1) \pmod 8$, two divisions lose two bits and determine only $(0, 0) \pmod 2$ (specifically $(0, 8 + 50k)$ for $C_2 = 1 + 8k$, where $(0, 8)$ is the $k = 0$ integer representative; `verify.py:106` tests the exact mod-2 congruence `nxt[0] % 2 == nxt[2] % 2 == 0`).
   - *Impact:* Zero impact on the proof or code; the conclusion "both even, outside the projected support modulo 2" holds for every $k$.
   - *Resolution test:* Optional wording tweak: "yields $(0, 8)$ from integer $(0, 1)$, hence $(0, 0) \pmod 2$ from every lift of $(0, 1) \pmod 8$, outside the projected support modulo 2."

4. **`notes/phase94/Coupled/verify.py:373` (Minor — loose constant slack in `ABP` regression check):**
   - *Issue:* `check(7*peak**2 <= 96*L*sq, "ABP")` faithfully checks the proved inequality of `GF-668` Lemma 3.2, but on the tested $M = L = 8$ box the actual ratio `peak**2 / (L*sq)` is below $1/7$, so an external corruption lowering `96` to `1` still passes (while `7*peak**2 <= 0` fails cleanly and the exact `green_sha256` digest locks every potential value).
   - *Impact:* Zero impact on mathematical soundness; `green_sha256` already pins all 144 exact rational Green values deterministically.
   - *Resolution test:* No change required; if ever refreshed, logging the exact rational ratio `peak**2 / (L*sq)` or asserting a tighter diagnostic upper bound alongside the theorem constant would make constant-perturbation tests sharper.
