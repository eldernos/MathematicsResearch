# Phase 27 Track D — Independent Adversarial Cross-Provider Review

**Review date:** 28 November 2026
**Reviewer:** Claude Opus 5.5 (Anthropic). The track was written by Gemini 4, so this is a cross-provider review.
**Worktree:** `C:\Users\chaos\.t3\worktrees\MathematicsResearch\research-phase-20-gener-b08235755636abff`, branch `research/phase-27-expansion-architecture`. Python ran directly on Windows (no WSL). This report is the only file written in the repository. Nothing was committed. The two audit scripts described in §3 were kept in the session scratchpad, outside the repository.

**Audited targets (read-only):**
- [`notes/phase27/algebraic-quadratic-representations.md`](../algebraic-quadratic-representations.md) (703 lines, §§0–11).
- [`scripts/phase27_algebraic_quadratic.py`](../../../scripts/phase27_algebraic_quadratic.py) (1,617 lines).
- Cross-checked repository inputs: `GF-03`, `GF-04`, `GF-05`, `GF-16`, `GF-28`, `GF-40`, `GF-44`, `GF-47`, `GF-50` ([`docs/registry/GF.toml`](../../../docs/registry/GF.toml)); `CC-04`, `CC-07`, `CC-50` ([`docs/registry/CC.toml`](../../../docs/registry/CC.toml)); GF-44 Theorem 1.2 ([`notes/phase25/digit-complexity-and-lp-witnesses.md`](../../phase25/digit-complexity-and-lp-witnesses.md) l. 78–108); GF-47 Lemma 4.1 ([`notes/phase25/classical-constants-frontier.md`](../../phase25/classical-constants-frontier.md) l. 366–380); GF-40 Theorem 2.2 ([`notes/phase24/classical-constants-and-joint-numerators.md`](../../phase24/classical-constants-and-joint-numerators.md) l. 365–389); `BC-01`…`BC-07`, `BC-45`, `BF-21`, `BF-22` (benchmark TOMLs at `HEAD` and in the working tree); Lean declarations `normal_mul_nat_iff`, `normal_add_rat_iff` (`FourierTest.lean`), `normal_mul_int_iff` (`RationalWeights.lean`), `normal_of_dilated_fourier` (`Dilation.lean`), `NafGeometricTransfer.abs_nafLow_div_lt`.

> **Cross-model review is not independent human peer review.** An AI model (Claude Opus 5.5) wrote this review of a note and script that another AI model (Gemini 4) drafted. It does not replace refereeing by an independent human specialist. It authorizes no benchmark status change and no registry change.

---

## 1. Verdict: **`REPAIR REQUIRED`** (light, local repairs; no theorem is withdrawn)

- **No Critical findings.** All headline conclusions of D1–D6 survive. These are: rational-affine invariance of normality, disjunctivity and $D^- = 0$; the Pell identities and power-of-2 classification; the Fatou–Parseval wall; the closed-form Hankel determinants and Padé–Pell recovery; the two-sided signed-digit sandwich; the asymptotic Kaneko-type constants; the $p$-adic forcing criterion; the remainder-system invariants and universality barrier; the Pell–Ostrowski and universal Ostrowski criteria.
- **Three Major findings** need repair before acceptance:
  - **M1:** a false displayed identity in Theorem 5.1(3).
  - **M2:** an arithmetic error in the explicit-constant proof of Theorem 4.2 for $1/\sqrt3$. The stated bound survives with a one-line fix.
  - **M3:** the headline claim "sharpening Kaneko's constant $1/\sqrt2$ by $\sqrt2$" rests on Kaneko constants that neither the note (`[A/S]`) nor this review could verify against the primary source.
- **The orchestrator's adversarial question on Theorem 1.1(2) is answered in the note's favour:** for every nonzero rational $c$, $D^-(cx; b) = 0 \iff D^-(x; b) = 0$. The suggested scenario, an orbit of $x/3$ staying inside $[0, 1/3)$ along $N_k$, is impossible. §5.1 gives the argument.
- **Script:** exits `0`, and the counts match the note exactly. An independent static AST audit and a dynamic float scan at all 55,126 `check()` calls found **zero** floating-point values (§3).
- After M1–M3 are repaired, I would expect **ACCEPT WITH MINOR POLISH** (the Minor items in §2).

---

## 2. Findings

### Critical

None.

### Major

| ID | Location | Finding | Required repair |
|---|---|---|---|
| **M1** | Thm 5.1(3), note l. 443–446 | **The "exact perturbed doubling map" is false in the $\xi_N > 1/2$ branch.** With $A_{N+1} = 2A_N + 1$ and $E_{N+1} = 4E_N - 4A_N - 1$, the true value is $\xi_{N+1} = \frac{4E_N - 4A_N - 1}{4A_N + 2} = (2\xi_N - 1) - \frac{2\xi_N - 1/2}{2A_N + 1}$. The note writes $(2\xi_N - 1) - \frac{2\xi_N}{2A_N+1}$, which is wrong by exactly $\frac{1}{2(2A_N+1)}$. **Counterexample:** $D = 2$, $N = 1$: $A_1 = 2$, $E_1 = 4$, $\xi_1 = 1$, $A_2 = 5$, $E_2 = 7$, so $\xi_2 = 7/10$, while the note's formula gives $3/5$. I checked exactly over $D \in \{2,3,5,7\}$, $N < 60$: the stated formula fails at **135/135** steps with $d_{N+1} = 1$, and the corrected formula holds at all of them. The script never checks this formula. The downstream consequences (normality $\iff$ u.d. of $\xi_N$, and the $D^+$ criterion) use only $0 < \xi_N - \theta_N < 1/(2A_N)$, so they are unaffected. | Replace the formula with the corrected one, and add an `[exact]` check over the D5 orbits. |
| **M2** | Thm 4.2 proof, note l. 402; statement l. 369 | **The arithmetic behind the explicit $1/\sqrt3$ bound is wrong.** The proof says "$C_0 = 2/\sqrt3 + 1 < 2$, so $C_1 = 3$". But $2/\sqrt3 + 1 \approx 2.155 > 2$. The theorem's own formula $C_0 = \sum_h h\lvert\tilde a_h\rvert(\lvert\alpha\rvert + 1)^{h-1}$ gives $2(1/\sqrt3 + 1) \approx 3.155$, hence $C_1 = 4$, $M = N - 4$, and only $\sigma_1 \ge \frac{-3 + \sqrt{4N - 23}}{2}$. The stated $\frac{-3 + \sqrt{4N-19}}{2}$ **is true** once the sharper estimate $\lvert\alpha^2 - \beta^2\rvert = \lvert\alpha - \beta\rvert\,\lvert\alpha + \beta\rvert < (2/\sqrt3 + 2^{-N})\,2^{-N} < 2 \cdot 2^{-N}$ is used. That gives $C_1 = 3$, and I verified the rest of the chain: $w_\pm(Y_N) \ge \lceil (N-3)/2\rceil - 1$, $w \le \sigma_1 + 1$, $(\sigma_1+1)(\sigma_1+2) \ge N - 5$. The asymptotic $(1 - o(1))\sqrt N$ is unaffected. The script does not check this explicit bound. Its D4 §5 check uses $w_{\rm eff} = \sigma_1 + 3$ against $c(r)(N - 10)$, which the true $\sigma_1 \approx N/3$ satisfies trivially. | Replace the $C_0$ sentence with the $\lvert\alpha + \beta\rvert$ estimate, or weaken the display to $\sqrt{4N - 23}$. |
| **M3** | Thm 4.2 l. 369–370; summary l. 33; §4.1 l. 314; §8 item 4 l. 628; §9 | **The claimed sharpening of Kaneko (2010, 2012) is unverified.** The improvement of the constant from $1/\sqrt2$ to $1$ for $1/\sqrt3$ and $1/\sqrt5$ depends on Kaneko's exact constants and quantity. Is it digit changes $\gamma_2$? Ones? NAF weight? The note lists these as `[A/S]`. This review tried the Cambridge Core DOI `10.1017/S144678871000024X`, the article URL, and the *Uniform Distribution Theory* vol. 7 page: all returned HTTP 404, so neither the constant nor the hypothesis could be confirmed. The heuristic is plausible: $1/\sqrt2$ is what the cruder bound $w_\pm(x^2) \le w^2$ gives, while the note uses $w(w+1)/2$. Still, a priority and improvement claim about a specific published constant needs an `[R]` reading under the repository's rules (`docs/research-objectives.md`, rule 5). | Read Kaneko (2010, 2012) directly (`[R]`), or downgrade the wording everywhere to "compared with the constant $1/\sqrt2$ reported for Kaneko (2010/2012) in secondary sources `[S]`; the comparison is provisional". The $\Omega(\sqrt N)$ bounds themselves need no change. |

### Minor

| ID | Location | Finding | Recommended action |
|---|---|---|---|
| m1 | Thm 2.4(2) "Consequently…", l. 215; §1.3 item 3, l. 102 | The barrier covers only $F$ that is **algebraic over $\mathbb Q(w)$**. "No … regrouping … in $\mathbb Z[[w]]$ … can produce subexponential coefficients" is false without that word. The binary digit series $\sum d_n w^n$ of $\sqrt2 - 1$ is in $\mathbb Z[[w]]$ with bounded coefficients; it is transcendental. §1.3 item 3 also says $R < 1$ "forces … quadratic displaced width". But $\limsup\lvert c_n\rvert^{1/n} > 1$ controls only infinitely many $n$, not a positive proportion. | Insert "algebraic", and drop the displaced-width inference or justify it via the coefficient asymptotics of algebraic series. |
| m2 | Thm 2.4(1), l. 214 | "The unique optimal integer Möbius transform $(a,c) = (1,2)$". $(a,c) = (-1,-2)$ also attains $R_w = 1/2$; it gives $F(-w)$. | Say "unique up to $w \mapsto -w$". |
| m3 | Thm 2.3(2)–(3), l. 197–203 | The dynamic-$k(P)$ trade-off and the three "failure" bullets are complexity accounting for particular representations. For example, "carry-gauge telescoping … is equivalent to running the exact remainder system of §5" is not proved. They sit inside a theorem labelled *Paper proof*. | Move them to a Remark with a heuristic label, or state them as precise propositions. |
| m4 | Thm 6.1(3) l. 524; summary l. 35; §8 item 6 | "**Sharp** at $K_{\min} = 2$" is ambiguous. The sandwich proves that every transition forces $k_{\rm Pell}(2^n) \le 2$. My exact computation shows that transitions with $k_{\rm Pell} = 2$ do occur (232 of the 739 transitions for $1 \le n < 1500$), so $K = 2$ is minimal for *that implication* on that range. Nothing shows the criterion *itself* fails with $K = 1$. Also, $K_{\min} = 2$ (1-based Pell index, Thm 6.1) and $K_{\min}(\sqrt2) = 1$ (0-based Ostrowski index, Thm 6.2) are the same statement, which a reader can easily misread. | Define "sharp" as "smallest cutoff implied by the sandwich", and add one sentence reconciling the two indexings. |
| m5 | Prop 1.2(2), l. 78 | $\Lambda = \sum_{k \ge 1} 2^{-2^k}$ is called `BC-45`. But `BC-45` and `BF-21` are $\sum_{k \ge 0} 2^{-2^k}$, so $\Lambda$ is `BC-45` $- 1/2$. The argument is unaffected, since $K_2$ is closed under dyadic translation. | State the relation. |
| m6 | Table 1.1 l. 95; Prop 1.2(4) l. 80 | "$\Lambda + 1/3$ ($\sim N/2$)" is correct for $\sigma_1$, but $\chi_N(\Lambda + 1/3) \sim N$. Prop 1.2(4) also cites $\sqrt2$ vs $\sqrt2/3$ as evidence of non-invariance of $\sigma_1$. That proves nothing, because no polynomial lower bound for $\sigma_1(\sqrt2;N)$ is known. Only $\Lambda$ vs $\Lambda + 1/3$ is a proof. | Separate the two quantities, and say the $\sqrt2$ comparison is a contrast of *provable bounds*, not of values. |
| m7 | Prop 1.2(3), l. 79 | The translation-kernel claim for $E_2 + 1/3$ is attributed to `GF-05`. `GF-03` states explicitly that $E_b$ "preserves every input's discrepancy". `GF-05`'s Lean provides the general sharp-translation identity. The $E_2/3$ value $D_\infty = 1/2$ matches `GF-04`. | Cite `GF-03` (with `GF-05` for the identity). |
| m8 | §10, l. 655–665 | Bookkeeping in the reproduction section. (i) "~7 s": the run took 2.4 s here. (ii) "all 20+ / all 22 exact functions": the AST audit covers **36** top-level functions. (iii) D4 says "certified all-$N$ Kaneko bounds ($N \le 512$)", but only $N \in \{64,128,256,512\}$ (and $\{64,128,256\}$ for the cubic) are checked, with a weaker inequality than the displayed theorem bound (see M2). (iv) "$>50$-bit" enclosures: the width check exists for Pell-binomial only, not Pell-Catalan. (v) A script comment says $c(2/25) = 2/5$, while the code correctly uses $3/10$. | Correct the text and comment. Optionally add an exact check of the displayed explicit bounds. |
| m9 | §1.4 l. 109–145; summary l. 30; §6.3 l. 577–600 | The note calls the §1.4 Lean snippet "ready-to-compile", but it has not been compiled. The cited lemmas exist with compatible signatures (verified), and the `rw`/`field_simp` pattern mirrors `normal_add_rat_iff`. However, the repository files use the Lean module system (`module` / `public import`, e.g. `FourierTest.lean`), and the snippet's header has not been tested. §6.3 consists of statements without proofs that reference undefined `leastPellIndex`, `turnDistance`, `smallPellFrequency` and `asymptoticDiscrepancy`, and "~180 lines" is an estimate. | Label both as unbuilt specifications, and run `lake build` on `hail` before using "ready-to-compile". |
| m10 | §4.2 flag 1, l. 322; §4.1 l. 313 | Stephan, arXiv:2610.30937, is verified to exist (submitted 22 Oct 2026). The title matches, the abstract claims $\eta < 1/4$, and it claims Lean 4 machine verification. It is an **unrefereed preprint**. | Mark "preprint" wherever it is recommended for `external_sources`. |
| m11 | Thm 5.3 summary row l. 34; Diagnosis l. 485 | "Every congruence, 2-adic, and QR law holds for every binary sequence" overstates Thm 5.3, which proves the specific laws of Thm 5.2(1)–(3). Item 3's "$\tilde E_N \equiv D4^N - \tilde A_N^2 \pmod m$" is a tautology. | Say "the laws of Thm 5.2(1)–(3)". |
| m12 | Thm 3.4(2), l. 296 | "Rational-part denominator" is not well defined when the poles $\alpha$ are algebraic irrationals. The conclusion (finite prime support) is correct. | Rephrase as prime support of denominators in $\mathbb Q(\alpha)$. |

### Nits

- n1 (Thm 4.2, l. 368): "Explicit **sharp** consequences". The constants are explicit, not shown to be sharp. The *inequalities* $w_\pm(x^2) \le w(w+1)/2$ and $w_\pm(x^3) \le (w^3 + 3w^2 - w)/3$ are sharp (generic sparse exponents give equality).
- n2 (Thm 6.2(1), l. 549): `CC-07` is stated with $\le$. The note's strict inequalities are a valid strengthening (irrationality), so "identically" should read "with strict inequalities".
- n3: Notation collisions. $D$ is both the radicand and the denominator of $r$ in Thm 4.2. $\eta$ is both a density and the fundamental unit $\eta_D$. $N$ is the term count in Thm 2.3(1) but the binary precision in "$W_{U,2}(N) = N^2/9$". The last formula is correct only in the precision reading.
- n4 (Thm 3.3(1)): "$[r-1/r]$ diagonal Padé" is the standard Stieltjes-fraction usage, but it is technically subdiagonal.
- n5 (Thm 1.1(1)): Part (1) is essentially already kernel-supported by `normal_mul_int_iff` + `normal_add_rat_iff`. The label "Lean-supported paper proof" would be fair.

---

## 3. Script and zero-float verification (checklist item 1)

- `python -B scripts/phase27_algebraic_quadratic.py` returned **exit code 0** in 2.4 s. Output: D1 `70`, D2 `968` + `53` encl, D3 `472`, D4 `3999`, D5 `27536`, D6 `22027`, AST `1`; **TOTAL 55,126 = 55,073 `[exact]` + 53 `[encl]`**. This matches the note's §10 table and summary exactly.
- **Independent static AST audit** (my own script, stricter than the built-in one). It covered all 36 top-level functions except `run_isolated_finite_measurements`, including nested helpers. It looked for float/complex literals, `/` and `/=`, `**` with negative exponents, `float`/`complex`/`round`/2-argument `pow` calls, any `math.*` call outside {`floor`, `isqrt`, `comb`, `gcd`, `lcm`}, `math.pi`/`e`/`inf`/`nan`/`tau`, local imports, and module-level floats. Result: **none**. The three `kind="encl"` sites (l. 602, 606, 628) all lie in `verify_d2`.
- **Independent dynamic audit.** I imported the module and patched `check` to scan the caller's local variables, recursing into containers, for float/complex values at **every** call. Result: 55,126 calls (D4 includes 24 calls from the nested `exact_prefix_bits_of_quad`), **zero float hits**, and every condition was a `bool`. The 53 `[encl]` checks were confirmed mathematically valid: the tail bounds use $\binom{2n+2}{n+1}/\binom{2n}{n} < 4$ and $C_n/C_{n-1} < 4$, and the alternating bracketing uses monotone term ratios.
- **Floats appear only in `run_isolated_finite_measurements`**, which runs after all checks. Its output is labelled `[finite]`, and the note keeps those numbers separate from every proof. ✓

---

## 4. Theorem-by-theorem verification log

### D1 (Thm 1.1, Prop 1.2) — correct (m5–m7 aside)

- **Thm 1.1(1)–(2).** Weyl's criterion holds along any subsequence, because $\mu_{N_j} \to \lambda$ iff every nonzero Fourier coefficient tends to 0. In Step A (converse), the shift error is $O(t_{\max}/N_j) \to 0$ and $b^u - b^v = wM$ with $w \ne 0$. Van der Corput/Bessel then gives $\limsup\lvert S_{N_j}(h;z)\rvert \le K^{-1/2}$. This argument is valid along an **arbitrary** subsequence (§5.1). Step B: $q\cdot cx = px$, $s\,y \equiv scx \pmod 1$ at every $b^n$. ✓ The negative-$c$ sign is handled by $S(h; -kz) = \overline{S(h;kz)}$. ✓
- **Thm 1.1(3).** $K(kz) = \mu_k(K(z))$ by continuity and compactness. $\mu_k^{-1}\mu_k(K) = \bigcup_j (K + j/\lvert k\rvert)$. Baire's theorem gives nonempty interior, and $T_b^m(I) = \mathbb T$. ✓ Dense orbit $\iff$ disjunctive (cylinder argument). ✓
- **Prop 1.2(1).** Orbits and values were recomputed by hand: $10/21 = 0.\overline{011110}_2$, orbit $\{5,10,13,17,19,20\}/21$, $f_1 = 2/3$; $1/7 + 4/21 = 1/3$. $D_\infty$ values are script-certified. ✓
- **Prop 1.2(2).** Adding $2^{-2^k}$ to $0.\overline{01}_2$ flips the bit pair at positions $2^k - 1, 2^k$, with no carry collisions. $3\Lambda$ has bit pairs "11", so $3\Lambda \in K_2$. The limit measure of $1/3 + \Lambda$ is $\frac12(\delta_{1/3} + \delta_{2/3})$ with one-sided perturbations, giving $D_\infty = 2/3$. ✓ The script's floor exactness at $N = 1024$ was checked (tail $< 2^{-1024}$). ✓
- **Prop 1.2(3).** Consistent with `GF-03` ($E_b \in K_b$, translation-preserving) and `GF-04` ($D_N(E_2/3; 2) \to 1/2$). ✓

### D2 (Thms 2.1–2.4, Prop 2.2) — correct (m1–m3 aside)

- **Thm 2.1.** $\binom{-1/2}{n} = (-1)^n 4^{-n}\binom{2n}{n}$ and $\binom{1/2}{n} = (-1)^{n-1} 2\cdot 4^{-n} C_{n-1}$; signs $(-\varepsilon)^n$ and $\varepsilon^n$ are correct. All nine displayed examples were re-derived: bases $8, 32, 200, 1152, 12, 192, 20, 320$; $\sqrt3 = 2 - \sum C_{n-1}2^{-(4n-2)}$; $\sqrt5 = 2 + \sum(-1)^{n-1}C_{n-1}2^{-(4n-2)}$; $\varphi = 3/2 + \sum(-1)^{n-1}C_{n-1}2^{-(4n-1)}$. ✓
- **Prop 2.2.** Every case was checked. For $D = 2$: $p^2 \equiv -1 \pmod 8$ is impossible, and $\gcd(p-1, p+1) = 2$ forces $(3,2)$. For Catalan: parity rules out $D = 2$; for $D = 3$, mod 3, the coprime-factor split gives either $y^2 \equiv -1 \pmod 4$ or $y = 3$, $j = 3$, $7 \ne 3x^2$; for $D = 5$, $(2+\sqrt5)$ is the fundamental $\pm1$ unit of $\mathbb Z[\sqrt5]$, $p_{k+2} = 4p_{k+1} + p_k$, and $p_k \bmod 4 = 2,1,2,1,\ldots$. ✓
- **Thm 2.3(1).** $\rho_k \in (0, 2/3]$ (maximum at $B = 8$) and $\rho_k \sim \log 2/(k\log\eta)$. $v_{B}(m) \le v_2(m)/v_2(B)$ holds for composite $B$, and the quadratic width $\frac{\rho_k}{2}N^2$ follows (in bits, $N^2 = P^2/(\log_2 B_k)^2$). ✓ The minimum $P^{2/3}$ at $\theta = 2/3$ is correct arithmetic (m3 concerns the label).
- **Thm 2.4(1).** $1 + 4z = (1 - (c - 4a)w)/(1 - cw)$; $\max(\lvert c\rvert, \lvert c - 4a\rvert) \ge 2\lvert a\rvert$; the Euler case gives $R = 1/3$; the balanced case gives $(1-2w)(1-4w^2)^{-1/2}$. ✓ (m2)
- **Thm 2.4(2) Fatou–Parseval: correct and complete.** The monic transform $G = A_d F$ is valid in $\mathbb Z[[w]]$, the relation holds on the disc by the identity theorem, and the Cauchy root bound applies. Parseval with monotone convergence gives $\sum g_n^2 < \infty$, so $g_n \in \mathbb Z$ is eventually 0 and $F$ is rational. The case $R = 1$ is covered ($G$ is analytic on the open disc). ✓

### D3 (Thms 3.1–3.4) — correct (m12 aside)

- **Thm 3.1.** Wallis/Beta moments are correct. The recurrence $T_{M+1} = \lambda^{-1}(T_M - m_M)$ and the bracket $1 < (1 - t/2)^{-1} < 2$ give the Loewner sandwich. ✓
- **Thm 3.2.** Recomputed from orthogonal-polynomial norms. Arcsine: $h_k = \frac12\cdot 4^{-(2k-1)} = 2^{-(4k-1)}$, so $\det H_r = 2^{-(2r-1)(r-1)}$. Measure $t\,d\mu = \frac{1}{2\pi}\sqrt{(1+x)/(1-x)}\,dx$ with Chebyshev $V_k$ (weight $(1+x)^{1/2}(1-x)^{-1/2}$, leading coefficient $2^k$, norm $\pi$): $\tilde h_k = 2^{-(4k+1)}$, so $\det H_r^{(1)} = 2^{-r(2r-1)}$. Catalan: $\frac{8}{\pi}\sqrt{t(1-t)}\,dt = \frac2\pi\sqrt{1-x^2}\,dx$ (checked at $n = 0, 1$: $1$, $1/2$), $h_k = 2^{-4k}$, and $\det(C_{i+j+1}) = 1$. ✓ $\mathrm{den}(m_n) = 2^{2n - s_2(n)}$ by Kummer. ✓
- **Thm 3.3.** $zS(z) = \sqrt{z/(z-1)}$ with the correct branch for both signs of $\varepsilon$. $2z - 1 = -\varepsilon(p_1^2 + Dq_1^2)$. $u^{-1} = \bar\eta^2$ because $\varepsilon_1^2 = 1$. Parity of $T_r$ and $U_{r-1}$ gives the factor $-\varepsilon$, which cancels exactly to give $Dq_{2r}/p_{2r}$. The remainder $\sqrt2(3 - 2\sqrt2)^r$ is correct. ✓
- **Thm 3.4.** $\ln 2 = \int_0^1 dt/(2-t)$ and $\mathrm{num}(\det H_r) = 1$ are correct. The `GF-50` contrast is consistent with the registry. ✓

### D4 (Thms 4.1–4.3, audit) — correct except M2, M3

- **GF-44 Theorem 1.2(2), the key input,** was confirmed in the GF-44 note: $K_{I_2} - 1 \le \sigma_1 \le K_{I_2}$ for **every real** $x$, with $I_2 = [1/3, 2/3)$. The note cites it correctly. GF-44 Thm 2.3 gives the lower half of the sandwich. ✓
- **Thm 4.1 upper bound** was re-derived line by line. $S \subseteq [0, N-2]$, $\lvert S\rvert \ge \sigma_1 - 1$, and the pairs $\{n, n+1\}$ are disjoint because $t \in I_2 \Rightarrow \{2t\} \notin I_2$. All six gap lengths were checked ($<1/2$, $<1/2$, $\le 1/3$; $<1/3$, $\le 1/2$, $\le 1/2$), along with the three interval-length cases and the half-open conventions. ✓ **Extra exact tests:** 968 instances covering $\sqrt2$, $\sqrt2/3$, $1/\sqrt3$ and $1/\sqrt5$ prefixes ($N \le 59$ and $N \in \{100, 200, 400\}$, at $2^{-80}$ precision with a rigorous $2\varepsilon$ discrepancy margin), plus all dyadic $a/q$ ($q \le 64$, where the orbit hits 0) at $N \le 13$. **Zero violations.** The algebraic corollary is correct given GF-47 Lemma 4.1: $\frac13(\chi_N - 1) \le \sigma_N(\alpha) \le \chi_N$ for every irrational $\alpha$ (verified in the GF-47 note).
- **Thm 4.2** (apart from M2) was checked step by step:
  - $\lvert 2^N\alpha - x'_N\rvert < 1$ strictly, by irrationality, and $w \le k + w_\pm(A_0)$ because the supports are disjoint and NAF is minimal.
  - The mean-value bound and $C_1$ are correct as general statements.
  - The NAF tail bound $\lvert\tau_M\rvert < \frac23 2^{-M}$ is `abs_nafLow_div_lt` with $l = 0$.
  - $\frac14 + \frac23 = \frac{11}{12} < 1$, so the residual is in $(-1,1)$ and has an admissible signed tail.
  - $\sigma_1(r; M) \ge K_{I_2}(r;M) - 1 = c(r)N - O_\alpha(1)$.
  - NAF weight is subadditive, submultiplicative and shift-invariant.
  - Squaring: $w + \binom w2 = w(w+1)/2$ terms. Cubing: $w\cdot 1 + w(w-1)\cdot w_\pm(3) + \binom w3 \cdot w_\pm(6) = (w^3 + 3w^2 - w)/3$, with $w_\pm(3) = w_\pm(6) = 2$.
  - The $c(r)$ values were re-derived by hand: $c(1/3) = 1/2$ (orbit $\{1/3, 2/3\}$), $c(1/5) = 1/2$ ($2/5, 3/5 \in I_2$), $c(2/9) = 1/3$ ($4/9, 5/9$), $c(17/3) = c(2/3) = 1/2$. The value $c(2/289) = 23/68$ is script-certified.
  - $3\alpha^2 - 2\alpha = 17/3$ for $\alpha = \sqrt2 + 1/3$.
  - Resulting constants: $1$, $1$, $\sqrt{2/3}$, $\sqrt{23/34}$, $1/\sqrt2$, $(3/2)^{1/3}$, and $(c/w_\pm(\tilde a_d))^{1/d}$ in general. **All correct.** The proof of $c(r) > 0$ is correct, including the boundary point $2/3 \mapsto 1/3$.
- **Thm 4.3.** All three implications are correct. $(2)\Rightarrow(1)$: $Q(\alpha) = -A_0/p$. $(1)\Rightarrow(3)$: Galois embedding plus the ultrametric bound. $(3)\Rightarrow(2)$: $P = A_0\prod(1 - X/\beta_j)$ with $A_0 \ne 0$ by irreducibility; primitivity forces $v_p(A_0) = 0$. A leading coefficient $2^k$ excludes every odd $p$. ✓
- **§4.2 audit flags** were verified against the TOMLs at `HEAD` and in the working tree; the relevant entries are identical in both. `BC-01`…`BC-07` cite only BBCP (2004) and Adamczewski–Bugeaud (2007), and `BF-22` cites those plus Borel. `BC-03`, `BC-05`, `BC-06` and `BC-07` have `barrier_status = "no_barrier_recorded"` and `registry_ids = []`. `GF-40` Thm 2.2(2) covers every nonsquare $D$, hence $\sqrt5$. ✓ Track D made no TOML edits to these entries.

### D5 (Thms 5.1–5.3) — correct except M1

- **5.1(1)–(2).** The bounds $1 \le E_N \le 2A_N$, the integrality-sharpened bit rule $4A_N + 1 < 4E_N \iff E_N > A_N$, the recurrence, and the $k$-step identity are all correct. ✓
- **5.1(3).** $E_N = \theta_N(2A_N + \theta_N)$; the threshold equivalence and the $D^+$ criterion are correct. The criterion is robust to the open-versus-closed endpoint choice, because visits to $\{\lVert t\rVert \ge \varepsilon\}$ propagate to $[1/4,3/4]$ within $O(\log 1/\varepsilon)$ steps. **The perturbed doubling formula is wrong (M1).**
- **5.2.** Checked: $A_N$ odd $\Rightarrow E_N \equiv 7 \pmod 8$ ($N \ge 2$); $v_2(E_N) = 2z_N$ via $E_N = 4E_{N-1}$; the QR laws for $D = 2, 3, 5$; the parity of the number of factors $p \equiv 7 \pmod 8$; the ramified $v_p = 1$; $E_N \ne 1$. Ramanujan–Nagell solutions $m \in \{3,4,5,7,15\}$, odd $m \to N \in \{1,2,3,7\}$, with $N = 1$ excluded ($A_1 = 2 \ne 1$); $A_2, A_3, A_7 = 5, 11, 181$. Ridout gives $\lVert 2^N\sqrt D\rVert \gg 2^{-\varepsilon N}$, which is correctly scoped as *External input*. ✓
- **5.3.** The laws use only $\tilde E_N = D4^N - \tilde A_N^2$ and the recurrence. The signed odd part is $\equiv 7 \pmod 8$, and $\tilde E_N \ne 0$ automatically ($D$ nonsquare). ✓ (m11)

### D6 (Thms 6.1–6.2) — correct (m4 aside)

- **6.1.** Checked: $H_{j-1} - P_j\sqrt2 = \bar\delta^j$; $\delta^{-2} + 2\delta^{-1} = 1$; $S \in ((c_k - 1) + \delta^{-1},\ c_k + \delta^{-1})$, using $c_{k+1} \le 1$; strictness from finiteness; the $k = 1$ wrap-around (exact computation finds 256 wrap cases for $M < 3000$, all handled by the argument); the floor sign $(-1)^k$; $H_{j-1}$ odd; the parity readout; transition $\Rightarrow k \le 2$ via $\log_\delta 4 \approx 1.573$; the converse via the $m$-step doubling propagation with density loss $1/(m+1)$. ✓
- **6.2.** Checked: $\theta_{m+1} = a_{m+1}\theta_m + \theta_{m-1}$ (with $\theta_{-1} = -1$); both telescoping identities; the legal-digit bound $c_{k+2} \le a_{k+2} - 1$; the lower bound $\lvert\theta_{k+1}\rvert$; both upper bounds ($k \ge 1$ and $k = 0$); all three wrap-around cases, including $\lvert\theta_1\rvert < 1/2$ for $a_1 = 1$ and $a_1 \ge 2$; the floor formula. The `CC-07` specialization is correct: $q_j = F_{j+1}$, $\lvert\theta_j\rvert = \varphi^{-(j+1)}$, $k_{\rm Zeck} = k + 1$. $K_{\min}$ was recomputed by hand: $\sqrt2 \to 1$ ($\lvert\theta_0\rvert = 0.414$, $\lvert\theta_1\rvert = 0.172$), $\sqrt3 \to 2$ ($\lvert\theta_1\rvert = 0.268$, $\lvert\theta_2\rvert = 0.196$), $\sqrt5 \to 0$ ($\lvert\theta_0\rvert = 0.236$), $\varphi \to 2$. ✓ Floquet scaling holds because $\{\sqrt D\}$ has a purely periodic expansion.
- **6.2(3), base $b$.** A probability measure on $\mathbb T$ has interval discrepancy 1 iff it is a Dirac mass. This holds with non-wrapping half-open intervals on $[0,1)$, using the complementary-interval case for $c = 0$. $T_b$-invariance forces $c \in \{j/(b-1)\}$, and $b^n\cdot j/(b-1) \equiv j/(b-1)$, so $\lVert b^n(\alpha - c)\rVert = \mathrm{dist}(b^n\alpha, c)$. **The edge case where $b^n\alpha$ is near $j/(b-1)$ is harmless:** $\alpha - c$ is irrational, so the sandwich applies with $\lVert\cdot\rVert > 0$, and the equivalence with "$\mathrm{dist} \ge \varepsilon$ on positive lower density" is direct (no propagation step needed). ✓

---

## 5. Answers to the orchestrator's specific adversarial questions

### 5.1 Does $D^-(x; b) = 0$ imply $D^-(x/q; b) = 0$ (and $D^-(cx; b) = 0$ for every nonzero rational $c$)?

**Yes.** Let $y = x/q$ and suppose $D_{N_j}(x;b) \to 0$. Let $\nu$ be any weak limit of the empirical measures of $(\{b^n y\})_{n < N_j}$ along a further subsequence. Then:

- (i) $\nu$ is $T_b$-invariant, since the empirical measures are asymptotically invariant;
- (ii) $(\times q)_*\nu = \lambda$, so $\hat\nu(qh') = 0$ for all $h' \ne 0$.

Fix $h \ne 0$ and $K$ exponents $u$ with a common residue $b^u \bmod q$; these exist by pigeonhole, whether or not $\gcd(b,q) = 1$. The functions $g_u(t) = e(hb^u t)$ satisfy $\langle g_u, g_v\rangle_\nu = \hat\nu(h(b^u - b^v)) = 0$ for $u \ne v$, since $q \mid b^u - b^v \ne 0$. So they are orthonormal in $L^2(\nu)$. They also satisfy $\langle g_u, 1\rangle = \hat\nu(hb^u) = \hat\nu(h)$ by invariance. Bessel's inequality gives $K\lvert\hat\nu(h)\rvert^2 \le 1$. Letting $K \to \infty$ gives $\hat\nu(h) = 0$, so $\nu = \lambda$. Hence $D_{N_j}(y;b) \to 0$. This is exactly the measure-level form of the note's Step A, which works along any subsequence.

The proposed counterexample, an orbit of $x/3$ staying inside $[0,1/3)$ along $N_k$, would force $\nu$ to be supported in $[0,1/3]$. A $T_2$-invariant measure supported there is $\delta_0$ (every point of $(0,1/3]$ eventually leaves under doubling). But $(\times 3)_*\delta_0 = \delta_0 \ne \lambda$, a contradiction. So the scenario cannot occur. A sign $c < 0$ only conjugates the Weyl sums, and the translation $a = r/s$ is absorbed exactly (Step B).

### 5.2 Is Theorem 4.2 flawless?

**Not quite. The mathematics of the asymptotic constants is correct, but there is one arithmetic flaw.** The carry, NAF-multiplication and signed-weight inequalities are all correct (§4, D4). So are the constants $1$, $1$, $\sqrt{23/34}$, $\sqrt{2/3}$, $1/\sqrt2$ and $(3/2)^{1/3}$, given `GF-44` Thm 1.2(2), which is itself a repository paper proof. The one flaw: the constant $C_0$ in the explicit $1/\sqrt3$ display is mis-computed (M2). The display is still true with a sharper one-line estimate. Separately, the comparison "sharpening Kaneko by $\sqrt2$" cannot be confirmed without reading Kaneko (M3).

### 5.3 $K_{\min} = 2$ or $1$?

**Both: the two values are the same statement in different indexings.** $K_{\min} = 2$ in the 1-based Pell index $k_{\rm Pell}$ (Thm 6.1) is the same as $K_{\min}(\sqrt2) = 1$ in the 0-based Ostrowski index $k_{\{\alpha\}} = k_{\rm Pell} - 1$ (Thm 6.2). Transitions with $k_{\rm Pell} = 2$ occur, so the cutoff cannot be lowered for the implication "transition $\Rightarrow$ small index". Whether the *criterion* already holds with $K_{\rm Pell} = 1$ is not addressed (m4).

---

## 6. Literature check (checklist item 5)

| Source | Result of direct check | Status of the note's claim |
|---|---|---|
| Vandehey, arXiv:1711.01722 | The abstract states ones $\ge \sqrt{2N}(1+o(1))$ and "around $2\sqrt N/\sqrt{2\sqrt2 - 1}$ infinitely often" | ✓ matches §4.1 (Hamming weight only) |
| Stephan, arXiv:2610.30937 | Exists (22 Oct 2026); title matches; abstract: unbounded for every $\eta < 1/4$, extending Bugeaud–Evertse's $1/11$; claims Lean 4 verification | ✓ as `[A]`; note it is an unrefereed preprint (m10) |
| Bugeaud–Evertse, arXiv:0709.1560 | Metadata confirms *Acta Arith.* 133 (2008) 221–250. The abstract gives no explicit exponents, but the repository's phase 17 audit (`notes/phase17/classical-approximants.md` l. 255) records Thm 3.1, $\mathrm{nbdc} \ge c(\log n)^{3/2}/(\log\log n)^{1/2}$, as **confirmed**. Stephan's abstract corroborates the $1/11$ attribution | ✓ |
| BBCP (2004), Numdam | The abstract confirms $\#(\lvert y\rvert, N) > CN^{1/D}$ with $C$ depending on $y$. The explicit $(2A_D)^{-1/D}$ could not be read (PDF text not extractable) | Explicit constant unverified; keep `[S]` |
| Kaneko (2010) *J. Aust. Math. Soc.* 89; (2012) *UDT* 7(2) | DOI and article pages returned 404 | **Unverified (M3)** |
| Kaneko (2015–2022), Wall (1949), Fatou (1906), Ostrowski (1922), Nagell (1948), Ridout (1957), Reitwiesner (1960) | Not re-fetched. The mathematical content used (Nagell's five solutions, Ridout's restricted-denominator Roth, Wall's affine invariance, Ostrowski numeration) matches the standard statements | ✓ as used |

---

## 7. Repairs required for acceptance

1. **M1:** Correct the Thm 5.1(3) branch to $\xi_{N+1} = (2\xi_N - 1) - \frac{2\xi_N - 1/2}{2A_N + 1}$, and add an `[exact]` assertion over the D5 orbits.
2. **M2:** Replace "$C_0 = 2/\sqrt3 + 1 < 2$" with the $\lvert\alpha + \beta\rvert < 2/\sqrt3 + 2^{-N}$ estimate (or weaken to $\sqrt{4N - 23}$). Optionally add an exact check of the displayed explicit bound.
3. **M3:** Obtain an `[R]` reading of Kaneko (2010, 2012), or reword every "sharpening Kaneko" claim (Thm 4.2, summary row D4, §4.2 flag 3, §8 item 4, §9) as provisional, `[S]`-based comparisons.

The Minor items m1–m12 and nits n1–n5 are recommended polish. None of them affects a stated conclusion.

*Reminder:* this review is an AI cross-model review, **not independent human peer review**. It changes no benchmark status and no registry entry.

---

## Post-Repair Verification

**Date:** 28 November 2026. **Reviewer:** Claude Opus 5.5 (Anthropic), the same reviewer as above. **Scope:** the repaired [`notes/phase27/algebraic-quadratic-representations.md`](../algebraic-quadratic-representations.md) (729 lines) and [`scripts/phase27_algebraic_quadratic.py`](../../../scripts/phase27_algebraic_quadratic.py) (1,670 lines). Python ran directly on Windows (no WSL). This section was appended; every byte above the `---` that precedes it is unchanged from the original review (32,124 bytes, SHA-256 `da141016…30768`, confirmed against a pre-append copy). No other repository file was touched. Nothing was committed. The audit script used below lives in the session scratchpad.

> **Cross-model review is not independent human peer review.** This verification is an AI model (Claude Opus 5.5) checking repairs to text drafted by another AI model. It does not replace refereeing by an independent human specialist. It authorizes no benchmark status change and no registry change.

### PR.1 Verdict: **`ACCEPT`**

0 Critical and 0 Major findings remain. M1, M2 and M3 are resolved. All twelve Minor items (m1–m12) and all five nits (n1–n5) are resolved, apart from two cosmetic leftovers noted under n1 and n3. Neither affects any statement or proof. I found no regressions.

### PR.2 Script run and counts

- `python -B scripts/phase27_algebraic_quadratic.py` returned **exit code 0** in **2.2 s** wall clock. The note's §10 says "~2.1 s", which is consistent.
- Output: D1 `70`; D2 `968` + `70` encl; D3 `472`; D4 `4251`; D5 `29342`; D6 `22028`; AST `1` (**36** audited top-level functions). **TOTAL 57,202 = 57,132 `[exact]` + 70 `[encl]`.** The note's summary table and §10 table match this exactly. (The previous version had 55,126 = 55,073 + 53.)
- **Independent dynamic float audit** (my own scratchpad script). I patched `check` to scan the caller's local variables, recursing into containers, at every call. Result: **57,202 calls, 0 float or complex hits, 0 non-`bool` conditions**. The module imports only `ast`, `Fraction`, `math` and `Path`, and has no function-local imports.
- **Stricter built-in AST audit:** confirmed. `verify_ast_zero_floats` now rejects float and complex literals, `/` and `/=` (`BinOp` and `AugAssign`), `**` with a literal negative exponent, `float`/`complex`/`round` calls, 2-argument `pow`, and any `math.*` attribute outside {`floor`, `isqrt`, `comb`, `gcd`, `lcm`} (this covers `math.pi` and similar constants). It audits module-level statements as well as functions, and it asserts `checked_fns == 36`. One limitation: a static check cannot see variable negative exponents or aliased imports. The dynamic audit above covers that gap.

### PR.3 Major findings

| ID | Status | Evidence |
|---|---|---|
| **M1** | **Resolved** | Thm 5.1(3) (note l. 462–464) now reads $\xi_{N+1} = (2\xi_N - 1) - \frac{2\xi_N - 1/2}{2A_N + 1}$ for $\xi_N > 1/2$. The proof (l. 467) gives the correct derivation: $E_{N+1} = 8A_N\xi_N - 4A_N - 1 = 2(2A_N+1)(2\xi_N-1) - (4\xi_N - 1)$, which I re-expanded by hand. The script (`verify_d5`, l. 1188–1203, 1231) checks **both** branches with exact `Fraction` arithmetic for $n < 300$ and $D \in \{2,3,5,6,7,10\}$. That is 1,800 step checks plus 6 branch-coverage checks, each requiring $\ge 100$ hits per branch. The $\xi > 1/2$ prediction uses `Fraction(1, 2*A+1)` multiplication, not `/`. **Independent test:** over $D \in \{2,3,5,6,7,10,11,13,14,15\}$ and $n < 400$, the corrected formula holds at **2016/2016** steps with $d_{N+1} = 1$. The old formula fails at all 2016. The $\xi_N \le 1/2$ branch also holds at every step. |
| **M2** | **Resolved** | The Thm 4.2 proof (l. 412–420) replaces the faulty "$C_0 < 2$" sentence. It now uses $\lvert\alpha+\beta\rvert < 2/\sqrt3 + 2^{-N} \le 2/\sqrt3 + 1/2 < 2$ (equivalently $9/4 > 4/3$), which gives $\lvert 1/3 - Y_N/4^N\rvert < 2\cdot 2^{-N} = \frac14 2^{-(N-3)}$, so $C_1 = 3$ and $M = N - 3$. I re-checked the rest of the chain: $A_0 \in \{0,1\}$ gives $w \le \sigma_1 + 1$; $K_{I_2}(1/3; M) = \lceil M/2\rceil$; $\lceil (N-3)/2\rceil - 1 \ge (N-5)/2$; and $(\sigma_1 + 3/2)^2 \ge (4N - 19)/4$. The displayed bound $\frac{-3+\sqrt{4N-19}}{2}$ ($N \ge 5$) is therefore proved. **Integer certificates** (`verify_d4`, l. 1070–1079): for $5 \le N \le 64$ and $N \in \{128,256,512\}$, the script checks $3(2^{N+1}-1)^2 > 4\cdot 4^N$ (an exact integer equivalent of $2/\sqrt3 + 2^{-N} < 2$, which I re-derived), the GF-47 sandwich, and $(\sigma_1+1)(\sigma_1+2) \ge N - 5$ with exact $\sigma_1$ from DP. **Independent test:** the bound holds for all $5 \le N \le 300$. For both roundings $x'_N \in \{\lfloor 2^N/\sqrt3\rfloor, \lceil 2^N/\sqrt3\rceil\}$, the integer form $\lvert 4^N - 3x_N'^2\rvert < 6\cdot 2^N$ of the key estimate holds. |
| **M3** | **Resolved (by downgrade)** | Every comparison with Kaneko is now provisional and `[A/S]`-labelled. This covers the summary row D4 (l. 33), the §4.1 table row (l. 322: "secondary/abstract sources … unverified against full primary journal texts"), §4.2 flag 3 (l. 332), Thm 4.2(1) for both $1/\sqrt3$ and $1/\sqrt5$ (l. 377–378), and §8 item 4 (l. 654). §9 (l. 667) makes no improvement claim. A grep finds no remaining "sharpen"/"improve" claims about Kaneko's constant. The unconditional $(1 - o(1))\sqrt N$ results stand as *Paper proof*. |

### PR.4 Minor findings and nits

| ID | Status | Evidence |
|---|---|---|
| m1 | Resolved | Thm 2.4(2) (l. 223) and the D2 summary row require "algebraic over $\mathbb Q(w)$" and contrast this with the transcendental digit series. §1.3 item 3 (l. 104) now claims only $\limsup\lvert c_n\rvert^{1/n} > 1$ "along infinitely many indices" and attributes quadratic displaced width to Thm 2.3 for the explicit Pell series only. |
| m2 | Resolved | "Unique up to $w \mapsto -w$" appears in Thm 2.4(1) (l. 222), the proof (l. 225: "$(a,c) = \pm(1,2)$"), the summary row and §8. |
| m3 | Resolved | The carry-gauge claim moved to Remark 2.3a, labelled *Heuristic* (l. 211). Thm 2.3(2)–(3) now contain only precise, proved arithmetic statements (an either/or trade-off, the Kummer regrouping width, and binary-splitting error estimates). |
| m4 | Resolved | Thm 6.1(3) (l. 542) defines $K_{\min} = 2$ as minimal "for the sandwich implication", gives the witness $n = 2$ ($4 = 2P_2$, $\lVert 4\sqrt2\rVert = 6 - 4\sqrt2 \approx 0.343 > 1/4$, which I checked by hand), disclaims failure at $K = 1$, and reconciles 1-based and 0-based indexing. The script certifies that $k_{\rm Pell} = 2$ transitions exist (`verify_d6` l. 1388–1391). The summary row, §8 and §9 are consistent. |
| m5 | Resolved | Prop 1.2(2) (l. 80): $\Lambda = \Phi_{\rm KF} - 1/2$ with $\Phi_{\rm KF}$ = `BC-45`/`BF-21`. The text notes that dyadic translation preserves $K_2$. |
| m6 | Resolved | Prop 1.2(4) and Table 1.1 now give $\sigma_1 \sim N/2$ and $\chi_N \sim N$ for $\Lambda + 1/3$ separately. The $\sqrt2$ vs $\sqrt2/3$ comparison is explicitly "a contrast of *provable bounds* rather than of known true values". |
| m7 | Resolved | Prop 1.2(3) cites `GF-03` for translation preservation and `GF-05` for the sharp-translation identity. `GF-04` is cited for $E_2/3$. |
| m8 | Resolved | §10 now gives a runtime of ~2.1 s, **36** functions, the exact D4 scope ($N$ sets stated, explicit-bound check listed separately), width checks for **both** enclosure families (18 + 18 Pell-binomial, 17 + 17 Pell-Catalan = 70 `[encl]`, matching the script at l. 607 and 632), and the script comment now reads $c(2/25) = 3/10$ (l. 1067; a grep finds no stale `2/5`). |
| m9 | Resolved | §1.4 and §6.3 are labelled "unbuilt specification blueprint (not yet compiled with `lake build`)" and use the `module`/`public import` header. §6.3 lists its placeholder identifiers and gives "~180 lines" as an estimate. "Ready-to-compile" no longer appears. |
| m10 | Resolved | Stephan (2026) is marked "unrefereed preprint" in the summary, §4.1, §4.2 flag 1, §7, §8 and the references. |
| m11 | Resolved | The D5 summary row (l. 34), the Diagnosis (l. 503) and §9 now say "the laws of Thm 5.2(1)–(3)". Thm 5.3(3) is stated as the split-prime parabola criterion. |
| m12 | Resolved | Thm 3.4(2) (l. 304) is rephrased as prime support of denominators in $\mathbb Q(\alpha)$, with Galois conjugates summed over $\mathbb Q$. |
| n1 | Resolved (cosmetic leftover) | "Explicit consequences" (l. 376) no longer says "sharp". "Sharp" now refers only to the NAF inequalities, which are sharp. Leftover: the §4.3 heading (l. 335) still reads "New sharp deductions". This is cosmetic only. |
| n2 | Resolved | Thm 6.2(1) (l. 567): "recovering `CC-07`'s bounds … with strict inequalities". |
| n3 | Resolved (cosmetic leftover) | Thm 4.2 now writes $r = A/q$ and degree $d$, so the radicand $D$ is no longer reused. Thm 2.3(3) uses precision $P$ ($W_{U,2}(P) = P^2/9$). Leftover: $\eta$ still denotes the NAF digits $\eta_j$ in the Thm 4.2 proof, the unit $\eta_D$, and the complexity exponent in §4.1. The contexts are disjoint, and nothing is ambiguous. |
| n4 | Resolved | Thm 3.3(1): "$[r-1/r]$ subdiagonal (Stieltjes-diagonal)". |
| n5 | Resolved | Thm 1.1 is labelled "Paper proof; Part (1) Lean-supported via `normal_mul_int_iff` and `normal_add_rat_iff`". |

### PR.5 New material and regression check

- **Remark 1.1a (measure-level Bessel proof): correct.** It is the §5.1 argument of this review, now written into the note. The reduction $x/q = r_2x/r_1$ uses only the trivial forward direction of Step A for the factor $r_2$. The rest is as before: asymptotic $T_b$-invariance of weak limits; $(\times m)_*\nu = \lambda$, so $\hat\nu(mh') = 0$; pigeonhole exponents with $m \mid b^{u_i} - b^{u_j}$, which holds whether or not $\gcd(b,m) = 1$; orthonormality in $L^2(\nu)$; $\langle g_i, 1\rangle = \hat\nu(h)$ by invariance; Bessel's inequality gives $K\lvert\hat\nu(h)\rvert^2 \le 1$. The $[0,1/3)$-trap counterexample is correctly ruled out via $\delta_0$.
- **Regressions:** none found. I re-read Thm 1.1, Prop 1.2, Thms 2.1–2.4, 3.1–3.4, 4.1–4.3, 5.1–5.3 and 6.1–6.2 against the original verification log (§4 above). Their conclusions, labels and proofs are unchanged except for the repairs listed. The summary, §7, §8, §9 and §10 agree with the theorem statements and with the script output. The note still states that it modifies no registry or benchmark TOML. The working-tree diffs in `docs/benchmarks/*.toml` and `docs/registry/GF.toml` were already present before this verification, and this review did not assess them.
- **Remaining non-blocking observation:** the D4 checks for the five other quadratic targets (l. 1081–1095) still use the weaker inequality $w_{\rm eff} = \sigma_1 + 3$ against $c(r)(N - 10)$. §10 now describes them accurately as "quadratic bounds" and does not present them as certificates of the displayed asymptotic constants, which are *Paper proofs*.

*Reminder:* this post-repair verification is an AI cross-model review, **not independent human peer review**. It changes no benchmark status and no registry entry.
