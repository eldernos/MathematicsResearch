# Phase 37 Review R4: Independent Adversarial Audit of `W1-IK-Sonnet` (Tracks I and K)

- **Reviewed commit:** `cb0ae59` (`eldernos/MathematicsResearch`, branch `t3/review-phase37-cyclotomic-transfer`)
- **Reviewed target:** `notes/phase37/w1-cyclotomic-transfer-sonnet.md` and `scripts/phase37_cyclotomic_transfer_sonnet.py` (authored by Claude Sonnet 5.5)
- **Cross-checked reference:** `notes/phase37/audits/s0-audit-gf177-181-sol.md` (GPT-6.2 Sol), `notes/phase36/w1-spectra-transfer-sonnet.md`, `NormalityChecker/CyclotomicFourier.lean`, `NormalityChecker/StonehamOrbit.lean`, `NormalityChecker/CarryClosure.lean`, and `docs/registry/GF.toml` (`GF-34`, `GF-177`, `GF-180`, `GF-181`)
- **Reviewer:** Gemini 4 Neon (High), independent cross-provider adversarial review sub-agent
- **Epistemic caveat:** **Cross-provider AI review is NOT independent human peer review.** All analytical findings below are written proofs / counterexamples verified from first principles; script replays provide **Finite certificate** evidence only.

---

## Executive Verdict

**Verdict: Conditional Pass — Accept After Repairs (1 Critical, 4 Moderate, 8 Minor).**

The core mathematical advances of `W1-IK-Sonnet` are **sound and substantial**:
- **Theorem I1** (exact order-$L$ normality with prescribed rational cyclotomic dimension pair $(\alpha, \beta)$ via $x = U + r_L$, cluster law $(1-\zeta)\lambda + \zeta\tilde{\nu}$, deviation of every $(L+1)$-word, absence of resonant carry seam) survives first-principles verification completely.
- **Theorems I2.1–I2.2** (exact discrepancy spectrum $D^+ = (1-\alpha)D(\nu)$, $D^- = (1-\beta)D(\nu)$, locking $D^+ - D^- = (\beta-\alpha)D(\nu) > 0$, $b^{-L} \le D(\nu) \le 2b^{-L}$) survive completely.
- **Theorem I4.3** ($P_{u p^k} \equiv C_u + k B_u \pmod{p^a}$ with explicit $p$-adic constants) is completely rigorous, algebraically identical to Sol's independent divided-difference derivation in `s0-audit-gf177-181-sol.md`, and in fact admits slightly sharper conclusions ($P_{u p^k} \equiv 0 \pmod p$ identically, period dividing $p^{a-1}$, valid for $k \ge \max(0, a-2)$).
- **Theorem K1.1, Corollary K1.2, and Proposition K1.3** (weighted Cauchy–Schwarz block translation bound replacing $\sqrt{d}$ by $\sum_{g\in G}\sqrt{\pi(g)}$, dropping $M$ from the exceptional-start term, digit-sparse class $\omega(X) = O(X/(\log X)^{1+\eta})$ on prefixes, and persistence of the near-uniform barrier) are completely airtight.
- **Theorem K2.1** (exact floor profile $1$ for $\ell \le L$ and $\alpha$ for $\ell > L$, sharpness of $b^\ell > K$) survives completely; only Consequence (ii) overclaims the single-step profile for general $r \in \mathbb{Q}$.
- **Lemma I3.1, Theorem I3.2(b)–(c), I3.3, I4.1, and I4.2** survive with honest conditional/open boundaries (no unproved claims in I3.3 or I4.1–I4.2).
- **Script verification:** `python -B scripts/phase37_cyclotomic_transfer_sonnet.py` exits with code **0** and passes all sections `C1`–`C9`.

However, **five substantive mathematical issues** (1 Critical, 4 Moderate) must be repaired before registration:
1. **(Critical — K3.2)** Hypothesis (F) omits the stationary carry conservation / transversality condition $c_N/N \to 0$ (or $\lim_{w\to\infty} c_{j+w} b^{-w} = 0$). Without it, an explicit ghost-carry solution ($R_i \equiv 0$, $d_i \equiv 1$, $c_i = 2^i - 1$ for $b=2$) satisfies (F), (G), and ($\Sigma$) with $\bar R = C = C' = 0$ yet has mismatch density $1$ against Theorem K3.2's claimed bound $0$.
2. **(Moderate — I2.3)** Theorem I2.3's realizable-tuple formula $I_a = [\text{endpoints }(1-\zeta)/b + \zeta\nu[a]]$ fails for $b$-adic shifts $r \in \mathbb{Z}[1/b]$ ($\nu = \delta_0$) when $U$ has mixed tail signs (explicit counterexample: Phase 36 family $\mathcal{E}=\{6,8,12,14\}$, weights $\{3,1,-1,-1\}$, $r=0$, giving $I_0 = [1/2, 5/8]$, unattainable by any fixed $\nu$).
3. **(Moderate — I3.2(a))** Under $|c_m| \le b^{m/2}$, future-block terms in $b^n U$ blow up exponentially (like $b^{m/2-1}$) near the right endpoint of the frozen window $W_i = [p^{k_0+k_*(i)+1} S_i, S_{i+1}/p)$ (and remain $\Omega(1)$ even for bounded weights); $W_i$ must be truncated at $S_{i+1}/(3p)$ and $\bigcup \mathcal{E}_i$ must be made $p$-independent.
4. **(Moderate — K2.1 Consequence (ii))** The floor profile of the general class $\{U + r\}$ is *not* single-step (counterexamples: $r=1/7$ gives $((2+\alpha)/3, \alpha, \alpha, \dots)$; $r=1/13$ gives $(1, 1, (2+\alpha)/3, \alpha, \alpha, \dots)$); only the stabilized infimum floor $a_\infty(x) = \alpha$ is invariant across all $r \in \mathbb{Q}$.
5. **(Moderate — K3.2 definition & LP remark)** $d_i^{(M_R,M,w)}$ computes $c_i^0$ from *uncapped* $(R_{i+1},\dots,R_{i+w})$ (not a finite-alphabet window when $R$ is unbounded), and the remark that LP relaxations over stationary measures converge "to the true value" overstates trajectory-level mismatch convergence.

---

## Summary of Classified Findings

| # | Severity | Track / Ref | Issue | Repair Required |
| --- | --- | --- | --- | --- |
| F1 | **Critical** | K3 / Thm K3.2 (L265–275) | Missing transversality / stationary conservation $c_N/N \to 0$; ghost-carry counterexample ($R_i\equiv 0, c_i=2^i-1, d_i\equiv 1$) gives mismatch density $1$ vs bound $0$ | Add $c_N/N \to 0$ (or $\lim_{w\to\infty} c_{j+w}b^{-w}=0$) to (F); take $\limsup_{N\to\infty}$ for fixed $w$ before $w\to\infty$ |
| F2 | **Moderate** | I2 / Thm I2.3 (L106–114) | Realizable-tuple formula for $I_a$ fails at $\nu = \delta_0$ ($r \in \mathbb{Z}[1/b]$) under mixed tail signs; exact counterexample $I_0 = [1/2, 5/8]$ | Restrict Thm I2.3 to $r \in \mathbb{Q}\setminus\mathbb{Z}[1/b]$ ($O(r)\neq\{0\}$) and separate $r\in\mathbb{Z}[1/b]$ via $(\zeta_+, \zeta_-)$ |
| F3 | **Moderate** | I3 / Thm I3.2(a) (L134–138) | Future-block tails diverge near right end of $W_i = [\dots, S_{i+1}/p)$ under $|c_m|\le b^{m/2}$; $\bigcup \mathcal{E}_i$ not enforced $p$-independent | Shrink $W_i$ to $[p^{k_0+k_*(i)+1}S_i, S_{i+1}/(3p)]$ and enforce $p$-independence across blocks |
| F4 | **Moderate** | K2 / Thm K2.1 (L255) | Consequence (ii) falsely asserts whole class $\{U+r\}$ has the single-step floor profile; counterexamples $r=1/7$ and $r=1/13$ | Limit single-step profile to $r_L$ (or $L$-uniform orbits missing an $(L+1)$-word); keep invariance of $a_\infty(x)=\alpha$ for all $r$ |
| F5 | **Moderate** | K3 / Thm K3.2 (L259, L273) | $c_i^0$ uses uncapped $(R_{i+1},\dots,R_{i+w})$; LP-relaxation remark overclaims convergence "to the true value" | State uncapped window explicitly or cap window inputs (adding factor $w+1$ to first two terms); restate LP convergence to limiting LP optimum |
| F6 | **Minor** | I1.2 / Summary (L11, L76; C1 L150) | Summary & C1 overstate converse ("iff $\gcd(s,b)=1$") for plain de Bruijn cycles; counterexample at $(b,L,s,q)=(2,5,2,1)$; I1.2(ii) proof omitted | Qualify converse as universal only when $b^{sq}\gcd(s,b^L) > b^L$ (e.g. $sq=L$); include 3-line proof of I1.2(ii) |
| F7 | **Minor** | I1 / Lean ref (L30, L60, L288) | Step 2 cites private `CyclotomicFourier.orbit` for base $b^\pi$, whose `b` also appears in $b^{up^k}v$; actual public input is `stoneham_orbit_small` | Cite public `NormalityChecker.stoneham_orbit_small` with $b'=b^\pi$, $h'=hp^V$, coprime start $(z b^{i_1})\bmod p^{k+E}$ |
| F8 | **Minor** | I4.3 / C8 (L183–203; C8 L353–357) | Theorem actually gives $P_{up^k}\equiv 0\pmod p$, period $\mid p^{a-1}$, threshold $k\ge\max(0,a-2)$; C8 computes `Em[m]` to ~14 digits, not 30 | Note sharper mod-$p$ vanishing/period; compute `ex` mod $p^{\text{PREC}+j}$ (or update comment/prose to ~14 digits; $a\le 3$ unaffected) |
| F9 | **Minor** | I3.2(c) & Table (L15, L144) | Summary table writes `(UH, TW)` instead of `(AG, TW)`; I3.2(c) rounding must be to multiples of $po$ (not $1/S_j$) | Fix table to `(AG, TW)`; round outward to multiples of $po$ (or $poq_j$) at scale $S_j = p^{r_j}$ |
| F10 | **Minor** | I4.2 (L172) | For $r \in \mathbb{Z}[1/b]$, the RR symbolic lift can be a mixture of $\delta_{0^\infty}$ and $\delta_{(b-1)^\infty}$ rather than a single $\tilde{\nu}$ | Note that RR limit is a zero-entropy shift-invariant measure (mixture of $\delta_{0^\infty}, \delta_{(b-1)^\infty}$ when $r\in\mathbb{Z}[1/b]$) |
| F11 | **Minor** | K1 / Cor K1.2 (L237–238) | K1.2(a) needs $\eta>0$ and explicit prefix qualifier (moving windows require local sparsity); K1.2(b) needs both lifts of *every* $b$-adic point in $\Gamma$ | Add $\eta>0$ and prefix scope in K1.2(a); change "lifts of 0" to "lifts of every $b$-adic point in $\Gamma$" in K1.2(b) |
| F12 | **Minor** | K3 / Prop K3.3 (L279) | Finite block parameterized by $\ell\to\infty$ has asymptotic density $0$ for each fixed $\ell$ | Concatenate blocks of lengths $\ell_k\to\infty$ (or use $R_i\equiv b-1, c_i\equiv 1, d_i\equiv 0$) for a single infinite sequence |
| F13 | **Minor** | C2 prose / script (L68; C2 L195–227) | Note says $\ell=2$ error "within 0.023", while script gives `0.023148...`; C2(i) has no explicit truncation-error assertion | Change `0.023` to `0.024` (or `≈ 0.023`); optionally assert tail bound $< 1/(2^8\cdot 5)$ in C2(i) |

---

## Detailed Findings and Concrete Repairs (Critical & Moderate)

### F1 (Critical) — Missing stationary conservation $c_N/N \to 0$ in Hypothesis (F) and Theorem K3.2

**Where:** `notes/phase37/w1-cyclotomic-transfer-sonnet.md`, lines 265–275.

**Problem:** Hypothesis (F) states only
$$\sup_N \frac{1}{N} \sum_{i \le N} R_i \le \bar R < \infty,$$
and claims parenthetically that Lemma K3.1(iii) automatically gives a finite mean carry $\le \bar R/(b-1) + o(1)$. However, Lemma K3.1(iii) reads
$$(b-1)\sum_{j=1}^{N-1} c_j = \sum_{i=1}^N R_i - \sum_{i=1}^N d_i + c_N - b c_0.$$
Dividing by $N$ leaves the right-boundary term $+c_N/N$. For an infinite carry sequence solving the local recurrence $R_{i+1} + c_{i+1} = d_{i+1} + b c_i$ ($i \ge 0$), hypotheses (F), (G), and ($\Sigma$) place no constraint on $c_N$, allowing exponentially growing "ghost carries" that completely falsify both the mean-carry bound and Theorem K3.2.

**Explicit Counterexample:** Fix $b = 2$ and set for all $i \ge 1$:
$$R_i = 0, \qquad d_i = 1, \qquad c_0 = 0, \qquad c_i = 2^i - 1.$$
1. *Carry recurrence:* $R_{i+1} + c_{i+1} = 0 + (2^{i+1} - 1) = 1 + 2(2^i - 1) = d_{i+1} + 2 c_i$ holds for every $i \ge 0$.
2. *Hypotheses (F), (G), ($\Sigma$):*
   - (F) holds with $\bar R = 0$.
   - (G) holds with $C = 0$ and any $\kappa \in (0, 1)$, since $(R_i - t)_+ \equiv 0$.
   - ($\Sigma$) holds with $C' = 0$ and any $\rho \in (0, 1)$, since $R_i \equiv 0$ implies $d_{j+i}^0 \equiv 0 \neq b-1$ for every $j, i, w$.
3. *Failure of Theorem K3.2:* For every $M_R, M, w$ and every $i \ge 1$, $c_i^0 = 0$ and $d_i^{(M_R,M,w)} = (0+0)\bmod 2 = 0 \neq 1 = d_i$. The mismatch density is **$1$**, whereas Theorem K3.2 asserts it is at most $0 + 0 + 0 + 0 = 0$.

*(This directly reflects the warning in `docs/registry/GF.toml` (`GF-180`, line 2709) that passing finite-window carry identities to empirical limits requires genuine stationary carry conservation rather than raw-sum moment bounds alone.)*

**Concrete Repair:**
1. Add the explicit **stationary conservation / transversality hypothesis** to (F):
   $$\lim_{N \to \infty} \frac{c_N}{N} = 0$$
   (or the stronger canonical boundary condition $\lim_{w \to \infty} c_{j+w} b^{-w} = 0$ for each $j$, which under (G) forces $R_k \le 1 + \log(Ck)/\log(1/\kappa) = O(\log k)$ and hence $c_N = \lfloor \sum_{r\ge 1} R_{N+r} b^{-r} \rfloor = O(\log N) = o(N)$).
2. Under (F) + $c_N/N \to 0$, Lemma K3.1(iii) yields
   $$\limsup_{N \to \infty} \frac{1}{N} \sum_{j=1}^{N-1} c_j \le \frac{\bar R}{b-1}.$$
3. In step (b) of the proof of Theorem K3.2, carefully track shifted prefix indices by taking $\limsup_{N\to\infty}$ first for fixed $w$:
   $$\frac{1}{N} \sum_{j=0}^{N-1} (c_j - M)_+ \le \sum_{i=0}^{w-1} b^{-(i+1)} \frac{N+i+1}{N} C\kappa^{(b-1)M} + b^{-w} \frac{N+w}{N} \cdot \frac{1}{N+w} \sum_{k=1}^{N+w} c_k.$$
   Taking $\limsup_{N\to\infty}$ gives $\le \frac{1 - b^{-w}}{b-1} C\kappa^{(b-1)M} + b^{-w} \frac{\bar R}{b-1}$; letting $w \to \infty$ eliminates the boundary term and yields $\limsup_{N\to\infty} N^{-1}\sum_{j<N}(c_j - M)_+ \le \frac{C}{b-1}\kappa^{(b-1)M}$.
4. Similarly in step (c), for fixed $w$, Markov's inequality on shifted indices gives $\limsup_{N\to\infty} N^{-1}\#\{i \le N : c_{i+w} > b^{\lceil w/2\rceil}\} \le \frac{\bar R}{b-1} b^{-\lceil w/2\rceil}$.

---

### F2 (Moderate) — Theorem I2.3 fails at $\nu = \delta_0$ ($b$-adic shifts) for mixed-sign combinations

**Where:** `notes/phase37/w1-cyclotomic-transfer-sonnet.md`, lines 106–114.

**Problem:** Theorem I2.3 asserts that on $\mathfrak{F} = \{U + r : \rho > 0, r \in \mathbb{Q}\}$, the map $(U, r) \mapsto (\dim_{\mathrm{FS}}, \mathrm{Dim}_{\mathrm{FS}}, L(x), D^-, D^+, I_0, \dots, I_{b-1})$ has image *exactly* the set of tuples $(\alpha, \beta, L(\nu), (1-\beta)D(\nu), (1-\alpha)D(\nu), \{I_a\})$ including "$\nu = \delta_0$ with a sign pattern", where $I_a$ has endpoints $(1-\zeta)/b + \zeta\nu[a]$ for $\zeta \in \{1-\beta, 1-\alpha\}$, and asserts that the dimension and atom coordinates are independent.

When $r \in \mathbb{Z}[1/b]$ (so $O(r) = \{0\}$, $\nu = \delta_0$) and $U$ has **mixed tail signs** ($\zeta_+ \not\equiv 0$ and $\zeta_- \not\equiv 0$), the digit-0 and digit-$(b-1)$ frequencies at cutoff $t$ are $(1-\zeta(t))/b + \zeta_+(t)$ and $(1-\zeta(t))/b + \zeta_-(t)$ (Phase 36 H2.4). Because the ratio $\zeta_+(t)/\zeta(t)$ varies with $t$, $I_0$ and $I_{b-1}$ are *not* determined by any single fixed measure $\nu$, nor are mixed sign patterns available in the single-run equality case $\theta(\beta) = p\theta(\alpha)$.

**Explicit Counterexample:** Take $p = 3$, $b = 2$, $\mathcal{E} = \{6, 8, 12, 14\}$, weights $c_6 = 3, c_8 = 1, c_{12} = -1, c_{14} = -1$, and $r = 0$ (Phase 36 S4/S5 realization of $(\alpha, \beta) = (1/2, 2/3)$, $\zeta \in [1/3, 1/2]$).
- Resonant cells: $R_+ = \{18, \dots, 23\}$ (positive tail) and $R_- = \{36, \dots, 41\}$ (negative tail).
- Exact evaluation of $f_0(t) = (1 - \zeta(t))/2 + \zeta_+(t)$ over $t \in [14, 42]$ gives **$I_0 = [1/2, 5/8]$** (attaining $1/2$ at $t=18$ and $5/8$ at $t=24$).
- Any fixed $\nu[0] \in [0, 1]$ produces endpoints $\frac{1}{2} + (\nu[0] - \frac{1}{2})\zeta$ at $\zeta \in \{1/3, 1/2\}$: $\nu[0] = 1$ gives $[2/3, 3/4]$; $\nu[0] = 0$ gives $[1/4, 1/3]$; forcing an endpoint to equal $1/2$ forces $\nu[0] = 1/2$, which yields the singleton $\{1/2\} \neq [1/2, 5/8]$.

**Concrete Repair:** Restrict Theorem I2.3 to non-$b$-adic rationals $r \in \mathbb{Q} \setminus \mathbb{Z}[1/b]$ (equivalently $O(r) \neq \{0\}$), where every orbit point is bounded away from all $b$-adic rationals, tail signs have no effect, $L(\nu) = \max\{\ell \ge 0 : \nu_\ell \text{ uniform}\}$ is well-defined, and the stated product-image classification holds verbatim. State the $b$-adic case $r \in \mathbb{Z}[1/b]$ ($\nu = \delta_0$) separately: $(D^-, D^+) = (1-\beta, 1-\alpha)$ and $L(x) = 0$ still hold, while $I_0 = \operatorname{im}((1-\zeta)/b + \zeta_+)$ and $I_{b-1} = \operatorname{im}((1-\zeta)/b + \zeta_-)$ depend on the signed-run decomposition (reducing to the single-measure formula on the uniform-sign subfamily $\zeta_-\equiv 0$ or $\zeta_+\equiv 0$).

---

### F3 (Moderate) — Future-block tail divergence near the right endpoint of $W_i$ in Theorem I3.2(a)

**Where:** `notes/phase37/w1-cyclotomic-transfer-sonnet.md`, lines 134–138.

**Problem:** A frozen lacunary combination permits integer weights $|c_m| \le b^{m/2}$ on blocks $\mathcal{E}_i \subset (S_i/p, S_i]$, and sets the frozen window to $W_i = [p^{k_0+k_*(i)+1} S_i, S_{i+1}/p)$. Theorem I3.2(a) claims that on resonant positions of $W_i$, "the future blocks contributing only tails since their exponents exceed $n$. In particular, on resonant positions of a frozen window H1 holds with an integer prefix, so the cluster of any cutoff in a deep frozen window has a zero-entropy atomic part of mass $\zeta$."

**Explicit Counterexample:** Take $m \in \mathcal{E}_{i+1}$ with $m = \lfloor S_{i+1}/p \rfloor + 1$, $c_m = \lfloor b^{m/2} \rfloor$, and $n = m - 1 \in W_i$. Then the $j = 0$ term of block $i+1$ in $b^n U$ is
$$(p-1) c_m b^{n-m} = (p-1)\lfloor b^{m/2} \rfloor b^{-1} \asymp b^{m/2 - 1} \to +\infty,$$
destroying the H1 tail bound $O(p^{-k})$ across the entire upper region $[S_{i+1}/(2p), S_{i+1}/p) \subset W_i$. Even for bounded weights ($|c_m| = 1$), at $n = m - 1$ the contribution is $(p-1)b^{-1} \ge 1/b \neq o(1)$. Furthermore, $\mathcal{E}_i \subset (S_i/p, S_i]$ does not by itself prevent $m' = p^r m$ across blocks, so $p$-independence of $\bigcup_{i\ge 1} \mathcal{E}_i$ is not guaranteed.

**Concrete Repair:**
1. Shrink the frozen window to $W_i = [p^{k_0 + k_*(i) + 1} S_i, S_{i+1}/(3p)]$ (or, if weights are uniformly bounded $|c_m| \le C$, to $[p^{k_0+k_*(i)+1} S_i, S_{i+1}/p - \Delta_i]$ with $\Delta_i \to \infty$ faster than $\log_b(S_{i+1}/S_i)$). For $n \le S_{i+1}/(3p)$ and every $m \in \mathcal{E}_r$ ($r \ge i+1$), $m > S_{i+1}/p \ge 3n$, so $n - m/2 \le -m/6$, and the total future-block contribution to $b^n U$ is
   $$\le (p-1) \sum_{r > i} \sum_{m \in \mathcal{E}_r} \sum_{j \ge 0} p^{-j} b^{n - m/2} \le p \sum_{m > S_{i+1}/p} b^{-m/6} = O\bigl(b^{-S_{i+1}/(6p)}\bigr) \ll p^{-k}$$
   once $S_{i+1}$ is chosen sufficiently large relative to $S_i$.
2. Require $\bigcup_{i \ge 1} \mathcal{E}_i$ to be $p$-independent (in Theorem I3.2(c), multiply the rounding modulus $p o$ of block $j$ by a fresh prime $q_j > S_{j-1}$ coprime to $p$ before choosing $r_j$ large enough that $p o q_j / p^{r_j} \to 0$).

---

### F4 (Moderate) — Consequence (ii) of Theorem K2.1 overclaims single-step floor profile for $\{U + r\}$

**Where:** `notes/phase37/w1-cyclotomic-transfer-sonnet.md`, line 255.

**Problem:** Consequence (ii) states: "The infimum floor $\alpha$ does not depend on $r$, $L$, or the rational translation, and by Phase 36 I3.1 it is invariant under all rational affine maps ... **so the floor profile of the whole class $\{U + r\}$ is the single-step profile above.**"

While the *infimum* floor $a_\infty(x) = \lim_{\ell\to\infty} a_\ell(x) = \alpha$ is invariant across all $\{U + r\}$, the sequence $\ell \mapsto a_\ell(U + r)$ is **not** single-step for general $r \in \mathbb{Q}$.

**Explicit Counterexamples (base $b = 2$):**
- $r = 1/7$ (periodic word `001`, period $3$): $\nu_1[0] = 2/3, \nu_1[1] = 1/3$, so $a_1(\mu_\zeta) = (1-\zeta) + 2\zeta/3 = 1 - \zeta/3$, giving $a_1(U + 1/7) = \frac{2+\alpha}{3} \in (\alpha, 1)$; for $\ell \ge 2$, `11` is absent ($\nu_2[11] = 0$), so $a_\ell(U + 1/7) = \alpha$. Profile: $\bigl(\frac{2+\alpha}{3}, \alpha, \alpha, \dots\bigr)$.
- $r = 1/13$ (periodic word `000100111011`, period $12$): $\nu_1, \nu_2$ are uniform ($a_1 = a_2 = 1$), $\min_{|w|=3} \nu_3[w] = 1/12 > 0$ gives $a_3(U + 1/13) = \frac{2+\alpha}{3} \in (\alpha, 1)$, and $2^4 = 16 > 12$ forces an absent $4$-word so $a_\ell(U + 1/13) = \alpha$ for $\ell \ge 4$. Profile: $\bigl(1, 1, \frac{2+\alpha}{3}, \alpha, \alpha, \dots\bigr)$ — three distinct levels.

**Concrete Repair:** Replace the bolded clause on line 255 with: "the **stabilized infimum floor** $a_\infty(x) = \alpha$ is invariant across the whole class $\{U + r\}$ (and all its rational-affine images), while the exact single-step profile $(1, \dots, 1, \alpha, \alpha, \dots)$ holds for de Bruijn shifts $r_L$ (and more generally for any $r$ whose periodic orbit $\nu$ is $L$-uniform and omits at least one $(L+1)$-word); general rational shifts such as $r=1/7$ or $r=1/13$ produce intermediate values strictly between $\alpha$ and $1$ before stabilizing at $\alpha$ once $b^\ell > K$."

---

### F5 (Moderate) — Uncapped window inputs in $d_i^{(M_R,M,w)}$ and overstated LP convergence remark in K3.2

**Where:** `notes/phase37/w1-cyclotomic-transfer-sonnet.md`, lines 259 and 273.

**Problem:**
1. On line 259, $d_i^{(M_R, M, w)} = (\min(R_i, M_R) + \min(c_i^0, M)) \bmod b$ is called "a function of a finite window and a finite state, i.e. the finite-state relaxation of the problem." However, $c_i^0$ is computed from the *uncapped* window $(R_{i+1}, \dots, R_{i+w})$. If $R$ is unbounded, $(R_{i+1}, \dots, R_{i+w})$ takes values in $\mathbb{N}^w$ (infinite alphabet), so $d_i^{(M_R,M,w)}$ is not a finite-alphabet block code unless $R_{i+1}, \dots, R_{i+w}$ are also capped at $M_R$ (and intermediate carries capped at $M$ for a finite-state transducer of state size $M+1$).
2. On line 273, the text claims that "any relaxation hierarchy of such level systems (for instance linear programs over stationary measures of the level system with the moment and overflow constraints) converges to the true value." Trajectory-level mismatch density $\to 0$ implies that finite-word statistics of the truncated trajectory converge to those of the true trajectory, and that LP optima over stationary measures satisfying uniform (F)+conservation+(G)+($\Sigma$) constraints converge to the limiting infinite-window **LP optimum** — not necessarily to the value of one specific sequence $R$ (whose empirical measure may lie strictly inside the feasible set of the LP).

**Concrete Repair:**
1. Either state explicitly that line 259 caps only column $i$ while leaving $(R_{i+1}, \dots, R_{i+w})$ uncapped, **or** define the genuinely finite-alphabet capped-window digit $\tilde d_i^{(M_R,M,w)}$ using $\min(R_{i+r}, M_R)$ for $0 \le r \le w$ and intermediate carries capped at $M$. In the latter case, a mismatch requires either $G_i^{(w)} \ge 1$, or $R_{i+r} > M_R$ for some $0 \le r \le w$, or $c_{i+r} > M$ for some $0 \le r \le w$, replacing the bound of Theorem K3.2 by
   $$(w+1)C\kappa^{M_R} + \frac{(w+1)C}{b-1}\kappa^{(b-1)M} + \frac{\bar R}{b-1}b^{-\lceil w/2\rceil} + C'\rho^{\lfloor w/2\rfloor},$$
   which still converges geometrically whenever $M_R, M$ grow linearly with $w$ (e.g., $M_R = M = w$).
2. Rewrite the last sentence of line 273 to state separately: (a) for a fixed trajectory satisfying (F), $c_N/N\to 0$, (G), and ($\Sigma$), every length-$s$ digit-window statistic of the level system converges to the true statistic with error $\le s$ times the mismatch density; (b) for an LP relaxation over stationary measures subject to uniform (F)+(G)+($\Sigma$) and stationary carry conservation, the level optima converge to the optimal value of the limiting uncapped infinite-window problem.

---

## Minor Findings (F6–F13)

- **F6 (I1.2 / Summary table & C1 printout — lines 11, 76; script line 150):** The summary table ("Plain de Bruijn cycles give power-radix normality only for $\gcd(s,b) = 1$") and C1 printout ("holds iff $\gcd(s,b)=1$") overstate the converse. Proposition I1.2(i) itself carefully states "in general not uniform". When $b^{sq}\gcd(s, b^L) > b^L$ (in particular whenever $sq = L$ and $\gcd(s,b)>1$), uniformity is indeed impossible for *every* de Bruijn cycle by cardinality ($\pi/\gcd(s,\pi) < b^{sq}$). However, when $sq < L$ and $b^{sq}\gcd(s,b^L) \le b^L$, non-Lyndon plain de Bruijn cycles can be step-$s$ uniform despite $\gcd(s,b) > 1$: explicit counterexample at $(b, L, s, q) = (2, 5, 2, 1)$, cycle `[0,0,1,0,0,0,1,1,0,1,0,1,1,0,0,1,0,1,0,0,1,1,1,1,1,0,1,1,1,0,0,0]` (all 32 binary 5-words occur once cyclically, yet even-index 2-blocks `00, 01, 10, 11` occur exactly 4 times each). Also, Proposition I1.2(ii) omits the short proofs of base-$b$ order $s(q-1)+1$ and aligned nonresonant cancellation (both are valid; verified below).
- **F7 (I1 / Lean citation — lines 30, 60, 288):** The note cites the private lemma `CyclotomicFourier.orbit` for base $b' = b^\pi$ and initial residue $A b^{i_1}$. In `NormalityChecker/CyclotomicFourier.lean` (lines 15–20), `orbit` uses the same parameter `b` in both `(b:ℤ_[p])^(u*p^k)*v` and `(b:ℝ)^i`, so instantiating `b := b^π` changes the first factor to `(b^π)^(u*p^k)`. The actual Lean theorem needed is the already **public** `NormalityChecker.stoneham_orbit_small` in `NormalityChecker/StonehamOrbit.lean` (lines 99–102), applied with `b := b^π`, `c := p`, `h := h * p^V`, and coprime starting residue `(z * b^{i_1}) mod p^{k+E}`. Thus Step 2 is mathematically sound and formalizing Theorem I1 does not need `CyclotomicFourier.orbit` made public.
- **F8 (I4.3 & C8 precision — lines 183–203; script lines 353–357):** In Theorem I4.3, every term in the bracket of line 198 lies in $p\mathbb{Z}_p$ ($p S_0 \in p\mathbb{Z}_p$, $L \in p\mathbb{Z}_p$, $E_m(K_m) \in p^2\mathbb{Z}_p$), which gives three strictly stronger facts: (i) $P_{u p^k} \equiv 0 \pmod p$ identically for all $k \ge 0$ (not merely constant mod $p$); (ii) $B_u \in p\mathbb{Z}_p$, so the period of $C_u + k B_u \pmod{p^a}$ divides $p^{a-1}$ (explaining C8's period $3$ for $U/9$); (iii) $E_m(K_m) \equiv E_m \pmod{p^{k+3}}$ and $(e^{u p^k L} - 1)\cdot[\text{bracket}] \in p^{k+2}\mathbb{Z}_p$, so the congruence holds for all $k \ge \max(0, a-2)$. Meanwhile, in `atom_base` (script lines 353–357), `ex` is reduced mod $p^{\text{PREC}}$ (`PREC = 30`) before dividing by $p^j$ for $j \le 16$, and the $j$-th summand has valuation $\ge j+2$ (not $2j+2$), so `Em[m]` is accurate to ~14 $p$-adic digits rather than 30 (contradicting line 203 and script comment line 353). Since C8 only checks $a \le 3$, all 195 checked residues remain 100% exact.
- **F9 (I3 Summary table & I3.2(c) — lines 15, 144):** The Summary table (line 15) writes `(UH, TW)` whereas Sections I3.2(d) and I3.3 name the hypotheses `(TW)` and `(AG)`, and Section 6 (line 284) uses `(UH)` for the *false* per-cell short-segment estimate. Also, in Theorem I3.2(c) (line 144), applying Phase 36's Staircase/Path lemma requires run endpoints to be multiples of $p o$ (not arbitrary integers at resolution $1/S_j$); rounding outward to multiples of $p o$ at scale $S_j = p^{r_j}$ (with $p o / p^{r_j} \to 0$) makes the proof exact.
- **F10 (I4.2 — line 172):** When $r \in \mathbb{Z}[1/b]$ ($O(r) = \{0\}$), the RR symbolic lift need not be a single orbit $\tilde{\nu}$ if the combined tail sign $\tau_n^{(p)} + \tau_n^{(q)}$ varies; it is a convex combination of $\delta_{0^\infty}$ and $\delta_{(b-1)^\infty}$, which is still shift-invariant with entropy $0$, so the entropy bracket and dimension bounds hold unchanged.
- **F11 (K1 / Corollary K1.2 — lines 237–238):** In K1.2(a), add $\eta > 0$ explicitly and clarify that Corollary K1.2(a) is a **prefix** result ("windows of arbitrary length" refers to nonzero digit runs inside $z$, *not* arbitrary moving observation windows, which fail on the $e_i = i^3$ example whenever an observation window lies inside a nonzero run; moving observation windows $[N_0, N_0+H)$ require local sparsity $\#(\Omega \cap [N_0+1, N_0+H+W]) = o(H/\log H)$ and local discrepancy of $y$). In K1.2(b) (line 238), "(including both symbolic lifts of $0$; at most $2d$ blocks)" should read "(including both symbolic lifts of every $b$-adic point in $\Gamma$; at most $2d$ blocks)", matching the $2d$ count.
- **F12 (K3 / Proposition K3.3 — line 279):** The counterexample $R_i = b-1$ ($1 \le i \le \ell$), $R_{\ell+1} = b$, $0$ afterwards is a family of finite sequences (each fixed $\ell$ has asymptotic mismatch density $0$ as $N\to\infty$). Concatenating blocks of growing lengths $\ell_k \to \infty$ (each consisting of $\ell_k$ copies of $b-1$ followed by one $b$, which has canonical carries $c_i \equiv 1$) — or taking the constant seam $R_i \equiv b-1, c_i \equiv 1, d_i \equiv 0$ — gives a *single* infinite sequence satisfying (F), $c_N/N \to 0$, and (G) with asymptotic mismatch density $1$ for every fixed $w$.
- **F13 (C2 rounding & uncertified truncation — line 68; script lines 195–227):** Note line 68 reports C2 finite-measurement errors "within 0.011, 0.023, 0.021", whereas the script prints `0.023148148...` for $\ell = 2$ (strictly $> 0.023$; should be `0.024` or `≈ 0.023`). Also C2(i) uses `p36.Simulator(..., window=64)` without asserting an explicit tail enclosure against the $1/(2^8\cdot 5)$ dyadic margin (though the margin exceeds the truncation error by $> 10^{14}$).

---

## Track-by-Track First-Principles Mathematical Audit

### 1. Track I1: Arbitrary-Order Normality `x = U + r_L` and Relation to `GF-34`

- **Lemma 0 (orbit geometry):** Verified from scratch. For any de Bruijn cycle $c$ of order $L \ge 1$ over $\{0, \dots, b-1\}$ of length $\pi = b^L$, every $L$-word appears once cyclically, so all $\pi$ shifts of $r_L = N_c / (b^\pi - 1)$ are distinct ($|O| = \pi$). Since $b \ge 2$ and every 1-letter appears, $1 \le N_c \le b^\pi - 2$, so every $y \in O$ has the form $j/(b^\pi - 1)$ with $1 \le j \le b^\pi - 2$, giving $y \in [1/(b^\pi - 1), 1 - 1/(b^\pi - 1)]$ and excluding all $b$-adic rationals ($\gcd(b^\pi - 1, b) = 1$). Each length-$L$ open cylinder contains exactly one point of $O$, giving $\nu_\ell[w] = b^{-\ell}$ for $\ell \le L$, while at $\ell = L+1$ exactly $b^L$ words occur (frequency $b^{-L}$) and $b^{L+1} - b^L$ have frequency $0$. For $D(\nu)$: a single atom gives $D(\nu) \ge b^{-L}$, and any arc $I$ is bracketed by unions of length-$L$ cylinders differing by at most two boundary cylinders, each contributing error at most $b^{-L}$, so $b^{-L} \le D(\nu) \le 2 b^{-L}$.
- **Theorem I1:** Verified step by step.
  - *Resonant cells (Step 1):* For $k$ with $C p^{-k} < \min(\delta_\ell, 1/(b^\pi - 1))$, $T^n r_L + \tau_n$ lies strictly inside the open $\ell$-cylinder of $T^n r_L$ and stays strictly in $(0, 1)$, so the first $\ell$ digits match $T^n r_L$ regardless of $\operatorname{sign}(\tau_n)$ (no resonant carry/borrow seam, item 4). Periodicity of $T^n r_L$ gives $T\nu_\ell[w] + O(\pi)$ occurrences over any initial cell segment of length $T$.
  - *Nonresonant cells (Step 2):* Splitting $i = i_1 + \pi j$ ($0 \le i_1 < \pi$) fixes the unimodular factor $e(h T^{up^k + i_1} r_L)$ and reduces the $U$-character sum to `NormalityChecker.stoneham_orbit_small` (see F7) in base $b' = b^\pi$ ($\gcd(b^\pi, p) = 1$) with coprime starting residue $(z b^{i_1})\bmod p^{k+E}$, yielding $o(p^k)$ uniformly in $T \le p^k$ for every fixed $h \neq 0$, hence $T b^{-\ell} + o(p^k)$ for every cylinder $w$.
  - *Assembly, order $L$, failure at $L+1$, and spectrum (Steps 3–6):* Summing over scales yields $f_w(N) = (1-\zeta(N))b^{-\ell} + \zeta(N)\nu_\ell[w] + o(1)$ uniformly in $N$. For $\ell \le L$, $\nu_\ell[w] = b^{-\ell}$ cancels $\zeta(N)$ identically, giving $f_w(N) \to b^{-\ell}$. For $\ell = L+1$, as $\zeta$ ranges over $[1-\beta, 1-\alpha] \subset (0, 1)$, non-occurring words have cluster interval $[\alpha, \beta] b^{-(L+1)}$ (strictly below $b^{-(L+1)}$ since $\beta < 1$) and occurring words have $[1 + (b-1)(1-\beta), 1 + (b-1)(1-\alpha)] b^{-(L+1)}$ (strictly above $b^{-(L+1)}$ since $\beta < 1$), so **every** $(L+1)$-word deviates. Cluster measures are $(1-\zeta)\lambda + \zeta\tilde{\nu}$ with affine entropy $(1-\zeta)\log b$, giving $(\dim_{\mathrm{FS}}, \mathrm{Dim}_{\mathrm{FS}}) = (\alpha, \beta)$ and irrationality (Haar mass $\ge \alpha > 0$).
- **Proposition I1.2 (power-radix alignment):**
  - *Part (i):* Along aligned global positions $n \equiv 0 \pmod s$, $n \bmod \pi$ cycles through the $0$-coset $d\mathbb{Z}/\pi\mathbb{Z}$ ($d = \gcd(s, \pi)$) independently of the resonant cell $(u, k)$, while nonresonant cells equidistribute at aligned starts via `stoneham_orbit_small` in base $b^{\mathrm{lcm}(s, \pi)}$. When $\gcd(s, b) = 1$, $d = 1$, so all $\pi$ orbit points are visited uniformly and $sq \le L$ implies radix-$b^s$ order-$q$ normality. For $b=2, L=2, s=2$, even positions of `0011` visit only `00` and `11`, giving radix-4 digit frequencies $(1-\zeta)/4 + \zeta/2$ (digits $0, 3$) and $(1-\zeta)/4$ (digits $1, 2$). See F6 for the converse overstatement at $sq < L$.
  - *Part (ii):* For a base-$B$ ($B = b^s$) de Bruijn cycle of order $q$ expanded into base $b$ (period dividing $\pi = s B^q$), every base-$b$ window of length $\ell = s(q-1)+1$ starting at offset $r_0 \in \{0, \dots, s-1\}$ inside a base-$B$ block lies completely within $q$ consecutive base-$B$ blocks ($r_0 + s(q-1) + 1 \le sq$). Since the $q$-tuples of base-$B$ blocks visit $\{0, \dots, b-1\}^{sq}$ bijectively, each length-$\ell$ base-$b$ word occurs $b^{s-1}$ times per offset, hence $s b^{s-1}$ times over length $s b^{sq}$, giving exact frequency $b^{-\ell}$. Failure at radix-$B$ order $q+1$ and at radix-$b$ length $\le sq + \lceil \log_b s\rceil + 1$ ($b^\ell > s b^{sq}$) both hold unconditionally.
- **Relation to `GF-34`:** Checked against `docs/registry/GF.toml` lines 609–619. `GF-34` constructs reciprocals $1/x$ that are $L$-normal (in fact $(L+1)$-normal via balanced edge traversal, not exact order $L$) with $D_{\max}(b, L) = 2/b^L$, without prescribing $(\dim_{\mathrm{FS}}, \mathrm{Dim}_{\mathrm{FS}})$. The comparison on line 70 is accurate and appropriately notes that priority against external literature beyond `GF-34` is unsettled.

### 2. Track I2: Discrepancy Spectrum and Realizable Tuples

- **Exact formula $D(\nu) = 1/k + \max g - \min g$:** Verified for all circular arcs (wrap-around and non-wraparound, open and closed, with or without ties) and verified equivalent to half-open interval discrepancy on $[0, 1)$ because complements preserve $|\nu(I) - |I||$ and every closed/open non-wraparound interval in $[0, 1)$ is approached by half-open intervals $[u, v) \subseteq [0, 1)$.
- **Theorem I2.1 & Corollary I2.2:** Verified completely, including for strictly preperiodic $r \in \mathbb{Q}$ (preperiod contributes $O(1/N)$). Both the upper bound $|I_{\mathrm{count}}/N - |I|| \le \zeta(N)(D(\nu) + 2\eta) + o(1)$ (including the degenerate regimes $|I|+2\eta \ge 1$ and $|I| \le 2\eta$) and the lower bound via $I = J^{+\eta}$ for an extremal closed arc $J$ (with $|J| + 2\eta < 1$ once $\eta < D(\nu)/3$, using $S_+ = S_-$) hold uniformly in $I$. Locking $D^+ - D^- = (\beta - \alpha) D(\nu) > 0$ follows immediately from $\alpha < \beta$ (Phase 36 H2.5) and $D(\nu) \ge 1/|O(r)| > 0$; $D^+ \le 2(1-\alpha)b^{-L}$ matches `GF-34`'s universal bound $2/b^L$.
- **Theorem I2.3:** Fails for $r \in \mathbb{Z}[1/b]$ ($\nu = \delta_0$) with mixed tail signs (see **F2**); completely valid once restricted to $r \in \mathbb{Q} \setminus \mathbb{Z}[1/b]$.

### 3. Track I4.3: $p$-Divisible Denominators and Comparison with Sol's Audit

- **First-principles re-derivation:** For a resonant cell $(u, k)$, the completed indices are $0 \le j \le K_m = k + d_m(u)$, giving
  $$Q_k = P_{u p^k} = (p-1) b^{u p^k} \sum_m c_m \sum_{j=0}^{K_m} p^{-j} b^{-m p^j}.$$
  Writing $b = \omega \langle b \rangle$ with $\omega^{p-1} = 1$, $L = \log_p \langle b \rangle \in p\mathbb{Z}_p$ ($p$ odd), and $\omega^p = \omega$:
  $$b^{u p^k} = \omega^u e^{u p^k L}, \qquad b^{-m p^j} = \omega^{-m} e^{-m p^j L}.$$
  Expanding $e^{-y} = 1 - y + (e^{-y} - 1 + y)$ and using $(p-1)\sum_{j=0}^{K_m} p^{-j} = p - p^{-K_m}$ together with $\Phi_o(\omega^{-1}) = 0 \implies P_u(\omega^{-1}) = 0$ yields Sonnet's exact identity (line 198):
  $$Q_k = \omega^u e^{u p^k L}\Bigl[p S_0 - (p-1)L\sum_m c_m \omega^{-m} m(k + d_m(u) + 1) + (p-1)\sum_m c_m \omega^{-m} E_m(K_m)\Bigr].$$
  For $y_j = -m p^j L$ ($v_p(y_j) \ge j+1$) and any odd prime $p \ge 3$, every term $n \ge 2$ of $p^{-j} y_j^n/n!$ has valuation
  $$v_p\bigl(p^{-j} y_j^n/n!\bigr) \ge n(j+1) - j - \frac{n-1}{2} = (n-1)j + \frac{n+1}{2} \ge j + 2,$$
  so $E_m \in p^2\mathbb{Z}_p$ and $E_m - E_m(K_m) \in p^{K_m + 3}\mathbb{Z}_p \subseteq p^{k+3}\mathbb{Z}_p$. Moreover $e^{u p^k L} - 1 \in p^{k+1}\mathbb{Z}_p$ and the bracket lies in $p\mathbb{Z}_p$, so $(e^{u p^k L} - 1)[\text{bracket}] \in p^{k+2}\mathbb{Z}_p$. Thus $Q_k \equiv C_u + k B_u \pmod{p^a}$ holds for all $k \ge \max(0, a-2)$ (in particular $k \ge a$), with $Q_k \equiv 0 \pmod p$ identically and period dividing $p^{a-1}$ (see **F8**).
- **Comparison with Sol's independent $p \mid d$ deduction (`notes/phase37/audits/s0-audit-gf177-181-sol.md`, lines 67–74):**
  Sol sets $w = \omega^{-1}$, $u_m = b^{-m}/w^m = \langle b \rangle^{-m} = e^{-m L}$, and $L_{m,j} = (u_m^{p^j} - 1)/p^j \in p\mathbb{Z}_p$, obtaining
  $$P_{u p^k} = b^{u p^k} \sum_m c_m w^m \Bigl(p + (p-1)\sum_{j=0}^{k+d_m} L_{m,j}\Bigr),$$
  and proves $L_{m,j+1} - L_{m,j} \in p^{j+2}\mathbb{Z}_p$ directly by binomial expansion of $(1 + p^j L_{m,j})^p$ (without invoking $\log_p/\exp_p$). Substituting $L_{m,j} = -m L + p^{-j}(e^{-m p^j L} - 1 + m p^j L)$ recovers Sonnet's line 198 **term for term**. Sol's proof is slightly more elementary (purely algebraic in $\mathbb{Z}_p$) while Sonnet's proof additionally computes the exact $p$-adic limit $\lim_{j\to\infty} L_{m,j} = -m L$ and gives the explicit affine closed form $(C_u, B_u)$. Both independently resolve the Phase 36 $p \mid d$ resonant-atom gap and agree completely.

### 4. Track K1: Weighted Cauchy–Schwarz Block Translation Bound

- **Theorem K1.1:** Verified every inequality from scratch:
  1. For $0 \le j < M$ and $W = M + K$, canonical expansion gives $0 \le e_j = T^{n+j} z - T^j g(n) < b^{-(W-j)} \le b^{-(K+1)} = \varepsilon/b < \varepsilon$.
  2. The sandwich $|I^{-\varepsilon}| + F_{g(n), I^{-\varepsilon}}(u_n) \le A_n(I) \le |I^{+\varepsilon}| + F_{g(n), I^{+\varepsilon}}(u_n)$ holds for all arcs $I$ (including $|I| \le 2\varepsilon$ and $|I|+2\varepsilon \ge 1$).
  3. Prefix-to-block averaging error is $\le (M-1)/(2N) < M/N$ (for all $M, N \ge 1$).
  4. Bad starts $\beta_n \notin G$ contribute at most $\pi(G^c)$ on both upper and lower sides, cleanly removing the factor $M$ from Phase 36 I2.1's $M B/N$.
  5. Per-representative Cauchy–Schwarz on $A_g = \{n < N : \beta_n = g\}$ gives
     $$\frac{1}{N} \sum_{n \in A_g} |F_{g, J}(u_n)| \le \sqrt{\pi(g)} \sqrt{\frac{1}{N} \sum_{n \in A_g} F_{g, J}(u_n)^2} \le \sqrt{\pi(g)} \sqrt{\frac{1}{N} \sum_{n < N} F_{g, J}(u_n)^2},$$
     with no subtle gap (nonnegativity of $F^2$ justifies extending $A_g$ to $[0, N)$).
  6. Translation invariance of Haar measure gives $\int F_{g,J}^2 = \int F_{0,J}^2 \le C_b/M$ with $C_b = 1/4 + 4/(b-1)$, circular variation satisfies $V_{\mathbb{T}}(F_{g,J}^2) \le 2 V_{\mathbb{T}}(F_{g,J}) \le 4(b^M - 1)/((b-1)M) < 4 b^M/((b-1)M)$, and Koksma's inequality yields the stated bound.
- **Corollary K1.2 & Proposition K1.3:**
  - In K1.2(a), $G = \{0^W\}$ has $\sum \sqrt{\pi} \le 1$ and each nonzero digit position spoils at most $W$ starts, so $\pi(G^c) \le W \omega(N+W)/N = O((\log N)\omega(2N)/N)$, yielding $O((\log N)^{-\min(1/2, \eta)})$ on **prefixes** when $\omega(X) = O(X/(\log X)^{1+\eta})$ ($\eta > 0$). For the example with nonzero digit windows of length $\lfloor \sqrt{e} \rfloor$ at $e_i = i^3$, $\omega(X) \asymp \sum_{i \le X^{1/3}} i^{3/2} \asymp X^{5/6}$ is exact. As noted in **F11**, this does *not* hold on arbitrary moving observation windows without a local sparsity hypothesis.
  - K1.2(b) genuinely recovers Phase 36 I2.2 (with $R = \lceil (\gamma + \kappa + 2)\log_b N\rceil + O(1)$ so $|\tau_n| < 1/(d b^W)$, actually improving the exceptional term by dropping $M$), provided $G$ includes both lifts of every $b$-adic point in $\Gamma$ (see **F11**).
  - K1.2(c) heavy-tailed example ($\pi_j \propto j^{-2}$ on $M^2$ blocks $\implies \sum \sqrt{\pi} \asymp \log M = o(\sqrt{M})$) and Proposition K1.3 ($\sum_{g\in G} \sqrt{\pi(g)} \ge \pi(G)/\sqrt{\pi_{\max}}$, so $\pi_{\max} \le C/M$ prevents decay regardless of $G$) are completely rigorous.

### 5. Track K2 (Exact Floor Profile) and Track K3 (Carry Hierarchy Convergence)

- **Theorem K2.1:** Completely verified for $x = U + r_L$: $b^\ell \mu_\zeta[w] = (1-\zeta) + \zeta b^\ell \nu_\ell[w]$ equals $1$ for $\ell \le L$ and has minimum $1-\zeta$ for $\ell > L$ (since $K = b^L < b^\ell$ forces an absent $\ell$-word), so $a_\ell(x) = 1$ ($\ell \le L$) and $a_\ell(x) = \alpha$ ($\ell > L$). This proves sharpness of Phase 36 I3.3's threshold $b^\ell > K$ ($a_L = 1 \neq \alpha$ at $b^L = K$, stabilizing at $\ell = L+1$). See **F4** for the overstatement in Consequence (ii).
- **Lemma K3.1:** All three parts verified from first principles:
  - (i) $\lfloor x + s \rfloor - \lfloor x \rfloor \le \lceil s \rceil$ and $\lceil \lceil c/b^t \rceil / b \rceil = \lceil c/b^{t+1} \rceil$ give $0 \le G_{j+w-t} \le \lceil c_{j+w}/b^t \rceil$ by downward induction.
  - (ii) $G_j^{(w)} \ge 1 \implies G_{j+i} \ge 1$ for all $0 \le i \le w$; for $1 \le i \le w - \lceil \log_b c_{j+w}\rceil$, part (i) forces $G_{j+i} = 1$, so $\lfloor (a_i+1)/b\rfloor > \lfloor a_i/b\rfloor$ forces $d_{j+i}^0 = b-1$.
  - (iii) Exact telescoping sum of $R_i + c_i = d_i + b c_{i-1}$.
- **Theorem K3.2 & Proposition K3.3:** Once Hypothesis (F) is repaired with $c_N/N \to 0$ (**F1**) and the uncapped-window / LP wording is tightened (**F5**), the geometric convergence proof using `NormalityChecker.CarryClosure.carry_window_overflow` (GF-180) is completely sound. Proposition K3.3's seam mechanism is mathematically right; see **F12** for upgrading the finite-$\ell$ block to a single infinite counterexample.

### 6. Track I3 (Irrational/Equal Pairs) and Track I4.1–I4.2 (Evidence & Scope Audit)

- **Lemma I3.1:** Completely rigorous norm-divisibility proof in $\mathbb{Q}(\zeta_o)$ (once $k_* > D_1$, $\mathcal{E}_0 \cap \mathcal{E}_1 = \emptyset$ is automatic).
- **Theorem I3.2:**
  - *(a)* Combinatorial resonance criterion $\operatorname{frac}(\log_p n) \in \Psi^{(i)}$ holds on $W_i$; the H1 tail / atomic-cluster assertion requires shrinking $W_i$ to $[p^{k_0+k_*(i)+1} S_i, S_{i+1}/(3p)]$ and enforcing $p$-independence (**F3**).
  - *(b)* Measurable rigidity ($0 < |R| < p-1 \implies 0 < \alpha < \beta < 1$ and $\theta(\beta) \le p\theta(\alpha)$) is completely rigorous.
  - *(c)* Realizability of every real pair with $\theta(\beta) < p\theta(\alpha)$ by a limiting frozen resonance-density curve is valid once endpoints are rounded outward to multiples of $p o$ at scale $S_j = p^{r_j}$ (**F9**).
  - *(d) and I3.3:* **No unproved claims.** The transition-window obstruction (TW), aggregated-cancellation obstruction (AG), and falsity of the per-cell short-segment estimate ($z=1, b^T < p^t$) are stated cleanly; irrational finite-state dimension pairs are accurately labeled **Conditional** and equal pairs in $(0,1)$ are accurately labeled **Open**.
- **Track I4.1 (prime powers $c = p^a$):** Accurately labeled as inheriting Phase 36 H1's unformalized paper reduction. The Teichmüller congruence $b^{c^j} w \equiv 1 \pmod{c^j}$, orbit bound via `stoneham_orbit_small` at modulus $p^{a(k+E)}$, odds inequality $\theta(\beta) \le c\theta(\alpha)$, and Staircase/Path equation $(c-1)Q_j = cQ$ all check out, as does the $c = 9$ equality example $(5/8, 15/16)$.
- **Track I4.2 (two primes):** **No unproved claims.** Every $p$-cell $[u p^k, (u+1)p^k)$ intersects at most $2(q-1)S_q$ cells of prime $q$, so RN and NR decompose into boundedly many subintervals per cell on which K2 gives Haar; $\mu_{NN}$ is automatically shift-invariant whenever $\zeta_{NN} > 0$; class densities converge uniformly to continuous integrals $F_*(\theta_1, \theta_2) = \int_0^\infty 1_*(\theta_1 - u/\ln p, \theta_2 - u/\ln q) e^{-u}\,du$ evaluated along the dense trajectory $(\log_p N, \log_q N)\bmod 1 \in \mathbb{T}^2$, yielding the rigorous continuous bracket $\min \ell \le \dim_{\mathrm{FS}} \le \min u$ and $\max \ell \le \mathrm{Dim}_{\mathrm{FS}} \le \max u$. The exact pair and composite moduli are accurately labeled **Open**.

### 7. Script Execution and Code Audit (`scripts/phase37_cyclotomic_transfer_sonnet.py`)

Executed `python -B scripts/phase37_cyclotomic_transfer_sonnet.py`: **exit code 0**, all 9 sections (`C1`–`C9`) passed (`All requested checks passed.`).

Key audit observations on the script:
- All exact checks use Python arbitrary-precision integers and `fractions.Fraction`; finite measurements (`C2`, `C3`, `C7`, `C9`) are explicitly labeled and separated from exact certificates.
- No disabled assertions (`or True` etc.) were found.
- Minor code/prose discrepancies identified: `C1` line 150 overstates the converse for plain de Bruijn cycles (**F6**); `C8` lines 353–357 compute `Em[m]` to ~14 $p$-adic digits rather than 30 (still exact for $a \le 3$, **F8**); `C2` $\ell=2$ error `0.023148...` exceeds the `0.023` figure in note line 68 (**F13**). All numerical tables in `C3`, `C4`, `C5`, `C6`, `C7`, `C8` (including verified `U/9` slopes `(6, 3, 6)`), and `C9` match the note.

---

*End of R4 independent adversarial review. Cross-provider AI review is not independent human peer review.*
