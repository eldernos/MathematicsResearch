# Independent adversarial review: Phase 96 Package G (`notes/phase96/BinaryProfile/`)

- **Audited base commit:** `603298fd286cf6c009799297f75388bef3fb963d`
- **Package:** `notes/phase96/BinaryProfile/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Cross-checked:** `AGENTS.md`, `docs/phase96-dispatch.md` (§G), `notes/phase95/Binary/README.md` (`GF-692`), `notes/phase94/Binary/README.md` (`GF-682`), `notes/phase93/Binary/README.md` (`GF-673`), `notes/phase92/Binary/README.md` (`GF-661`), and `notes/phase91/Binary/README.md` (`GF-650`)
- **Review type:** Fresh independent cross-family adversarial proof and code review (authoring family: Codex; reviewing family: Gemini Neon)
- **Verdict:** **ACCEPT**
- **Finding counts:** **Blocker: 0 · Major: 0 · Minor: 0**

> **Standing disclaimers.** The structural exclusions in `notes/phase96/BinaryProfile/README.md` (the active-hull lower bound $Pw + \nu_* > b/500$ for squarefree $d$, full-orbit one-visit hull exclusion and proper-subgroup long-gap drift orientation, the R2 both-ends kink-time bounds (5) and single-kink exclusion for proper subgroups and even numerators, and the R4 prime-power exclusions (6), single-kink exclusion, and cell-distance folding obstruction $2^u - 1 \mid C_I$) are **Paper proof** conditional on the cited Phase 90–95 inputs (`GF-650`, `GF-661`, `GF-673`, `GF-682`, `GF-692`). No Lean 4 formalization is claimed and no benchmark status changes. The **Finite certificate** (`verify.py`) and all independent finite recomputations below certify **only their stated finite inputs** and supply no universal proof or asymptotic extrapolation. This is an automated cross-model review; **cross-model review is not independent human peer review**. The Profile v2 assessment is an offline mathematical impact check; no external network calls were made and no public PDF was fetched.

---

## 1. Component verdicts and finding ledger

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **R2** (§§1–3) | Preservation of `GF-692` definitions; finite-scale perturbation bound (3), Fourier interval discrepancy, and $Pw + \nu_* > b/500$ (4) for squarefree $d$; full-orbit $2\nu_* + 1 > b/500$ & one-visit hull exclusion; proper-subgroup singleton hull orientation & pair rank/linear-congruence tests; both-ends singleton kink-time bounds (5) & $D = 1$ exclusion | **ACCEPT** | 0 | 0 | 0 |
| **R4** (§§1, 4) | Repeated prime-power ($d = r^e, e \ge 2, r > 2^{N-1}$) coset-lift count $|\nu - P\lambda_z| \le A_r = 4\sqrt{r}\,\mathrm{bits}(r)$; exact odd-multiple-of-$r$ identity and strict exclusion inequality (6); multiple-kink ($2^L \le r/2$) and unconditional single-kink exclusions; independent cell-distance folding $2^u - 1 \mid C_I$ and $2H \nmid D$ at $\nu = H$ | **ACCEPT** | 0 | 0 | 0 |
| **Profile v2** (§§1, 3, 5) | Six-level obligation separation, distinction between a one-visit hull and a one-visit pair inside a larger hull, honest open-problem boundary, offline confirmation of zero correction to Profile v2 | **ACCEPT** | 0 | 0 | 0 |
| **Verifier** (§5, `verify.py`, `expected.txt`) | Static AST/source audit (`0` floats, `0` complex, `0` `assert`, `0` `/`, `0` CR, stdlib only); isolated `-I -B` and `-I -B -O` replays matching `expected.txt` (`426` B, exact SHA-256) with empty `stderr`; `15` built-in + `10` external adversarial corruptions rejected cleanly; independent raw-series integer recomputation on all 5 placed rows | **ACCEPT** | 0 | 0 | 0 |
| **Total** | Phase 96 Package G (`notes/phase96/BinaryProfile/`) | **ACCEPT** | **0** | **0** | **0** |

### Blocker (0) · Major (0) · Minor (0)

None. Every structural step, constant, denominator, edge case, parity argument, modular reduction, scope boundary, markdown link, and finite check survived independent adversarial falsification attempts. (A benign notational reuse on `README.md` §1 line 61—where $T_j$ denotes the generic sweep-piece integer from line 48 while $j$ also denotes the left cell index on line 59—is explicitly disambiguated by the adjoining text *"for the corresponding sweep integer"* and introduces no ambiguity.)

---

## 2. Adversarial mathematical reconstruction

### 2.1 Exact preservation of `GF-692` definitions and obligations (§1)

Every foundational object from `GF-692` and `GF-682` is preserved verbatim without conflation:

- **Distinct parameters:** doubling (sweep) period $P = \mathrm{ord}_d(2)$, odd denominator $d$ (with preperiod $p = 0$ forced by $Q < 4P$), binary length $b = \mathrm{bits}(d)$, endpoint period $Q = \mathrm{ord}((1+t) \bmod 2) \in \{d, 2d\}$ ($d$ for odd $a$, $2d$ for even $a$), and forward agreement length $N = \lfloor 36/(66064384\eta)\rfloor - \lfloor \log_2(1/(100\eta))\rfloor - 404 \ge 67\,108\,864$ (with $d > 2^{N - 1040384} \ge 2^{66\,068\,480}$ and $w \le 2^{-N}$).
- **Exact score normalization and reconstruction:** $B = 2^P - 1$, $E = 2^Q - 1$, $T_j = BdL_j$, $U_j = -Bd\beta_j$, $F = BdE(\mathcal{S}_l - \mathcal{S}_s)$, $K_0 = 10B$, $f = 5Q/d$, $h = \gcd(P, Q)$, $g = 2^h - 1$, $\ell = \gcd(B, E/g)$, $L_* = BE/\ell$, (1), the mod-$E$ and mod-$Bg$ residues, and the bounded-tail recovery (2) with cutoff $m_i < b + \mathrm{bits}(\ell) + 2$ match `GF-692` §§1–4 exactly (changing the left-endpoint index from $r$ to $l$ to free $r$ for prime factors).
- **Inherited denominator restrictions:** $J = \varphi(d)/P \le 3$ ($J = 1$ for even $a$; $J = 2$ and odd $a$ for two primes), unconditional exclusion of $d = 3^e$ for both parities and every $\nu \ge 1$, squarefree $d$ with $\gcd(P, d) = 1$ for R2, and $H = r^{e-1} \mid \nu$ with $r > 2^{N-1}$ for R4 prime powers $d = r^e$ ($e \ge 2, r > 3$).
- **Obligation separation:** Local score tie ($F = 0$), global activity at $t$ (comparison against every sweep piece), rationality of a minimizing cut, uniqueness among irrational minimizing cuts, and irrationality of $M$ are explicitly kept distinct throughout (§§1, 3, 5).

### 2.2 R2: Active-hull bound $Pw + \nu_* > b/500$ and finite-scale perturbation (§2)

Attempting falsification on every constant, denominator, sign, and edge case in §2 confirms that (3) and (4) are completely rigorous:

1. **Piece-score grid $1/(2^{44} B d E)$ across ALL sweep pieces:** For any sweep piece $j$ at $t = a/d \in I$ (not only active pieces), $L_j = T_j/(Bd) \in (-2, 2)$ because $u_i - \mathbf{1}_{u_i > z_j} \in (-1, 1)$ and the cyclic weights sum to $2$. On $I$, the `GF-650` invariant interval $[\alpha + h - 4, \alpha + h] \approx [-2.529, 1.471]$ already contains $[-2, 1.47]$; for $L \in (\alpha + h, 2]$, $L > \beta \approx 1.08$, so action $k = 2$ shifts by $h - 2 = t - 1 \approx -0.677$ and lands inside $[\alpha + h - 4, \alpha + h]$ in $1$ step ($\le 4$ steps). Inside the invariant interval, every optimal action with fixed deterministic tie-breaking maps the interval into itself, and `GF-650`'s 40-step rotation hit into $(-0.90, -0.55) \pmod 2$ (strictly avoiding both thresholds $\alpha, \beta$) synchronizes the trajectory with its $Q$-step translate within $40$ steps. Hence the doubled rewards $r_i \in \{0, L_i + 1 + t, L_i + 1 - t\}$ (each in $\frac{1}{Bd}\mathbb{Z}$) repeat with period dividing $Q$ after preperiod $M_0 \le 4 + 40 = 44$. Discounted summation $\sum_{i \ge 0} 2^{-i-1} r_i$ plus $-U_j/(Bd)$ therefore lies in $\frac{1}{2^{44} B d E}\mathbb{Z}$.
2. **Localization of any perturbed optimizer $z \in Z(t + \delta)$ at $\delta = \pm 2^{-m}$ ($8P \le m \le 10P$):**
   - $|\partial_t c_t(y)| \le 1 \implies |C(t+\delta, z) - C(t, z)| \le 2|\delta|$; $1$-Lipschitz periodicity of $K(\{\cdot\}, z)$ gives at most $m|\delta|$ on $0 \le i < m$; and $0 \le K \le 1/4$ gives tail error $\le \frac{1}{4}\cdot 2^{1-m} = 2^{-m-1}$.
   - Global minimality $A(t+\delta, z) \ge (1 + t + \delta)M$ with $0 < M < 1$ yields $0 \le (1+t)M - A(t, z) \le (m + 3.5)2^{-m} < (m + 4)2^{-m} =: \epsilon_m$.
   - Since $Q < 4P$, $d < 4P$, $P > d/4 > 2^{66\,068\,478}$, and $m \ge 8P$, we have $\epsilon_m \cdot 2^{44} B d E < 2^{46} P(10P + 4) 2^{-3P} \ll 1$. Thus any closed sweep piece containing $z$ has score $\mathcal{S}_j$ within $\epsilon_m$ of $(1+t)M$ and hence equal to $(1+t)M$ by the grid separation.
   - Its maximizer $z'$ satisfies $(1+t)M \ge A(t, z') \ge C(t, z') + L_j z' - U_j/(Bd) = \mathcal{S}_j = (1+t)M$, so $z' \in Z(t)$ is active. Because $Y_j = (Q/2)(L_j - \alpha) \in (j_0, j_0 + 1)$ has denominator dividing $K_0 = 10B$ and row zero $[0, 2t]$ has integer $Y$-endpoints ($0$ and $Qt = Qa/d \in \mathbb{Z}$), the closed cell $[j_0, j_0+1]$ contains $[L_j - \eta_0, L_j + \eta_0]$ for $\eta_0 = 1/(10Bd) \le 2/(QK_0)$, and $G$ is affine of slope $z'$ there. Comparing $G(L_j \pm \eta_0)$ with $C(t, z) + (L_j \pm \eta_0)z$ yields $|z - z'| \le 10Bd\,\epsilon_m \le 160 P^2(10P + 4)2^{-7P}/d < 1/d$.
3. **Drift-error accounting and claim (3):**
   - Since $z' \in [z_0, z_0 + w]$, $|z - z'| < 1/d$, and $m \le 10P < 10d$, the interval between $z_0$ and $z$ adds at most one extra visit per cycle outside $(z_0, z_0 + w)$, giving $|D_m(z) - D_m(z_0)| \le (10Pw + 10) + (10\nu_* + 10) < 10Pw + 10\nu_* + 30$.
   - Writing $g(u) = -K(\{u\}, z)$, the slope jumps **up** by $+1$ at $u = z$ and **down** by $-1$ at wraps $u \equiv 0 \pmod 1$ (locally concave at wraps). Since $m > 8P \gg b > 32$:
     - For $0 \le i < m - b$, $|2^i \delta| \le 2^{-b-1} < 1/d$ (as $d < 2^b$): wraps are impossible and at most $3$ grid points per cycle lie within $1/d$ of $z$, costing $\le 30|\delta|$.
     - For $m - 32 \le i < m$, all $32$ final steps cost $\le 32|\delta|$.
     - For $m - b \le i < m - 32$, $|2^i \delta| \le 2^{-33} < 2^{-32} \ll \min(z, 1 - z)$, so no step crosses both $z$ and a wrap; wraps strictly **decrease** $\Delta_i - \delta(z - \mathbf{1}_{u_i < z})$ for both signs of $\delta$ by concavity, and an upward error requires $|u_i - z| \le 2^{-32}$. Two such hits separated by $1 \le k \le 19$ would force $\mathrm{dist}((2^k - 1)z, \mathbb{Z}) \le (2^k + 1)2^{-32}$, which is ruled out on $z \in [640229913544983, 640229913545001]/2^{50}$ (verified independently for all $1 \le k \le 19$, with minimum safety ratio $> 2317$). Hence at most $1 + b/20$ upward errors occur.
   - Total error coefficient multiplying $|\delta|$: $2 + 30 + 30 + 32 + 1 + 0.5 = 95.5 < 119 = 120 - 1$. Using both signs of $\delta$ against $A(t+\delta, z) - A(t, z) \ge \delta M$ ($0 < M < 1$) yields $|D_m(z_0)| \le 10(Pw + \nu_*) + 120 + b/20$, proving (3).
4. **Fourier interval estimate and (4):** For a coset $S = aH$ of a subgroup $H \le (\mathbb{Z}/d\mathbb{Z})^\times$ of index $J \le 3$ ($d$ odd, squarefree, at most two primes), orthogonality gives $\sum_{m \bmod d} |\widehat{\mathbf{1}_S}(m)|^2 = dP$. A frequency $m$ of additive order $u \mid d$ ($u > 1$) lies in a multiplicative $H$-orbit of size $\ge \varphi(u)/3$ (by surjectivity of $(\mathbb{Z}/d\mathbb{Z})^\times \twoheadrightarrow (\mathbb{Z}/u\mathbb{Z})^\times$), bounding $|\widehat{\mathbf{1}_S}(m)| \le d\sqrt{3/\varphi(u)}$. The interval geometric sums at order $u$ satisfy $\sum_{k=1}^{u-1} \frac{u}{2\min(k, u-k)} \le u(1 + \ln u)$. Dividing by $d$ and using $\varphi(u) \ge u/3$ (for odd squarefree $u$ with $\le 2$ primes, $\varphi(u)/u \ge \frac{2}{3}\cdot\frac{4}{5} = \frac{8}{15} > \frac{1}{3}$) yields $3\sqrt{u}(1 + \ln u)$ per nontrivial divisor $u$, giving $3\sqrt{r}(1 + \ln r)$ for prime $r$ and $9\sqrt{d}(1 + \ln d)$ for $\le 3$ nontrivial divisors. Since $2^{3b/5}/4 \gg 9\sqrt{d}(1 + \ln d)$ at $b > 66\,068\,480$, some $x_i \le 2^{\lceil 3b/5 \rceil}$ occurs; since $\lfloor b/3 \rfloor + \lceil 3b/5 \rceil \le \frac{14}{15}b + 1 < b - 1$, the next $\lfloor b/3 \rfloor$ doubling steps satisfy $u_{i+r} < 1/2 < z_0$. Both endpoints $m_1 = 8P + i$ and $m_2 = m_1 + \lfloor b/3 \rfloor$ lie in $[8P, 10P]$ (as $P > d/4 \gg b/3$). Across this run $D_m(z_0)$ drops by $(1 - z_0)\lfloor b/3 \rfloor > 0.43\lfloor b/3 \rfloor$ (since $1 - z_0 > 0.4313$), so (3) gives $0.43\lfloor b/3 \rfloor < 20(Pw + \nu_*) + 240 + b/10$, hence $Pw + \nu_* > \frac{13}{6000}b - 12.02 > b/500$.

### 2.3 R2: Full-orbit exclusion, proper-subgroup conditions, and both-ends kink bounds (§3)

- **Full unit orbit:** In R2, $d$ is squarefree; $J = 1$ forces $d$ prime, so visits occupy $\{1/d, \dots, (d-1)/d\}$ and $dw < \nu_* + 1$. Since $P = d - 1 < d$, (4) forces $2\nu_* + 1 > Pw + \nu_* > b/500$, unconditionally ruling out any one-visit hull ($\nu_* = 1$) regardless of residue vanishing.
- **Proper subgroup with a singleton hull ($\nu_* = 1$):** Here the extreme endpoints form an R2 pair, so $d$ is squarefree and (4) applies, giving $Pw > b/500 - 1 > 1$, i.e. $w > 1/P$. By the intervening-visit theorem no third active endpoint exists, so $Z(t) = \{z_0, z_0 + w\}$ and $d(z_0 + w) - d(z_0) = w - 1/P > 0$; opposite drift signs then uniquely force $d(z_0) < 0 < d(z_0 + w)$, and neighboring gaps around the lone visit sum to $> d(b/500 - 1)/P$.
- **Exact pair rank and reduced linear congruence:** With $\rho = Px - dR_x$, $A_l = x - dz_l > 0$, $A_s = dz_s - x > 0$, the scaled drifts $Pd\,d(z_l) = \rho - PA_l$ and $Pd\,d(z_s) = \rho - d + PA_s$ have opposite signs iff $\rho$ lies strictly between $PA_l$ and $d - PA_s$ (with $\rho = d - x$ on a full orbit, and $d - PA_s < \rho < PA_l$ required for a proper-subgroup singleton hull). For $\nu = 1$, $F \equiv Y_0 - T_l \Delta N' \pmod B$ with $Y_0 = 2^k(Ex - dN_s')$, reducing $F \equiv 0 \pmod B$ to $V \mid Y_0$ and $T_l \equiv (Y_0/V)(\Delta N'/V)^{-1} \pmod{B/V}$ ($V = \gcd(B, \Delta N')$). For proper subgroups $a$ is odd ($Q = d$) and $\gcd(P, d) = 1$, giving $h = g = \ell = 1$, so this linear test, $F \equiv 0 \pmod E$, and $0 \le F_0 < BE/4$ are necessary and sufficient for a local tie. For even $a$ in a full prime orbit ($d > 3$), $h = \gcd(d-1, 2d) = 2$, $g = 3$, and $\ell \mid d$ with $\ell$ a power of $3$ gives $\ell = 1$. Since $2^{\min(k, \min_i e_i)} \mid F$ in (1) and $\gcd(2, BE) = 1$, placed pairs with $d\Delta L(z_s - z_l) < 2^{\min(k, \min_i e_i)}$ have $|F| < 2^{\min(k, \min_i e_i)} BE$, so zero residues alone force $F = 0$ (automatic for full prime orbits since $d(z_s - z_l) < 2$ and $\Delta L \le 2^{-39}$).
- **Both-ends kink-time bounds (5):**
  - *Forward ($m_- < 6b$):* Every kink $i \in (j, j+D]$ modifies only bit positions $\{m_i, \dots, m_i + 4\}$ of the $Q$-bit word, so $N_l'$ and $N_s'$ share at least their first $m_-$ bits, trapping $x/d \in (z_l, z_s)$ to share those same $m_-$ initial bits. Every length-$b$ subword of the cyclic endpoint word $z_l$ is a length-$b$ itinerary of the 5-boundary rotation (partitioning the phase circle into $\le 5b$ open arcs, in fact $\le b + 4$), giving at most $5b$ distinct length-$b$ blocks; meanwhile $1/d > 2^{-b}$ and $P > 5b + 1$ force any $5b + 1$ consecutive cyclic starts of $x/d$ to yield $5b + 1$ pairwise distinct $b$-bit blocks. Hence $6b$ consecutive common bits are impossible, forcing $m_- < 6b$.
  - *Backward ($m_+ \ge Q - P - 6b - 5$):* At $F = 0$, (1) gives $2^{Q - 5 - m_+} \mid 2^k(Ex - dN_l')$. If $Q - 5 - m_+ - k \ge 6b$, then $x/d \equiv N_l'/E \pmod{2^{6b}}$ in $\mathbb{Z}_2$ (as $d, E$ are odd). Since $-M/(2^L - 1) = M(1 + 2^L + \cdots) \equiv M \pmod{2^{6b}}$ for $6b < L$, the $6b$ cyclic bits immediately preceding index $0$ agree for $x/d$ and $N_l'/E$ (both periods $P, Q \gg 6b$), triggering the same forbidden $5b + 1$ distinct $b$-bit blocks backwards. Since $k \le P$, $m_+ \ge Q - P - 6b - 4 > Q - P - 6b - 5$.
  - *Single-kink exclusion:* If $D = 1$, $m_- = m_+$ forces $Q - P < 12b + 5$. For a proper subgroup ($P \le d/2 \le Q/2$) or even numerator ($Q = 2d, P < d$), $Q - P > d/2 \ge 2^{b-2} \gg 12b + 5$, ruling out $D = 1$ even for an R2 pair embedded in a larger active hull.

### 2.4 R4: Prime-power kink-time and cell-distance exclusions (§4)

For $d = r^e$ ($e \ge 2$), §1 gives $r > 2^{N-1} > 3$, $H = r^{e-1} \mid \nu = Hk$ ($k \ge 1$), and $P = H(r - 1)/J$ with $J \le 3 < r$.

1. **Coset-lift discrepancy $|\nu - P\lambda_z| \le A_r = 4\sqrt{r}\,\mathrm{bits}(r)$:** The reduction kernel $\ker((\mathbb{Z}/r^e\mathbb{Z})^\times \twoheadrightarrow (\mathbb{Z}/r\mathbb{Z})^\times)$ has order $H = r^{e-1}$, coprime to $J \le 3$, so $\langle 2 \rangle$ contains the full kernel and the orbit consists of all lifts of an index-$J$ coset modulo $r$. Counting full length-$r$ blocks in $(dz_l, dz_s)$ exactly (each contributes $P/H$ visits), bounding the remainder interval by §2's prime estimate $3\sqrt{r}(1 + \ln r)$, and adding $1$ for integer-count rounding $|M_{\mathrm{int}} - d\lambda_z| < 1$ yields $|\nu - P\lambda_z| \le 3\sqrt{r}(1 + \ln r) + 1 < 4\sqrt{r}\,\mathrm{bits}(r) = A_r$, with $A_r/H \le 4\,\mathrm{bits}(r)/\sqrt{r} \ll 1/1000$.
2. **Last-kink-time exclusion (6) and single-kink elimination:** With $c = Q/d \in \{1, 2\}$, $s_0 = 2^c \in \{2, 4\}$, $L = 5 + \max_i m_i \in [5, Q]$, and $W_0 = \sum_i 2^{L - 5 - m_i}$ (odd by distinctness of $m_i$), we have $\Delta N' = 5W_0 2^{Q-L}$ and $\lambda_z = \frac{5W_0}{2^L}(1 + 1/E)$. Since $r^e \equiv 1 \pmod{r - 1}$, $2^Q = 2^{c r^e} \equiv s_0 \pmod r$. Reducing $\nu E \equiv P\Delta N' \pmod{Hr}$ after dividing by $H$ and multiplying by $J 2^L$ (valid as $J \mid r - 1$) yields $r \mid M_{\mathrm{raw}} := Jk(s_0 - 1)2^L + s_0 \cdot 5W_0$. Subtracting $(s_0 - 1)r\cdot 5W_0$ yields an **odd** multiple of $r$ (since $2^L$ and $s_0$ are even while $s_0 - 1$, $r$, $5$, and $W_0$ are all odd), hence nonzero with $|M_{\mathrm{odd}}| \ge r$. Algebraic substitution of $\nu/H = k$, $P/H = (r-1)/J$, and $\lambda_z$ verifies the exact identity
   $$M_{\mathrm{odd}} = (s_0 - 1)J 2^L \frac{\nu - P\lambda_z}{H} + 5W_0 + (s_0 - 1)(r - 1)\frac{5W_0}{E},$$
   immediately excluding every configuration satisfying (6).
   - *Multiple kinks with $2^L \le r/2$:* Distinct $m_i \ge 0$ give $W_0 < 2^{L-4}$, so $5W_0 < \frac{5}{16}2^L < 2^L$, and $E \ge 2^{r^2} - 1 > 100r$ makes the LHS of (6) $< (9/2000 + 1.03/2)r < 0.52r < r$.
   - *All single kinks ($D = 1$):* Here $W_0 = 1$, $P\lambda_z \ge H - A_r$ gives $2^L \le 5P(1 + 1/E)/(H - A_r) < 5r\cdot\frac{1001}{999} < 6r$, and substituting into (6) bounds its LHS by $3\cdot 3\cdot 6r/1000 + 5(1 + 1/5) = 54r/1000 + 6 < r$.
3. **Independent cell-distance folding exclusion:** For any $u \mid \gcd(D, P, Q)$, $M_u = 2^u - 1$ divides $B$, $E$, and $\Delta N'$ (by transport $X^D \equiv 1 \pmod{M_u}$). In the sweep residue of §1, $F \equiv -d C_I N_l' \pmod{M_u}$. Both $N_l'$ (unit mod $E$) and $d = r^e$ ($r > 3 \implies r \nmid E$) are units modulo $M_u$, so $F = 0$ forces $M_u \mid C_I$. Merging equal powers of $2$ modulo $u$ ($2^j + 2^j \equiv 2^{(j+1)\bmod u} \pmod{M_u}$) strictly decreases the multiset size while preserving the nonzero residue, terminating at a nonempty mask in $\{1, \dots, 2^u - 1\}$ divisible by $2^u - 1$, which must be all ones ($u$ bits). Hence $\nu \ge u$, with equality iff the original exponents cover all $u$ classes modulo $u$ once. At $\nu = H$ with even $a$, $2H \mid P = H(r-1)$ and $2H \mid Q = 2Hr$, so $2H \mid D$ is impossible (nontrivial since $Q/2^{40} = 2H \cdot r/2^{40} \gg 2H$); for either parity at $\nu = H$, $H \mid D$ forces one intervening visit per time class modulo $H$.

### 2.5 Profile v2 and stop-rule assessment (§§1, 3, 5)

No correction to published **Profile v2** (`2612.signed-discrepancy-binary-champernowne` v2) is required. All new theorems strengthen necessary conditions under the exact same rational-minimizer hypothesis of `GF-650`–`GF-692`, preserve the `GF-692` §6 cross-piece caveat, explicitly distinguish a one-visit hull from a one-visit pair inside a larger hull, and leave open the general opposite-drift pair question, existence of a rational minimizing cut, uniqueness among irrational minimizing cuts, and irrationality of $M$.

---

## 3. Isolated verifier replay, static audit, and independent checks

### 3.1 File integrity, static AST audit, and markdown link check

| File (`notes/phase96/BinaryProfile/`) | Bytes | CR bytes | SHA-256 (LF) |
| --- | ---: | ---: | --- |
| `.gitattributes` | `14` | `0` | `a79691a93b46e49ce460c26ef22afcc03d6eca1e63bf2edbc20e96159510f6c9` |
| `README.md` | `22737` | `0` | `8d230e335398cccc6968db9958313e0ef00d6c68ce70a1b6ad49fdb5148d4061` |
| `verify.py` | `9005` | `0` | `0ac2f005db674327c9fb693059a87a5fe7372b7d6d2c72da63904d2daa1fd43d` |
| `expected.txt` | `426` | `0` | `26d20b8aa104b6ba3c89860788edefe5316c352b5972861f8192238d76bc9a31` |

- **Independent AST audit of `verify.py`:** imports are stdlib only (`ast`, `sys`, `fractions`, `math`, `pathlib`); `asserts=[]`, `divs=[]`, `fconsts=[]`, `fnames=[]` (`0` `assert` statements, `0` true-division `/` operators, `0` `float` or `complex` literals, names, or attributes, `0` CR bytes). All checks execute unconditionally via `check()` in both normal and `-O` modes.
- **Markdown link audit of `README.md`:** All `10` relative file links and section anchors resolve to existing repository files and exact headings.

### 3.2 Isolated replay in both interpreter modes

Under CPython `3.13.13` (AMD64), `notes/phase96/BinaryProfile/verify.py` alone was copied into two fresh empty scratch directories and executed independently:

| Command | Exit code | `stderr` bytes | `stdout` bytes | SHA-256 | Match to `expected.txt` | Elapsed |
| --- | ---: | ---: | ---: | --- | --- | ---: |
| `python -I -B verify.py` | `0` | `0` | `426` | `26d20b8aa104b6ba3c89860788edefe5316c352b5972861f8192238d76bc9a31` | **Byte-identical** | `0.136 s` |
| `python -I -B -O verify.py` | `0` | `0` | `426` | `26d20b8aa104b6ba3c89860788edefe5316c352b5972861f8192238d76bc9a31` | **Byte-identical** | `0.136 s` |

### 3.3 Independent recomputations and adversarial corruption checks

1. **First-principles raw-series verification of all five placed rows:** Computing $C(t, z)$ and $W(t, z)$ directly from the raw periodic definitions of $c_t(y)$ and $K(u, z)$ (without cell integration or transport) confirmed exact integer equality $F_{\mathrm{raw}} = F_{(1)}$ across all five placed rows:
   - `17/53` (ranks 29, 30): $P = 52, Q = 53$, exact match (`100`-bit integer, sign `-1`).
   - `15/47` (ranks 9, 10): $P = 23, Q = 47$, exact match (`67`-bit integer, sign `-1`).
   - `35/109` (ranks 20, 21): $P = 36, Q = 109$, exact match (`140`-bit integer, sign `-1`).
   - `35/109` (ranks 19, 21): $P = 36, Q = 109$, exact match (`140`-bit integer, sign `-1`).
   - `54/169` (ranks 85, 89): $P = 156, Q = 338$, exact match (`492`-bit integer, sign `-1`).
2. **Independent spacing and Fourier checks:** Independently verified all `19` spacing inequalities on $[640229913544983, 640229913545001]/2^{50}$ ($1 \le k \le 19$, minimum margin ratio `2317.71` at $k = 19$) and sanity-checked the §2 Fourier interval discrepancy bound across eight prime and two-prime cosets ($d \in \{15, 21, 35, 47, 53, 55, 77, 109\}$).
3. **Deliberate corruptions:** All `15` built-in corruptions in `verify.py` reject with exact labels. Ten additional external adversarial mutations tested on isolated scratch copies—flipping the sign of `re`, shrinking `cutoff = 1`, perturbing `Y0` by `+1`, perturbing `fold` by `+1`, perturbing `odd` by `+2`, tightening `spacing`, perturbing `prefix` by `+1`, injecting `assert True` (tested under `-I -B -O` so Python strips the runtime assertion while `audit()` still catches it), injecting `1.0`, and injecting `\r\n`—all exited nonzero with immediate diagnostic errors (`ValueError: endpoint`, `tail`, `linear`, `fold`, `odd difference`, `spacing`, `prefix`, `syntax`, `literal`, `line endings`).
