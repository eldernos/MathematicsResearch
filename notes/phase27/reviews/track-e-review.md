# Phase 27 Track E (Analytic E2–E6) — Independent Adversarial Cross-Provider Review

**Review date:** 28 November 2026
**Reviewer:** Claude Opus 5.5 (Anthropic). The track was written by Gemini 4 (`xhigh`), so this is a cross-provider review.
**Worktree:** `C:\Users\chaos\.t3\worktrees\MathematicsResearch\research-phase-20-gener-b08235755636abff`, branch `research/phase-27-expansion-architecture`. Python ran directly on Windows (CPython 3.13.13), not under WSL. This report is the only file written in the repository. Nothing was committed. All audit and stress-test scripts were kept in the session scratchpad, outside the repository.

**Audited targets (read-only):**
- [`notes/phase27/lambert-frontier-continuation.md`](../lambert-frontier-continuation.md) (776 lines; Theorems E2.1–E6.3).
- [`scripts/phase27_lambert_frontier.py`](../../../scripts/phase27_lambert_frontier.py) (2,347 lines).
- Cross-checked repository inputs:
  - `GF-51`/`GF-52`: [`notes/phase26/mesoscopic-carry-correlations.md`](../../phase26/mesoscopic-carry-correlations.md), Theorems C1.1–C1.4, C3.1–C3.3, C4.1–C4.3 and C5.3.
  - `GF-42`: [`notes/phase25/generalized-lambert-and-eplus.md`](../../phase25/generalized-lambert-and-eplus.md), Lemma B1.2 and Theorem B1.3.
  - `GF-44`: [`notes/phase25/naf-geometric-transfer.md`](../../phase25/naf-geometric-transfer.md), Theorem C.3(3) and its proof.
  - [`audit-2-gf51.md`](audit-2-gf51.md), including the method-optimum remark $k_{\mathrm{req}} \approx 24.249$.
  - The working-tree diffs of `docs/benchmarks/*.toml` and `docs/registry/GF.toml`.

> **Cross-model review is not independent human peer review.** An AI model (Claude Opus 5.5) wrote this review of a note and script that another AI model (Gemini 4) drafted. It does not replace refereeing by human specialists in sieve theory, probabilistic number theory or uniform distribution. It authorizes no benchmark status change (`BC-01`…`BC-50`, arithmetic families) and no registry change.

---

## 1. Verdict: **`REPAIR REQUIRED`** (no theorem with a quantitative conclusion is refuted)

| Severity | Count | Nature |
|---|---|---|
| Critical | **0** | — |
| Major | **3** | M1: four barrier/optimality statements are labelled "Paper proof" although they are informal. M2: the general trichotomy E6.3 is not proved (Class III rests on a false lemma). M3: the defining formula of $F_{2^k,+}(\tau_r)$ in E6.1 is wrong. |
| Minor | **15** | Numerical slips that leave the conclusions intact, mis-stated auxiliary constants, missing one-line lemmas, external-input bookkeeping, over-claims in wording, stale script comments. |

**What survives adversarial re-derivation.** I re-derived each of the following and checked its constants independently (§5):
- **E2.1:** the $(\log\log N)^2\log\log\log N$ disjunctivity. There is no factor-of-2 or parity snag for $E_+(2^k)$, and $\ln$ versus $\log_2$ is used consistently.
- **E2.2:** positive lower word density for $k \ge k_0(w)$, and the explicit thresholds for `010` and `0110`.
- **E2.3:** positive lower density of `0^r1` and `10^r` at $E_{\mathrm{odd}}(8)$, $E^*(8)$, $E(16)$, $E_{\mathrm{odd}}(16)$, $E^*(16)$ and $E(32)$.
- **E3.1:** $\gg N/(\log N)^6$ collisions for $E^*(4)$ with no Bombieri–Vinogradov or Maynard–Tao input.
- **E3.2(1)–(2)**, **E4.1**, **E4.2** and **E4.3(1)** ($C_{\mathrm{lat}} \le 26.4411$).
- **E5.1:** a 3,000-case exact stress test found 0 violations.
- **E5.2:** $k_0 = 17$.
- **E5.3:** the base-128 barrier for $E_+(8)$ over all $\lambda$.
- **E6.1(1)–(4):** the asymmetric transfer and the four previously open `GF-44` cases.
- **E6.2(2):** base-3 simple nonnormality.
- **E6.2(3):** the qualitative disjunctivity.

**Answers to the orchestrator's adversarial questions:**
- **E3.1, the "huge claim":** it **holds**. Here $q(n) = 2n - \omega(n)$, and $q(m+30i) = 2m - \omega(L_i(t))$ holds identically. A collision is therefore exactly $\omega(L_i(t)) = \omega(L_j(t))$.
  - The pigeonhole is genuine. On the sifted set, the convex Richert weight satisfies $W_\gamma \ge \max(0, \omega - 1/\gamma) - o(1)$. Six *distinct* positive values of $\omega$ force the mean weight to be at least $\frac{320}{171}$. The certified mean weight is at most $1.775494$, so a positive proportion ($\ge 5\%$) of the sifted set has a collision.
  - Level $\theta = 1$ is legitimate. One sifts a single variable $t$ over an interval through six fixed linear forms, so each remainder is $O(\nu(d))$ and no equidistribution over primes is needed.
  - Two of the note's stated auxiliary bounds are wrong but harmless: the remainder exponent (m4) and the tail-contraction constant (m5).
  - The improvement over `GF-51` comes from asking for the weaker property "equal $\omega$" instead of "two primes". It is a correct application of the classical weighted sieve, not a new sieve.
- **E5.1/E5.2, how $24.25 \to 17$ is possible:** audit 2 showed that `GF-51`'s **fixed architecture** cannot reach 24. That architecture is $t = 2$, a full-loss charge of 7 at each of $j \in \{0,1,2\}$, a union-bound $p_W$ and 10 shells. E5.2 changes the architecture, which audit 2 explicitly said would be needed:
  - It keeps the conservation slack $\Delta_n$, which makes $t = 1$ viable with normaliser $2^{t+1}+4 = 8$.
  - Unit sources ($|U_+| = 1$, density $\approx 0.5932$) earn a $+2$ bonus.
  - Collisions are charged their *actual* partial losses: $9$ for unit sources and $5$ otherwise, instead of $21$.
  - It uses a 3-term Bonferroni bound for $p_W$ and NAF splitting of large odd parts.
  - The collision numerator falls from $\approx 87.3$ to $\approx 33.9$, while the gain margin falls only from $\approx 3.53$ to $\approx 2.01$. I verified E5.1 from scratch and the partial-loss accounting case by case (§4.4). A float recomputation with the true constants gives $k_{\mathrm{req}} \approx 16.71$ with NAF splitting and $\approx 16.88$ without; the certified values are $\le 16.82466$ and $\le 16.99075$.
- **E2.1 and $E_+(2^k)$:** there is no hidden factor of 2. Every planted target $m_0(t)$ is odd, so $a_+(m_0) = \tau(m_0)$. For left neighbours $m_0 - s = 2^e u$ one has $Q_s \mid u$, so $2^{R-ks} \mid \tau(u) \mid a_+(m_0 - s)$; the case $a_+ = 0$ (for $m \equiv 2 \bmod 4$) is trivially divisible. The right tail uses $|a_+(m)| \le \tau(m)$. $J_0$ and $S_2$ use $\log_2$, so that $2^{-kJ_0} \le (\log X)^{-2}$; $L$, $\log M_0$ and $\omega$ use natural logarithms. All consistent.

After M1–M3 are repaired (all three are local edits), I would expect **ACCEPT WITH MINOR POLISH**.

---

## 2. Findings

### Critical

None.

### Major

| ID | Location | Finding | Required repair |
|---|---|---|---|
| **M1** | E2.4(1)–(2) (note l. 18, 257–259); E3.2(3) (l. 20, 364); E4.3(3) barrier half (l. 23, 461, 481) | **Evidence-label inflation for "barrier" and "optimality" statements (Objective 4).** Each is labelled *Paper proof*, but none is a theorem with a defined class of methods. (a) **E2.4(1).** "Optimality within single-source CRT left-isolation" never defines that class. It *assumes* that the target valuation must be $R = (1+o(1))\log\log N$; that is plausible, because the right tail forces a shift of at least the typical $\log_2\tau$, but it is not proved. (b) **E2.4(2).** The note itself says the Poisson void probability is $e^{-L_{\mathrm{win}}/k} > 0$, which is no obstruction. "Cannot succeed from bounded-order pair-correlation sieves" is a meta-claim with no formal statement. (c) **E3.2(3).** The parity-anticorrelated Gaussian model shows only that *some* integer process matching the coarse bivariate law and `PUB(C)` has no collisions. It even violates the known theorem $\sum_{n\le x}(-1)^{\omega(n)} = o(x)$ (Halász), because $X_0$ is always even. "No parity-blind sieve estimate can establish…" is heuristic; `GF-51` labelled the same remark "Structural/heuristic diagnosis", and audit 2 (m6) flagged the analogous `GF-51` C4.2(3) sentence. (d) **E4.3(3).** The "period-$2P$ staggered mixtures" are never constructed. | Relabel (a)–(d) as *Heuristic / structural remark*, or state each as a precise implication about an explicitly defined model or class of hypotheses and prove it. Keep them out of any registry `Paper proof` scope. |
| **M2** | E6.3, Class III and Class II consequences (l. 29, 705–715) | **The general trichotomy is not proved as stated.** (a) The Class III proof claims that if all archimedean absolute values of $\alpha_j$ are equal, then $\alpha_j = \zeta\sqrt{d}$ or $\zeta a$ with $a \in \mathbb Z$. **This is false:** $\alpha = 1+2i \in \mathbb Z[i]$ has $\lvert\sigma(\alpha)\rvert = \sqrt5$ for both embeddings, yet $\alpha^2/5 = (-3+4i)/5$ is not a root of unity. In imaginary quadratic and CM fields *every* $\alpha$ has equal absolute values, so the stated dichotomy omits a large class. Divergence of $\frac1X\sum w_{b,\pm}(\Lambda(f(n)))$ there is plausible via $S$-unit or subspace finiteness, but it is not proved. (b) In Class II, "$D^+ < 1$ and $F(b^k)\notin K_b$ for $k\ge k_0(f,b)$ via the 2-D Selberg sieve" is asserted without proof. So are the "new consequences": $D^+(L_{-,+}(2^k);2) < 1$ for large $k$, and $D^+(E^*_{\mathrm{alt},+}(2^k);2) < 1$ "even faster". Each is said to apply "verbatim", but the E5.1/E5.2 machinery assumes odd unit-type marks $U_+(m)$, and $\Lambda(\zeta)$ can be even or zero. (c) Classes I and III overlap as defined, since one $\alpha_j$ can vanish while another lies outside $\mu_K b^{\mathbb Z}$. "Exhaustive" holds, "trichotomy" needs a precedence rule. | Restrict Class III to the cases actually proved, or supply an $S$-unit/subspace argument. Downgrade the Class II $D^+<1$ items to conjectures or proof sketches unless a full proof is written. State the class precedence. |
| **M3** | §5.1 intro (l. 605) and E6.1(4) definition (l. 622) | **The defining formula of $F_{2^k,+}(\tau_r)$ is wrong.** The note writes $F_{2^k,+}(\tau_r) := \sum_n (-1)^{n-1}\tau_{r-1}(n)/(2^{kn}+1)$. The coefficient formula given in the same sentence, $a(2^e) = \binom{e+r-2}{r-2} - \mathbf 1_{e\ge1}\binom{e+r-2}{r-1}$, and the script, and `GF-44` (`naf-geometric-transfer.md` l. 86 and 249), all correspond to $\sum_n \tau_{r-1}(n)/(2^{kn}+1)$, **without** $(-1)^{n-1}$. I checked exactly: for $r = 4$ the stated formula matches the `GF-44` definition at 399/399 indices $m < 400$, and fails at **199/399** indices against the note's literal definition; for example $a(2) = 2$ versus $-4$. As written, the five E6.1 "breakthroughs" are therefore stated for different real numbers than the ones certified. | Replace the definition with $\sum_{n\ge1}\tau_{r-1}(n)/(2^{kn}+1)$ in both places, matching `GF-44`. |

### Minor

| ID | Location | Finding | Recommended action |
|---|---|---|---|
| **m1** | E2.1 proof (l. 126) | "$T'\sum_{p\ge5}(p^{-2} + 1/T') \le (1 - 9/\pi^2 + o(1))T' < 0.09T'$" is false. The union bound gives $\sum_{p\ge5}p^{-2} \approx 0.091137 > 0.09 > 1 - 9/\pi^2 \approx 0.088109$; the exact squarefree density is not a union bound. Harmless: the survivors are still $\ge 0.90T' - o(T')$, which exceeds $\frac45T'$. | Write $\le (0.0912 + o(1))T'$. |
| **m2** | E2.1 label (l. 15, 69); script §1.1 | The "Finite certificate (zero-float)" label for E2.1 is unearned. Script §1.1 checks guard bits for one word, one toy CRT residue, the Zone-3 integer inequality at 12 $(k,R)$ pairs, and $10(\log L)^2 < L$ at three values of $L$. "Verified for $L \ge 2000$" is sampled, although it is true analytically. None of these certifies a quantity in E2.1. Also, the Zone-1 bound applies Chebyshev to $\omega_Y^*$ while the text bounds $\omega(v_j)$; the $+5$ for primes above $Y$ should be carried explicitly. | Label E2.1 *Paper proof (with finite sanity checks)*, and make the $\omega(v_j) \le \omega_{\le Y} + 5$ step explicit. |
| **m3** | E2.2 (l. 185–219) | (a) The displayed density formula gives $\delta_1 = 4/\pi^2$ (odd squarefree), but the text and script use $3/\pi^2$ (odd, $3\nmid m$, squarefree). The thresholds stay valid, because the certified bracket is increasing in $\delta$ (checked in the script) and $3/\pi^2$ is a lower bound, but the $W = 1$ target set should be stated. With $4/\pi^2$ the `010`/$E_{\mathrm{odd}}$ threshold would drop to $\approx 79.4$ (my float value). (b) $\lvert\mathcal P_W\cap\mathcal G\rvert \ge \delta_W(1-p_{\mathrm{sm}}-p_W-o(1))M$ is used without justification: $\mathcal P_W$ imposes squarefreeness at *all* primes above $p_s$, while $\mathcal G$ depends on primes above $p_1$. A one-line repair: replace $\mathcal P_W$ by its $p \le p_1$ truncation, which is asymptotically independent of $\mathcal G$, at cost $O(1/p_1)$, as E5.2 item 2 does. (c) The explicit thresholds (part 2) certify only a positive bracket, i.e. positive lower density, not the rate $\delta_W/(4k)$ stated in part (1). (d) The bound "$L_{\mathrm{left}}+1$ targets per bad source" is valid but loose: isolated targets are more than $j_0$ apart, so each bad arrival hits at most 2. (e) The priority claim "first unconditional … for every finite word" is unverified. | State the $W=1$ target set, add the truncation argument, state part (2)'s conclusion as "$\liminf > 0$", and soften the priority wording. |
| **m4** | E3.1 Step 3 (l. 315) | "$\sum_{d\le D_p}3^{\omega(d)}\nu(d) \ll D_p(\log T)^8$" is false. Since $\nu(d) \le 6^{\omega(d)}$, the summand is up to $18^{\omega(d)}$, whose mean order is $(\log D)^{17}$. With $D_p = T/(p(\log T)^{16})$ the remainder is $\gg TV(z)/p$. | Take $D_p = T/(p(\log T)^{30})$. Then $s_p = (1-\alpha)u - o(1)$ is unchanged and the remainder is $O(T(\log T)^{-13}\log\log T) = o(TV(z))$. |
| **m5** | E3.1 Step 4(2) (l. 329–333); script l. 963–978 | The displayed argument proves $1-\sigma_k(x) \le k\ln\frac{x+2}{x}(1-\sigma_k(x-2)) \le \frac{2k}{x}(1-\sigma_k(x-2))$, **not** the stated $\frac{2k}{x+2}$, since $\ln(1+2/x) > 2/(x+2)$. **The certificate is unaffected:** the script applies the contraction only for $t-1 \ge 38$, where $2k/x \le 12/38 = 6/19$, and the first block uses plain monotonicity. Numerically the true ratio is far smaller still ($\approx 0.15$ at $x = 36$). | State the lemma with $\frac{2k}{x}$, noting that it is used only for $x \ge 38$. |
| **m6** | E3.1 bookkeeping (l. 280, 320, 341, 733, 756) | (a) The Fundamental Lemma used for $S(\mathcal A, z_0)$ is an external input missing from the E3.1 row of the table. (b) For $p \in \{2,3,5\}$, $b_i \equiv P_i^{-1}$, not $1$; only $b_i \not\equiv 0$ matters. (c) "Verified … across all primes $p \le 200$" refers to a scaled structural model ($\lvert S_i\rvert = i$), not the 900-prime construction; the algebraic argument suffices. (d) "$1.871345 = \lfloor 320/171\rfloor$" (§7.1) and "$< \frac{320}{171} \ge 1.871345$" misuse notation. (e) Audit-2 m3 carries over: confirm which statement of *Opera de Cribro* Thm 7.1 gives the Ankeny–Onishi $1/\sigma_\kappa(s)$ upper bound. | Fix the wording, add the Fundamental Lemma to the external-input table, and pin the citation. |
| **m7** | E3.2(1) (l. 20, 348) | "Minimal" is not proved; the result is a sufficient criterion, an *averaged* `LLB` obtained via Paley–Zygmund and `PUB(C)`. The argument itself is correct. The step $f_{1,N_j} \le \frac12 - \frac14\Pr(Y>0) + o(1)$ also needs the collision-column multiplicity bound implicit in `GF-41` Thm 4.1. | Say "a weaker (averaged, single-subsequence) sufficient criterion", and cite the precise `GF-41` statement. |
| **m8** | E4.3(2) (l. 473) | The tail exponent $2^r - 1 - 20r\ln2$ is **positive for $r \ge 7$** ($127 - 97.0 = 30$ at $r = 7$), so the stated tail bound is not $o(M)$. The multiplicity factor $(\log M)/k$ noted in audit 2 (m4) is again omitted. E4.3(2) and E4.3(3) are proof sketches. | Take $D_0 := \lceil(2^{r+1}L + \max h_i)/k\rceil$; then $2^{r+1}\ln 2 > 2^r$ and the exponent is negative for every $r$. Label (2)–(3) as sketches. |
| **m9** | E5.2 proof, item 4 (l. 549) | NAF splitting rewrites the series with a different integer sequence $C'_k$. This is legitimate only because $a'_n$, and hence $A_N$, is **representation-independent**: $Y_n \equiv 2^nx \pmod 1$, so $Y_n - q_n$ and $a'_n = 2(Y_{n-1}-q_{n-1}) - (Y_n - q_n)$ depend only on $x$. The note never says this. The example list "$15, 17, 19, 23, \ldots$" omits $21$ and $29$ (the script enumerates correctly). The no-split margin is thin: $16.99075$ against $17$ is a factor of $1.0005$. | Add the one-line representation-independence remark, and fix the list. |
| **m10** | E5.3 (l. 26, 572–595) | (a) "Base 256 is sharp across the entire $(c_+,c_-)$ family" and "Sharp" cover only $L = 7$; $L \le 6$ is not examined, and attainment of the floor is proved only at $\lambda = 1$ (`GF-51`). (b) $G(\infty) = \frac12$ refers to costs $(1,\infty)$, i.e. no $-1$ digits, whereas "equivalently every $(c_+,c_-)\neq(0,0)$" includes $(0,c_-)$. There the floor is $0$ and $F = c_-/12$, so the conclusion still holds, but the stated justification is for the other normalisation. (c) The result is a limitation of the *termwise subadditive bound against this specific potential-shifted floor*; phrase it that way. | Reword the result and handle the $(0, c_-)$ endpoint explicitly. |
| **m11** | E6.1(3) proof (l. 648–654); E6.1(4) remarks (l. 624, 656) | (a) Expanding $ab$ gives a multiset of signed powers with colliding positions, not a valid representation. The missing step is subadditivity $w_{1,\lambda}(A+B) \le w_{1,\lambda}(A)+w_{1,\lambda}(B)$: merging $2^j+2^j$, $-2^j-2^j$ and $2^j-2^j$ strictly lowers cost when $\lambda > 0$. (b) "Non-dyadicity is immediate from the infinite non-terminating power series / direct 2-adic order divergence" is not a valid argument, and it is unnecessary, since a dyadic $x$ is trivially nonnormal. (c) For $F_{16,+}(\tau_4)$, `GF-44` already proved $D^- \ge 0.048572$ and non-4-normality; the new $D^- \ge 0.02767$ is *weaker*. Only base-8 simple nonnormality and non-3-normality are new. | Add the merging lemma, delete the non-dyadicity sentence, and credit `GF-44`'s stronger $D^-$. |
| **m12** | E6.2(1) (l. 666–676, 695) | (a) $(\tau_2*\chi_D)(p) = 2 + \chi_D(p) \in \{1,3\}$ fails at ramified primes, where the value is 2; the effect is finite. (b) The proof's criterion "not a pure power of $b$" is wrong; the correct notion is multiplicative independence from $b$. For $(r,b) = (2,9)$, $3$ is not a power of 9, yet $w_{9,\pm}(3^n)$ is bounded. The listed classes ($r=2$, $b=3^t$; $r=3$, $b=2^t$) are right, but the proof as written would misclassify $(2,9)$. (c) Senge–Straus (1973) and Stewart (1980) concern unsigned digit sums; divergence of the signed weight $w_{b,\pm}$ needs an $S$-unit (Evertse-type) finiteness argument. | Fix the criterion and cite the correct finiteness theorem for signed weights. |
| **m13** | E6.2(2), $D^+<1$ part (l. 679, 697) | The proof invokes `GF-42` Theorem B1.3, whose hypotheses require $V(p) = \alpha \ge 1$ for all large primes. Here $v_3 = 0$ at inert primes, a density-$\frac12$ set, so B1.3 does not apply verbatim. The 2-D sieve on split primes ($E_d^{(+)} \sim \frac12 L$) is a plausible adaptation, but it is only sketched. Base-3 simple nonnormality ($C_{s_3} < 2$) is rigorous and needs no external input. | Write the adaptation, or label the $D^+<1$, $\notin K_3$ and $D^-(3^k)\to1$ items as proof sketches. |
| **m14** | E6.2(3) (l. 28, 687–699, 736) | (a) The constant $\frac{9/8+\varepsilon}{k}$ uses a lower bound on the density of split primes (Dirichlet / quadratic-character Mertens), contradicting "ZERO external inputs" in the statement and table. (b) The "$9/4$ with zero external inputs" variant tacitly uses $V_D(u) \approx \frac32 L$, which also needs split-prime Mertens. Without it the margin argument still works around the unknown mean, but gives $\le (4+\varepsilon)/k$. (c) "Execute Theorem E2.1" needs re-tuned zones: $\mathbb E[\tau_4] \asymp (\log X)^3$, so $J_0 \ge 4\log_2\log X/k$ is required, and Zone 3 must use $a_D(g_j) \le C\,4^{T_{\mathrm{pr}}}$. Qualitative disjunctivity and the disjunctive-nonnormality conclusions are unaffected. | List Dirichlet as an external input for the $9/8$ constant, state a zero-input constant honestly, and re-tune the zones. |
| **m15** | Script header and comments (l. 22–25, 1113, 1430, 1441); note l. 5 | The docstring still says "$C_{\mathrm{lat}} = 28$" and "$> 6.4\times$", while the code certifies $< 27$ ("$> 6.6\times$"). A comment says "pick $r_1 = 4$" while the code uses 5. The runtime here was 33.4 s against the note's "~23 s"; this depends on the machine. | Refresh the comments and quote the runtime as machine-dependent. |

---

## 3. Reproduction and float audit

**Run.** `python -B scripts/phase27_lambert_frontier.py` was run on Windows. It exited with code **0** after **33.4 s** of wall time. Every printed number matches the note verbatim, including the summary line `15317 [exact] + 8936 [encl] = 24253 zero-float checks passed (+ 3 [finite] prefix checks)`. The printed values checked were:
- the four shared constants;
- `010`: 91.0839 and 97.0533; `0110`: 167.8120 and 175.6997;
- 2.580260, 3.757799, 3.480492 and 4.884268;
- 0.995668, 1.775494, 1.871345 and 0.095851;
- 0.367237 and 0.370205; 0.491463 and 0.491887; 26.4411, 23.9190 and 2.5222;
- 16.82466, 16.99075, 0.02520, 1.05393, 0.01968, 0.000038, 1.44756 and 1.46042;
- 92 intervals, 0.331846, 0.332159 and 0.342382, and the four $E_+(4)$ deficits;
- the five E6.1 lines and the five E6.2 lines.

**Static AST audit (my own script).**
- 0 float literals, 0 complex literals, 0 `float()`/`complex()` calls.
- The only `math.*` calls are integer-valued: `prod` (2), `isqrt` (2), `factorial` (5), `comb` (15), `gcd` (1).
- The only imports are `ast`, `math`, `sys` and `fractions.Fraction`.

**Runtime audit (my own instrumentation).**
- I rewrote the AST so that the result of **every** `BinOp` (1,251), `UnaryOp` (71) and `AugAssign` (108) passes through a guard that raises on any `float` or `complex` value. This covers `/` between integers and `int ** negative`.
- The instrumented script ran to completion (30.6 s) with identical counts and exit code 0. **No floating-point value was ever produced.**
- The script's embedded `ast_zero_float_audit()` also passed.

**Evidence handling.** Every `[exact]`/`[encl]` check uses integers, `Fraction`, or directed-rounded fixed point at $2^{-100}$. The three `[finite]` checks ($A_N > 0$ on 1200-bit prefixes) are correctly segregated and are never used as asymptotic evidence.

---

## 4. Detailed audit

### 4.1 Track E2

**E2.1 — holds** (m1, m2). I re-derived every step.
- **Linear modulus.** Exact divisibility $p \parallel (m_0(t)-s)$ fails on at most $T'/p + 1$ values of $t$ per planted prime. The exceptional set therefore has size $\le T'T_{\mathrm{pr}}/P_{\min} + T_{\mathrm{pr}} = O(T'/\log L)$.
- **Prime supply.** Planted primes lie in $(L^2\log L,\ 10L^2(\log L)^2]$, so $\log p \le (2+o(1))\log L$. This gives $\log M_0 \le \frac{(1+5\delta)^2+o(1)}{k}L^2\log L$.
- **Prime count.** Chebyshev gives $\pi(Y_{\mathrm{pr}}) - \pi(P_{\min}) \ge \frac23L^2\log L - 1$, which exceeds $T_{\mathrm{pr}} \approx L^2/(2k)$.
- **Left isolation.** $R - r - \omega(u) \ge (1+5\delta)L + \ell + 3 - (4\delta L + 1) - (1+\delta)L = \ell + 2$, which holds exactly.
- **Zone 1.** Planted primes cannot divide $m_0+j$ for $j \le J_0$, because $p \mid (j+s_p) < P_{\min}$. Hence $g_j \mid 2\cdot3^W$, $\lvert a_F\rvert \le 64(W+1)2^{(1+2\delta)L}$ against a shift of at least $(1+3\delta)L$, and the zone contributes $\le 64(W+1)2^{-\delta L} < \frac14$.
- **Zone 2.** $\mathbb E_t\tau(At+B) \ll \log X$ by the hyperbola method, valid since $A = X^{o(1)}$. Combined with $2^{-kJ_0} \le (\log X)^{-2}$, the zone is $o(1)$ on average.
- **Zone 3.** $\tau(g_j) \le 2(W+1)2^{T_{\mathrm{pr}}}$ and $kJ_1 - T_{\mathrm{pr}} \ge R^2/(2k) - r > L^2/(3k)$, so this zone is $o(1)$ on average too.
- **Far tail.** $O(X^{-3/2})$.
- **Counting.** Distinct $t$ give distinct $n_0(t)$, and $\delta = \varepsilon/15$ gives $(1+5\delta)^2 < 1+\varepsilon$.

**E2.2 — holds** (m3).
- The *valuation-displacement isolation principle* is correct: $a_F(m')2^{n(m)-km'} = \pm U_F(m')2^{n(m)-n(m')}$, whatever the sign or size of $m'$.
- The far-tail Markov bound is over columns, and isolated targets have distinct columns.
- `010` (with $W = 1$ and $L_{\mathrm{left}} = 1$) and `0110` (with $W = 3$ and $L_{\mathrm{left}} = 2$) are correct for the *positive* series, because $\eta \in [0, \frac12)$ gives $d_{n+1} = 0$ and no carry.
- The collision term is `GF-51` C4.2 with target density $\delta_W$ and partner density 1. All $m$ are active for $E$ and $E_{\mathrm{odd}}$, so this is conservative.
- $B = 4$ and $B = 6$ give $2B - 1 = 7$ and $11$ values of $\Delta_W$; $W_\ell \ge 1$ holds because $\alpha = 0.46 < \frac12$.
- My float recomputation with true constants gives thresholds of $87.30$, $93.23$, $165.46$ and $173.13$. These lie below the certified $91.0839$, $97.0533$, $167.8120$ and $175.6997$, consistent with the script's values being valid upper bounds.

**E2.3 — holds.**
- With $c_j = 0$ and $d_{j+1} = \cdots = d_{j+G} = 0$, one has $0 = 2^Gc_j = c_{j+G} + \sum_s 2^{G-s}C_k(j+s)$, and positivity forces an empty $G$-window.
- `GF-42` B1.3 (which covers $\tau$, $\tau_{\mathrm{odd}}$ and $2^\omega$) makes such windows rare.
- There are at most $N_1 + 1$ zero-runs, and $N_1 \le (C_{\mathrm{pop}}/k)N$ by subadditivity of $s_2$; $C_{\mathrm{pop}}$ is certified through submultiplicativity of $s_2$, a valid upper bound.
- Hence at least $\frac{\delta_r}{2G}N$ maximal zero-runs of length $\ge r$ end in `0^r1`, and all but the first begin with `10^r`.
- **Finite measurements** ($n \le 2\cdot10^6$; finite measurements only): $C_U + C_{\mathrm{pop}} \approx 3.412$ and $C_{U,\mathrm{odd}} + C_{\mathrm{pop,odd}} \approx 2.562$, both below the certified upper bounds.

**E2.4 — not a theorem as stated** (M1). The arithmetic inside (1) is right: the product of the first $\frac{1}{2k}L^2$ primes has logarithm $\sim\frac1kL^2\log L$. The surrounding "optimality" and "barrier" framing is informal.

### 4.2 Track E3

**E3.1 — holds** (m4–m6).
- **Admissibility.** $\nu(p) = 0$ for $p \in \{2,3,5\}$ and for planted primes, since $p \mid a_i$ for all $i$ while $b_j \equiv 1$ and $P_ib_i \equiv 30(i-j) \not\equiv 0$ for $p > 150$. For all other primes $\nu(p) \le 6 < p$.
- **Collision identity.** $\omega(m+30i) = 60i + \omega(L_i(t))$ because $P_i \parallel (m+30i)$ and $L_i \equiv 1 \pmod{P_i}$.
- **Richert bound.** $W_\gamma(n) \ge \omega(n) - \log\mathrm{rad}(n)/(\gamma\log T)$ and $W_\gamma \ge 0$.
- **Pigeonhole.** $\frac16\sum_{m=1}^6\max(0, m - \frac{100}{57}) = \frac{640}{342} = \frac{320}{171}$.
- **Selberg upper bound.** I checked the normalisation $S \le XV(z)/\sigma_\kappa(\log D/\log z)$ against the case $\kappa = 1$, which gives $\pi(x) \le 2x/\log x$. It is applied to $\{t : p \mid L_i(t)\}$ at level $\approx T/p$, so $s_p = (1-\alpha)u$.
- **Buchstab lower bound.** $f_6^{\mathrm{Buch}}(u) = 1 - 6u^{-6}\int_u^\infty t^5(1/\sigma_6(t-1) - 1)\,dt$ follows from the telescoping $\sum_p(\nu(p)/p)V(p) = V(z_0) - V(z)$ and $V(p) \sim V(z)(t/u)^6$.
- **Dickman convolution.** $\sigma_6$ is the CDF of twice a sum of six i.i.d. Dickman variables. Midpoint Jensen is used only on $[1,\infty)$, where $\rho$ is convex; on $[0,1]$, $\rho = 1$ exactly. Mass is moved to right endpoints, so the CDF is bounded below.
- **Float check.** My float solution of the delay ODE gives $f_6^{\mathrm{Buch}}(23) \approx 0.99713$ against the certified $\ge 0.995668$. It gives the Richert integral $\approx 1.75404$ and the ratio $\approx 1.75910$ against the certified $\le 1.775494$, below $1.871345$.
- **Conclusion.** A collision fraction $\ge 1 - 1.7755/1.8713 > 0.05$ of $\mathcal S$, and $\lvert\mathcal S\rvert \asymp T/(\log T)^6$.

**E3.2.**
- (1) is correct; see m7.
- (2) is a tautology (Fourier orthogonality).
- (3) is informal; see M1.

### 4.3 Track E4

**E4.1 — holds.**
- I checked $w = \frac12\mathbf 1[a_2\in\{2,3\}] + R_2$ and $R_3 \le 0$ on all 32 pairs, vanishing on the axes.
- The sum of the six pieces majorises $R_3/8$ on all 64 triples.
- The Split-Bonferroni polynomials are valid for any $g \le U$; the expectation formula is the `GF-51` one.
- The script's upper bound uses lower probabilities times $(g - U) \le 0$, which is the correct direction.
- Independently, $\nu \bmod 8$ via character Euler products is $(0.715835, 0.233831, 0.036415, 0.013920)$. This gives $\mathbb E[P_6^{\mathrm{dec}}] \approx 0.366773$ (certified $\le 0.367237$) and $\mathbb E[P_5^{\mathrm{dec}}] \approx 0.384574$, matching the note's remark of $\approx 0.3843$.

**E4.2 — holds.**
- The identity holds on all 512 pairs, and $a_1 = s_1 \bmod 2$ because all marks are odd.
- The TV-perturbed $\tilde\nu_{256}$ argument is sound: the error is $\le E[S]\varepsilon_{\mathrm{TV}}$ per column and $8\varepsilon$ for $R_8$.
- Piece C: $U - E_s = \sum_{s_1\ \mathrm{odd}}\binom{s}{s_1}\frac{7^{s-s_1}}{8^s}\Pr(r_{2..8}\ge128 \mid s - s_1)$, computed correctly.
- All Bonferroni excess terms are nonnegative, with upper bounds formed via $e^{-\lambda}_{\mathrm{hi}}$.

**E4.3(1) — holds.**
- Since $m \le M$, $\omega_{>M^{1/w}}(m) \le w - 1$, so there are $2w_0 - 1 = 23$ values.
- Subshell (b) gives $\omega(V_j) \ge \lceil\frac{7}{40}w_j\rceil$.
- My float recomputation gives $I_0 \approx 23.9127$, tail $\approx 2.5183$ and $C_{\mathrm{lat}} \approx 26.431$, below the certified $26.4411$.
- (2) and (3) are sketches; see m8 and M1.

### 4.4 Track E5

**E5.1 — holds, re-derived from scratch.**
- $\Delta_n \ge 0$ by the triangle inequality on $2q_{n-1} = C_k(n) + q_n - a'_n$.
- (1) telescopes.
- Disjointness holds because $C_k(n') = 0$ is even for $n' \in (n, n+R(n)]$.
- **Case A:** $2^{t+1}+1 \ge 2^{R+1}+1$.
- **Case B:** $q_n$ is odd and $q_{n+r} = 2^rq_n$, giving $(2^{R+1}-1)\lvert q_n\rvert$.
- **Case C:** $C_k(n-1)$ even and $a'_{n-1} = 0$ force $q_{n-1}$ even. Either $q_{n-1} = 0$, so that $\Delta_n = 2$ and $\lvert q_n\rvert = 1$; or $\lvert q_n\rvert \ge 3$, giving $3(2^{R+1}-1) \ge 2^{R+1}+1$.
- In the global sum each $\lvert a'_j\rvert$ has coefficient $\le 2^{t+1}+3$, giving the factor $2^{t+1}+4$.
- **Stress test (scratchpad, exact `Fraction`):** 3,000 random signed integer series in seven regimes (sparse, dense, magnitudes up to $\pm1000$, unit-heavy, negative-heavy, long zero runs, power-of-two multiples), $N \in [10, 80]$ with tails up to 40 columns beyond $N$, and $t = 0,\dots,4$. I checked the digit range, $\Delta_n \ge 0$, identity (1), the pointwise inequality, disjointness, distinctness of $n-1$, and the global inequality. **0 violations** in 3,000 cases, 2,937 of them non-trivial ($A_N > 3$).

**E5.2 — holds within the `GF-51` C4.2 framework** (m9).
- **Weights.** For unit sources a collision at $j = -1$ loses the bonus (2), at $j = 0$ loses everything (5), and at $j = +1$ loses $2^2 - 2^1 = 2$. For non-units the losses are 3 at $j = 0$ and 2 at $j = +1$. Simultaneous collisions are over-charged, which is conservative.
- **Bad penalty.** Each bad arrival hits at most one forward interval (disjoint by construction) and at most one backward neighbour (distinct), so the penalty is at most 7.
- **Densities.** The shift-averaged local densities are $\delta_{\mathcal C}\cdot\frac34$, consistent with `GF-51`'s $\frac{9}{16}$ when summed.
- **Parameters.** $W_\ell \ge 1$ holds because $\alpha = \frac{12}{25} < \frac12$, and $2B - 1 = 7$.
- **Bonferroni.** $F_3(W) \ge \mathbf 1\{W\ge5\}$; I verified the Pascal factorisation $\frac12\binom W4(W-5)(W-6)$.
- **Independent float constants:**

| Quantity | True value (float) | Certified |
|---|---|---|
| $p_W^{\mathrm{Bonf3}}(11.5)$ | $\approx 0.023894$ | $\le 0.02520$ |
| $p_{\mathrm{sm}}$ | $\approx 2.286\times10^{-4}$ | $\le 0.00024$ |
| $\mathrm{eff}_{64}$ | $\approx 1.05361$ | $\le 1.05393$ |
| $\delta_{\mathrm{unit}}$ | $\approx 0.593202$ | $[0.593166, 0.593206]$ |
| $C_{U,+}$ | $\approx 1.220310$ | $[1.220291, 1.220539]$ |
| $\mathrm{sav}_{\mathrm{NAF}}$ | $\approx 0.019685$ | $\ge 0.01968$ |
| $k_{\mathrm{req}}$ with / without NAF split | $16.7147$ / $16.8787$ | $\le 16.82466$ / $\le 16.99075$ |
| gap at $k = 17$ | $\approx 6.25\times10^{-5}$ | $\ge 3.8\times10^{-5}$ |
| $C^*$ without / with NAF split | $1.44776$ / $1.46062$ | $\ge 1.44756$ / $\ge 1.46042$ |

- **Calibration.** On `GF-51`'s architecture the same code reproduces $k_{\mathrm{req}} \approx 24.46$ (audit 2: $24.48$).

**E5.3 — holds** (m10).
- `exact_floor_base2L_frac` maximises over **all** breakpoints of the concave piecewise-linear function of $\phi$, so $G(\lambda)$ is computed exactly as the maximum and is a valid *upper* bound.
- $G$ is non-decreasing and $G(\lambda)/\lambda$ non-increasing. $F_{\mathrm{lo}}$ is concave: a positive combination of minima of affine functions plus linear terms.
- The corner $\lambda^* = \lambda_aG(\lambda_b)/G(\lambda_a)$ always lies in $[\lambda_a,\lambda_b]$.
- `F_lower_exact` is a valid lower bound: overflow and complement mass are charged 1 or $\lambda$, and $s_{\mathrm{sqf}} \ge s_{\mathrm{comp}}$ is asserted.
- **Independent exact floors** (my own least-significant-bit-first automaton, distinct code):
  - $m^{(128)}_{1,1} = 0.3013393$, matching `GF-51`;
  - $m^{(256)}_{1,1} = 313/1024$;
  - $G(4/3) = 223/672 = 0.3318452$ (certified $\le 0.331846$);
  - $G(2/5) = 73/448$ exactly;
  - $m^{(256)}_{1,7/5} = 0.3423828$.
- **Independent $F_{\mathrm{lo}}(4/3)$** (primes $\le 2000$, $\lvert U\rvert \le 10^5$) $\approx 0.332425$, above the certified $\ge 0.332159$.
- A grid scan of $F_{\mathrm{lo}} - G$ on $[1, 1.6]$ has its minimum ($\approx 5.8\times10^{-4}$) near $\lambda = 4/3$, consistent with the "closest approach" wording.
- The $E_+(4)$ deficits are consistent (mine: $0.12074$, $0.15899$, $0.24958$, $0.35739$).

### 4.5 Track E6

**E6.1 — (1)–(4) hold** once M3, m11 and the definition are fixed.
- **(1).** I re-derived the $(m+2)$-state normalised min-plus automaton by hand (transitions as in the note). Its stationary vector is $\pi_{+1} = \frac{2^m-1}{2^{m+1}-1}$, $\pi_0 = \frac{2^{m-1}}{2^{m+1}-1}$, $\pi_{-j} = \frac{2^{m-1-j}}{2^{m+1}-1}$ and $\pi_{-m} = \frac{1}{2^{m+1}-1}$. This gives $A_\infty = \frac{2^m-1}{2^{m+1}-1}$ for all $m$, not just $m \le 8$.
- **(2).** The geometric bound holds for every real $x$: no $+1$ among $\ell$ digits and no $-1$ among $\ell m$ digits places $Z_n$ in $[-2^{-\ell m}, 2^{-\ell}]$, and each $\pm$ digit blocks at most $\ell$ or $\ell m$ values of $n$. The block bound needs $h \ge 0$, which holds for $\phi \in [0, m]$ because a top-to-bottom transition from carry 1 to carry 0 costs $m$. The values used, $\phi \in \{1, \frac52, \frac72\}$, are in range.
- **Independent floors:** $3/8$, $7/16$, $7/16$, $m^{(256)}_{1,8}(\frac72) = 0.4887695$, and $m^{(2^{80})}_{1,3}(1) = 0.4634444\ldots$ (certified $\ge 0.463444$).
- **Means (finite measurement, $n \le 2\cdot10^6$, below every certified upper bound):**
  - $\mu_{1,3}(\tau_4)/3 \approx 0.45898$ ($\le 0.463097$) and $\mu_{1,3}(\tau_4)/4 \approx 0.34424$ ($\le 0.347323$);
  - $\mu_{1,6}(\tau_8)/5 \approx 0.39040$ ($\le 0.423404$);
  - $\mu_{1,8}(\tau_{16})/6 \approx 0.42193$ ($\le 0.478088$) and $\mu_{1,8}(\tau_{16})/7 \approx 0.36165$ ($\le 0.409790$).
- The $D^-$ values all come from the geometric bound at $\ell = 1$, for example $\frac12 - \frac18 - 0.347323 = 0.027677$.

**E6.2.**
- (1): see m12.
- (2), base-3 simple nonnormality: **holds with no external input.** $s_3$ is subadditive and submultiplicative, and $C_{s_3} < 2$ for all five discriminants. The Kronecker symbols at $p = 2$ were checked.
- (2), $D^+ < 1$: a sketch; see m13.
- (3): the guard is right. An odd square $W_0 = (2m_*+1)^2$ lies in $[T_02^s, (T_0+1)2^s)$, because the interval of square roots has length $\ge 2$. With positive terms, $\lfloor W_0 + \eta\rfloor = W_0$. Constants and labels: see m14.

**E6.3 — not established** (M2).

---

## 5. Independent numerical cross-checks (float; consistency checks only, not certificates)

| Claim | Certified (script) | Independent recomputation |
|---|---|---|
| E2.2 thresholds | 91.0839 / 97.0533 / 167.8120 / 175.6997 | 87.30 / 93.23 / 165.46 / 173.13 |
| E3.1 $f_6^{\mathrm{Buch}}(23)$, Richert ratio | $\ge 0.995668$, $\le 1.775494$ | 0.99713, 1.75910 |
| E4.1 $\mathbb E[P_6^{\mathrm{dec}}]$ | $\le 0.367237$ | 0.366773 |
| E4.3 $C_{\mathrm{lat}}$ | $\le 26.4411$ | 26.4310 |
| E5.2 $k_{\mathrm{req}}$ with / without NAF split | $\le 16.82466$ / $\le 16.99075$ | 16.7147 / 16.8787 |
| E5.3 $G(4/3)$, $F_{\mathrm{lo}}(4/3)$ | $\le 0.331846$, $\ge 0.332159$ | $223/672$ (exact), 0.332425 |
| E6.1 $m^{(2^{80})}_{1,3}(1)$ | $\ge 0.463444$ | $0.4634444\ldots$ (exact, independent code) |
| E2.1 $\sum_{p\ge5}p^{-2}$ | the note claims $< 0.09$ | 0.091137 (m1) |

My signed-weight routine was validated by brute force over all $3^9$ digit strings on $[-100, 100]$ for the cost pairs $(1,3)$, $(1,\frac43)$, $(1,\frac25)$ and $(1,8)$.

---

## 6. Evidence labels and benchmark discipline

- **Labels.**
  - Correctly used: *Paper proof* for E2.1–E2.3, E3.1, E3.2(1), E4.1, E4.2, E4.3(1), E5.1–E5.3, E6.1, and the base-3 simple nonnormality in E6.2(2); *Finite certificate* where `[encl]` checks exist; *External input* for the Selberg sieve and the Fundamental Lemma.
  - Required changes: M1 (four informal barriers labelled *Paper proof*); m2 (E2.1's *Finite certificate*); m6 (the Fundamental Lemma missing from E3.1's inputs); m13 (E6.2(2)'s $D^+<1$ items are sketches); m14 (E6.2(3)'s "zero external inputs" for the $9/8$ constant); M2 (E6.3).
  - `[finite]` checks are correctly isolated.
- **Benchmarks.** Track E writes only its note and script; it modifies no benchmark or registry file. The working tree does contain uncommitted edits to `docs/benchmarks/classical-constants.toml`, `docs/benchmarks/arithmetic-families.toml` and `docs/registry/GF.toml`. I inspected those diffs: they are prose `summary`/`notes`/`scope` edits from other sessions, they change **no** `status` field, and none contains Track E content. **The status of every constant in `BC-01`…`BC-50` is unchanged.**
- **Registry candidates (§7.3 of the note).** None should be registered until M1–M3 are repaired. Candidate D in particular must drop or restrict E6.3 and fix the definition of $F_{2^k,+}(\tau_r)$.
- **Cross-model review is not independent human peer review.**

---

## 7. Repair checklist

1. **M1:** Relabel E2.4(1)–(2), E3.2(3) and the barrier half of E4.3(3) as heuristic or structural remarks, or formalise and prove them.
2. **M2:** Restrict or repair E6.3 Class III (counterexample: $1+2i$). Downgrade the Class II $D^+<1$ claims and the "new consequences" unless they are proved. Fix the class precedence.
3. **M3:** Correct the definition to $F_{2^k,+}(\tau_r) = \sum_{n}\tau_{r-1}(n)/(2^{kn}+1)$ in §5.1 and E6.1(4).
4. **m1–m15:** Make the local fixes listed in §2, in particular m4 (remainder exponent), m5 ($2k/x$), m8 (choice of $D_0$ for $r \ge 7$), m9 (representation-independence of $a'_n$) and m14 (external inputs for $9/8$). Then re-run the script and confirm that the counts and pins are unchanged; none of the certified constants depends on these edits.

---

## Post-Repair Verification

**Date:** 28 November 2026. **Reviewer:** Claude Opus 5.5 (Anthropic), the same reviewer as above. I appended this section only. Every line above it is preserved byte for byte: before writing, the original 298 lines (39,347 bytes) had SHA-256 `11d3dd0002b431a48bbc7e6e7f8d7dfd7cfcaaea91e76dd1163ffb8c3e37849a`. After this append, the first 39,347 bytes of the file were compared against a scratchpad copy and match exactly. No other repository file was modified, nothing was committed, and WSL was not used.

**Re-audited targets:** [`notes/phase27/lambert-frontier-continuation.md`](../lambert-frontier-continuation.md) (now 926 lines) and [`scripts/phase27_lambert_frontier.py`](../../../scripts/phase27_lambert_frontier.py) (now 2,405 lines).

> **Cross-model review is not independent human peer review.** This verification is a second pass by the same AI model over repairs that another AI model made. It authorizes no benchmark status change (`BC-01`…`BC-50`, arithmetic families) and no registry change.

### PR.1 Verdict: **`ACCEPT`**

| Severity | Original | Remaining after repair |
|---|---|---|
| Critical | 0 | **0** |
| Major | 3 (M1–M3) | **0**: all three resolved |
| Minor | 15 (m1–m15) | **0** open: all fifteen resolved |
| New nits (non-blocking) | — | 5 (N1–N5, §PR.5) |

### PR.2 Reproduction (Windows, CPython 3.13, no WSL)

- `python -B scripts/phase27_lambert_frontier.py` exited with code **0** after **31.7 s** of wall time. This lies within the note's machine-dependent range of "~23–34 s".
- The summary line reads `15326 [exact] + 8939 [encl] = 24265 zero-float checks passed (+ 3 [finite] prefix checks)`. This matches the note's `15,326 [exact] + 8,939 [encl] = 24,265` (`+ 3 [finite]`) in both the reproduction summary (l. 5) and §7.1 (l. 900). The 12 additional checks relative to the original run (24,253) come from the new E4.3(3) Markov certificate and related assertions.
- **Pins.** I extracted all 81 distinct decimals with at least four places from the script output and searched for each in the note. 80 appear verbatim. The remaining one, `0.000004` (the E5.3 minimum corner gap), appears as $4\times10^{-6}$ (l. 670). The shared constants, the E2–E6 pins, the new Markov pins `0.372802`, `0.402440` and `0.370232`, and the five E6.1 and five E6.2 lines all agree.
- **Zero-float AST audit.** My own scratchpad AST walker found 0 float literals, 0 complex literals and 0 `float()`/`complex()` calls. The only `math.*` uses are integer-valued: `prod` (2), `isqrt` (2), `factorial` (5), `comb` (15) and `gcd` (1). The only imports are `ast`, `math`, `sys` and `fractions`. The script's embedded `ast_zero_float_audit()` also passed.

### PR.3 Major findings

| ID | Status | Verification |
|---|---|---|
| **M1** | **Resolved** | **(a)** E2.4(1) is now **Proposition E2.4**, a precise statement: every single-source triangular CRT left-isolation scheme at height $R$ satisfies $\log M_0 \ge \frac{1-o(1)}{k}R^2\log R$. I re-derived the proof. For $s \ne s_p^*$, $v_2(a_p(s)+1) \ge b$ forces $p^{2^b-1} \mid (s - s_p^*)$, so the off-peak contribution is $O(S\log\log S)$ and $T_0 \ge \frac{1-o(1)}{2k}R^2$. Then $v_p(M_0) \ge 2^{b_p}-1$, and the Chebyshev count of pairs $(p,j)$ with $2^j\log p \le \log Y_\delta$ is $\le(\delta/2+o(1))T_0$. The constant $1/k$ is correct. **(b)** Remarks E2.4a–b are labelled "Structural / heuristic diagnosis — NOT `Paper proof`". E2.4a explicitly disclaims non-CRT methods. **(c)** Remark E3.2a now uses a fair coin $\eta$: $X_0 = 2\lfloor Z_0/2\rfloor+\eta$ and $X_d = 2\lfloor Z_d/2\rfloor + 1-\eta$. Each coordinate has exact marginal parity equidistribution $\mathbb E[(-1)^{X_j}]=0$, so the model no longer contradicts Halász's theorem. $X_d - X_0$ is odd for both values of $\eta$, so there are zero solutions and `PUB(C)` holds trivially. The model-versus-arithmetic caveat (non-stationarity, plus the stationary odd-shift variant) is stated, and the remark is labelled heuristic. The script's §2.3 check covers both values of $\eta$. **(d)** E4.3(3) now constructs an explicit chain. I checked the following by hand: $P(\mathtt 0\to\mathtt A) = e^{1/2}-1$ and $P(\mathtt 0\to\mathtt 0) = 2-e^{1/2} > 0$; $\pi(\mathtt 0) = e^{-1/2}$; $\lambda_2 = 1-e^{1/2} \approx -0.6487$. The exact marginal is $\mathrm{Pois}(\boldsymbol\lambda)$, and the pair limits are $\pi(\mathtt A)^2\,\mathbb E[N_{r_1}\mid\mathtt A]\,\mathbb E[N_{r_2}\mid\mathtt A] = \nu(r_1)\nu(r_2)/4$. The five admissible 3-patterns and their weights match the script's formula: $(2-e^{1/2})p_{\mathrm{act}}$ for $(\mathtt A00)$ and $(00\mathtt A)$, $p_{\mathrm{act}}$ for $(0\mathtt A0)$, and $e^{1/2}p_{\mathrm{act}}^2 = p_{\mathrm{act}}(e^{1/2}-1)$ for $(\mathtt A0\mathtt A)$. Because adjacent columns are never both active, the $\Psi_{2,\mathrm{adj}}$ reduction to $\sum_a p_{\mathrm{act}}q(a)S(a)$ with $S(a)\ge0$ is valid. All directed roundings are in the safe direction ($p_{00}^{\mathrm{lo}}$, $1/e^{-1/2}_{\mathrm{hi}}$, and truncated nonnegative Poisson sums with lower bounds on $\nu$). **Independent float brute force** over all 3-step state and residue patterns gives $\mathbb E[R_3/8] \approx 0.373337$ and $\mathbb E[\Psi_{2,\mathrm{adj}}] \approx 0.402935$, above the certified $\ge 0.372802$ and $\ge 0.402440$, and both above $t_3 \le 0.370232$. The closing claim is now a precise statement about this explicit model. |
| **M2** | **Resolved** | **(a)** E6.3 now classifies by torsion modulo $\langle b\rangle$, with the strict precedence Class I $\succ$ II $\succ$ III, so the classes are disjoint and exhaustive. The false "equal absolute values" lemma is gone, and $1+2i$ is explicitly placed in Class III. **Class III proof re-derived.** The proof writes $\Lambda = \mathrm{Tr}(c\,\cdot)$, groups embeddings modulo $\mu_L$, and fixes a nonvanishing coefficient class $C_{\mathcal C_0}(\mathbf r^*)$; this is possible because monomials span $K_f$. Bounded $w_{b,\pm}$ then gives an $S$-unit equation; S contains $b$, the conjugates of the $\alpha_j$, the coefficients and the digits. A minimal vanishing subsum containing $\mathcal C_0$ exists. Evertse 1984 (Thm 1) makes each ratio finitely valued. In Case A, Kronecker supplies $v\in S$ with $\log\lvert\beta_{j_0}\rvert_v \ne 0$. In Case B, $\Phi(\sigma(\alpha_{j^*}))$ and $\Phi(b)$ are $\mathbb R$-independent: a finite place above $b$ forces a rational ratio, which leads to a contradiction. Either way $\mathbf k(n)$ is confined to finitely many affine hyperplanes. Halász gives positive density of $\mathcal E(\mathbf r^*)$. The case $t\ne0$ uses non-vanishing of Dirichlet/Hecke L-functions on $\Re s = 1$ (via Brauer for Chebotarev partitions); the case $t = 0$ uses some $\delta_j > 0$. Fejér plus Halász plus dominated convergence give zero density for each hyperplane. This is correct with the stated external inputs. **(b)** Class II boundedness and base-$b$ nonnormality are self-contained. I checked the factorisation $f(t) = b^{m(t)}\beta(t)$ with $\beta$ in a finite set, the $b$-scale invariance, the convergence of the series over squarefull and exceptional parts, and $D^-(x;b) \ge 1-2b^{-2}-2\overline w_{b,\pm}(x)$ from $s_{n+1} = s_{n+2} = 0 \Rightarrow \lvert Z_n\rvert \le b^{-2}$. The unproved signed $D^+<1$ claims ($L_{-,+}(2^k)$ and the signed unitary series) now sit only in **Remark E6.3a**, labelled "Proof sketches — NOT `Paper proof`", which explicitly records the odd-unit-mark obstruction. A grep finds no residual "even faster" or "verbatim E5.2" claims. The unitary alternating-divisor collapse to $E^*_{\mathrm{odd}}(2^k)$ is correct. **(c)** The precedence is stated (l. 814, 827). |
| **M3** | **Resolved** | $F_{2^k,+}(\tau_r) = \sum_{n\ge1}\tau_{r-1}(n)/(2^{kn}+1)$ now appears without $(-1)^{n-1}$ in the results table (l. 27), the §5.1 introduction (l. 680), the E6.1(4) definition (l. 697) and Candidate D (l. 926). It matches the coefficient formula and `GF-44`. The only remaining $(-1)^{n-1}$ (l. 865) belongs to the unrelated term-alternating series $\widetilde E^*_{\mathrm{alt}}$ in Remark E6.3a, where it is intended. |

### PR.4 Minor findings

| ID | Status | Evidence |
|---|---|---|
| m1 | Resolved | l. 126 now reads $\le (0.0912+o(1))T' < 0.092T'$, with $\sum_{p\ge5}p^{-2} = 0.091137\ldots$. l. 148 carries the $0.092T'$ exception count, leaving $\ge \frac45T'$ survivors. |
| m2 | Resolved | E2.1 is labelled "Paper proof (with finite sanity checks)" (l. 15, 69). The $+5$ large-prime offset $\omega(v_j) \le \omega_Y^*(v_j)+5$ is explicit (l. 131, 139–140). $10(\log L)^2 < L$ is stated as analytic and only sanity-checked. |
| m3 | Resolved | (a) The $W=1$ target set $\mathcal P_1$ (with $3\nmid m$, $\delta_1 = 3/\pi^2$) is stated, together with the note that $4/\pi^2$ would give lower thresholds (l. 187, 200). (b) The truncation $\widetilde{\mathcal P}_W$ at $p\le p_1$ gives $\mathcal P_W\cap\mathcal G = \widetilde{\mathcal P}_W\cap\mathcal G$ and independence (l. 208). (c) Part (2) now asserts only $\liminf>0$ (l. 186, 220). (d) The "at most 2" remark is added. (e) A grep finds no priority wording. |
| m4 | Resolved | $D_p = T/(p(\log T)^{30})$. The remainder is $\le\sum 18^{\omega(d)} \ll D_p(\log D_p)^{17} \le T/(p(\log T)^{13})$; summed over $p$, this is $o(TV(z))$. The parameter $s_p = (1-\alpha)u - o(1)$ is unchanged (l. 345, 350). |
| m5 | Resolved | The lemma is now $1-\sigma_k(x) \le \frac{2k}{x}(1-\sigma_k(x-2))$, via $\ln(1+2/x) \le 2/x$, and is applied only at $x\ge38$ with factor $\le 6/19$. Plain monotonicity is used on the first block (l. 361–363). |
| m6 | Resolved | (a) The Fundamental Lemma (HR Thm 2.5) is listed in E3.1's statement, the results table and the input table (l. 19, 299, 883). (b) $b_i \equiv P_i^{-1}$. (c) The scaled structural model with $\lvert S_i\rvert = i$ is described as a supplementary check, and the algebraic argument is said to cover all $p$. (d) The $\lfloor 320/171\rfloor$ notation is gone; the text now reads "$\ge 1.871345 - o(1)$" and "$< 1.871345 < \frac{320}{171}$". (e) The upper bound is now cited as Halberstam–Richert Thm 7.1, the $\kappa$-dimensional Selberg bound with $1/\sigma_\kappa$. I did not re-pin the *Opera de Cribro* theorem number (N5). |
| m7 | Resolved | "Weaker (averaged, single-subsequence) sufficient criterion" is used throughout. The collision-column multiplicity step is written out: the largest arrival is excluded, $\#\le r^*_c-1$, and the carry bound comes from `GF-41` Thm 4.1(d) (l. 407–411). |
| m8 | Resolved | $D_0 = \lceil(2^{r+1}L+\max h_i)/k\rceil$. The multiplicity $(\log M/k)^{r-1}$ is included, and the tail is $O(M(\log M)^{r-2^{r+1}\ln2}) = o(M)$ for every $r\ge2$. E4.3(2) is labelled a proof sketch (l. 497, 527). |
| m9 | Resolved | Representation-independence is stated and correct: $Y_n \equiv 2^nx \pmod 1$, $a'_n = 2\varepsilon_{n-1}-\varepsilon_n$ (l. 622). The list $15,17,\ldots,31$ now includes 21 and 29; I checked that every odd $U\in[15,31]$ satisfies $U > 8w_\pm(U)-7$. The thin no-split margin is flagged (l. 607). |
| m10 | Resolved | "Sharp" is removed, $L\le6$ is not claimed, and attainment of the floor is credited to `GF-51` at $\lambda=1$ (l. 655). The $(0,c_-)$ endpoint is handled explicitly: $m^{(128)}_{0,1} = 0 < \frac1{12}$, which I verified. The tail $\lambda\ge4$ now uses $G \le \frac12$ from pure binary paths. The conclusion is phrased as a limitation of the termwise bound against this floor. |
| m11 | Resolved | The carry-merging lemma is added; the merge steps lower the cost by $1$, $\lambda$ and $1+\lambda$ respectively, so subadditivity follows. The submultiplicativity inequality $C(M) \le (n_++mn_-)(n'_++mn'_-)$ uses $m^2\ge1$, which I checked. The bad non-dyadicity argument is replaced by the correct observation that dyadic numbers are trivially nonnormal. `GF-44`'s stronger $D^-\ge0.048572$ for $F_{16,+}(\tau_4)$ is credited (l. 27, 699, 909, 926). |
| m12 | Resolved | (a) Ramified primes ($=2$) are noted. (b) The criterion is now multiplicative independence via $b = b_0^t$. The equation $b_0^u(b_0^{v-u}-1) = 2$ has only the solutions $(3,0,1)$ and $(2,1,2)$, so $(2,9)$ is correctly placed in the $3^t$ family. (c) Divergence is credited to Evertse 1984 plus Halász, and the note clarifies that Senge–Straus and Stewart concern unsigned digit sums. |
| m13 | Resolved | `GF-42` B1.3 Steps 1–4 are written out for split primes: the good set; the tail $D_0$; the $\kappa=2$ Fundamental Lemma at level $M^{3/8}$ with remainder $o(M)$; and $E_d^{(+)} = \frac12L + O(1)$ via Dirichlet, so that $E_{\max}/E_{\min}\to1$. Dirichlet, the Fundamental Lemma and Halász are listed as inputs for $D^+<1$ and $D^-(3^k)\to1$. Base-3 simple nonnormality remains input-free. |
| m14 | Resolved | (a, b) Two constants are now stated honestly: $\frac{4+\varepsilon}{k}$ with zero external inputs (arbitrary primes; $V_D\in\{1,2\}$, so $\mu_Y\in[L,2L]$ by Mertens), and $\frac{9/8+\varepsilon}{k}$ with Dirichlet as an external input. (c) The zones are re-tuned: $J_0 = \lceil 4\log_2\log X/k\rceil$, the Zone-2 mean of $\tau_4$ is $\ll(\log X)^3$ against $(\log X)^{-4}$, Zone 3 uses $4^{T_{\mathrm{pr}}}$ with $J_1 = \lceil 3R^2/k^2\rceil$, and the far tail is handled. Disjunctive nonnormality with zero inputs remains valid, because `GF-51` C5.2(2) simple nonnormality is itself input-free (I checked `GF-51` l. 560). See also N1. |
| m15 | Resolved | The docstring now says "$C_{\mathrm{lat}} = 27$" and "$> 6.6\times$". The comment says $r_1 = 5$ (script l. 1446). A grep finds no "28", "6.4" or "$r_1 = 4$". The runtime is quoted as machine-dependent, "~23–34 s". |

### PR.5 New non-blocking nits (none affects a certified constant or a stated conclusion)

- **N1 (E6.2(3), zero-input variant, l. 797–798).** The $r$ "arbitrary" primes in $\mathcal P_0$ may be split, with $V_D = 2$, so $V_D(P_0)$ can reach $2r \approx 8\delta L$. With $R = \lfloor\mu_Y+5\delta L\rfloor + B_W + 4$, the left-isolation margin $R - V_D(P_0) - V_D(u(t))$ can then fall to about $B_W - 4\delta L$. Fix: take $R := \lfloor\mu_Y + 9\delta L\rfloor + B_W + 4$, or define $R$ from the realised $V_D(P_0)$, since the planted primes are explicit. This changes $T_{\mathrm{pr}}$ only by a factor $1+O(\delta)$, so the constant $\frac{4+\varepsilon}{k}$ is unchanged. The Dirichlet variant, which plants split primes with $V_D(P_0) = 4\delta L$ exactly, is already correct.
- **N2 (E6.3 Class II wording, l. 816).** Read literally as a subset of $\mathbb C$, "$\alpha_j\in\mu_K\cdot b^{\mathbb Q_{\ge0}}$" is narrower than the stated equivalent "$\alpha_j^{e_j}\in\mu_K b^{\mathbb Z_{\ge0}}$". Example: $K = \mathbb Q(\sqrt{-2})$, $b = 2$, $\alpha = \sqrt{-2}$, where $\alpha^2 = -2$ but $i\notin K$. The proofs use the torsion form throughout, so define the class by that form.
- **N3 (E6.3 Class III Step 3, l. 857–858).** The text writes "$a_{j^*}\not\equiv0$" and "$v_{j^*}\ne0$". The hyperplanes from Case A have a nonzero coordinate $j_0$ that need not equal $j^*$. The Halász/Fejér argument works for any coordinate, since every $\delta_j > 0$, so "some $j$" should replace $j^*$.
- **N4 (E2.1 title, l. 69).** "Sharp" is justified only within single-source triangular CRT schemes (Prop E2.4), as Remark E2.4a says. "Sharp within single-source CRT planting" would be more precise.
- **N5 (citation).** I did not independently confirm the *Opera de Cribro* Ch. 7 theorem number for the $\kappa$-dimensional $1/\sigma_\kappa$ upper bound. The Halberstam–Richert Thm 7.1 citation is the appropriate statement.

### PR.6 Evidence discipline and benchmarks

- Every informal item is now labelled and excluded from the registry `Paper proof` scope: Remarks E2.4a–b, Remark E3.2a, Proof sketch E4.3(2) and Remark E6.3a (l. 922).
- The external-input table (§6.2) matches the theorem statements, including the Fundamental Lemma for E3.1, Dirichlet for the $9/8$ constant, and Evertse, Halász and L-function non-vanishing for Class III.
- `[finite]` checks remain segregated.
- Track E still modifies no benchmark or registry file. **The status of every constant in `BC-01`…`BC-50` is unchanged.**
- Registry candidates A–D (§7.3) are now consistent with the repaired statements. Registering them still requires the repository's normal registry procedure and is not authorized by this review.
- **Cross-model review is not independent human peer review.**
