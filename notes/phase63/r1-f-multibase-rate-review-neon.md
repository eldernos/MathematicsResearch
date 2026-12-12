# Cross-Provider Adversarial Audit: Phase 63 Wave I Lane F (`R1-F-MultiBaseRate-Neon`)

- **Audit Lane:** `R1-F-MultiBaseRate-Neon` (Phase 63, Wave I, Lane F cross-provider review)
- **Reviewer Model / Provider:** Gemini 4 Neon (XHigh) via Antigravity
- **Date:** 2026-12-12
- **Repository / Branch / HEAD:** `eldernos/MathematicsResearch`, branch `research/phase-63-classical-digit-distribution`, commit `03e83e6d96c58511c3ecadd76b2fac546b3adad3`
- **Verdict:** **Accept with minor fixes**
- **Disclaimer:** Cross-provider AI review is internal review, not independent human peer review.

---

## 1. Audited Targets and Integrity Hashes

Both audited files were verified read-only (untouched), pure LF (`0` CR bytes, trailing LF), and hash-checked before and after replay:

| Target File | Bytes | CR Bytes | Ends LF | SHA-256 |
|---|---:|---:|---|---|
| `notes/phase63/w1-f-multibase-rate-astra.md` | 41,808 | 0 | Yes | `aae2eb5ce7bbd00a8c46ec1cc975ca36f63637ae95adf53d60ee2cb422bbb258` |
| `scripts/phase63_w1_f_multibase_rate_astra.py` | 16,033 | 0 | Yes | `3c241f499fdeaa9000339e0664b14d5b593c34a616fedbc00ec6b81eb761c0e5` |

The script length (`16,033`) and SHA-256 match the receipt table in `w1-f-multibase-rate-astra.md` §9 verbatim.

---

## 2. Executive Verdict Summary

**Verdict: Accept with minor fixes.**
- **Critical findings:** 0
- **Major findings:** 0
- **Minor findings:** 4
- **Nits:** 2

The core mathematical result—establishing for **every** irrational $x$ (including Liouville numbers) the explicit bounds
$$\liminf_{N\to\infty}\frac{M_{\{2,3\}}(x,N)}{\log\log N}\ge\frac{1}{320(\log 2)(\log 6)^2},\qquad \limsup_{N\to\infty}\frac{M_{\{6,12\}}(x,N)}{\log\log N}\ge\frac{1}{320(\log 2)(\log 6)(\log 72)},$$
the general $\gcd(B)=1$ (eventual) and independent-pair (cofinal) dichotomies at scale $\log\log N$, the refutation of the literal printed inference on p. 944 of Bugeaud (2012) while preserving Theorem 2.3, the common-prime trough construction, the clipped-union discrepancy packing bound (11), the rational grid bound, and the conditional all-horizon extension—**survives an ultra-skeptical line-by-line audit**. In particular, the Evertse–Ferretti (2013) interval theorem + Lemma 15.3 specialization genuinely eliminates the unknown-height exceptional-subspace obstruction, and the sorted-multiset profile counting genuinely eliminates the $J!$ factor that would otherwise degrade $\log\log N$ to $\log\log N/\log\log\log N$. The four minor findings are non-blocking expository clarifications and verification-boundary notes.

---

## 3. Itemized Findings

### Critical Findings
None.

### Major Findings
None.

### Minor Findings

1. **[Minor — §7 lines 230, 251, 253] Explicit dismissal of prime-power winning orientations in Reverse.**
   - *Observation:* In §3 (line 106), the note correctly observes that if the winning base $d$ in (5) is a prime power $d = p^e$, then $v_p(r_d) \ge e\sigma n \ge e$ at large depth contradicts $d \nmid r_d$ in (4). However, §7 lines 230 ("One independent pair"), 251 ("The grid question"), and 253 ("Conditional extension") pass directly from selecting the larger true-scale orientation to invoking the reverse windows without explicitly recalling that §3 rules out any prime-power winning orientation at large depth (relevant for non-coprime independent pairs containing a prime power, such as $\{2, 6\}$ or $\{4, 6\}$).
   - *Mathematical impact:* None—at large depths ($n \ge 1/\sigma$), a prime-power base cannot win the orientation in an equality of cuts, so the winning orientation on all sufficiently large equality scales is automatically composite with at least two distinct prime factors (and in the rational grid question, the prime-power winning case is vacuously empty for large $q$).
   - *Suggested fix:* Add a brief parenthetical reminder at lines 230, 251, and 253 citing §3 ("a prime-power base cannot win at large depth by §3").

2. **[Minor — §3 lines 95–105] Explicit $n \ge 1$ and $r_f > 0$ precondition before taking valuations in (5).**
   - *Observation:* Line 95 states $r_d \equiv a_{n+1} - a_n \ne 0 \pmod d$ and line 97 notes that before any change the depth is $0$ (where $a_n$ is undefined and $r_d = a_1$ can be $0$). Eq. (5) takes $v_p$ after cross-multiplying (4) and uses $v_p(r_f) \ge 0$, which requires $r_d, r_f \neq 0$ (and later §5 reverse uses $n \ge 1$ for $d \nmid z_0$).
   - *Mathematical impact:* None—for irrationals both true depths tend to $\infty$ as $U \to \infty$ (and $e^{-U} < x$ forces $P_d(U) > 0$), and for rationals $x \in (0,1)$ with reduced denominator $q > \max(b-1, c-1)$ both minimal depths are $\ge 1$.
   - *Suggested fix:* State explicitly in §3 before (5) that $U$ is large enough (or $n, m' \ge 1$, $P_d(U) > 0$) so that $r_d, r_f \ge 1$ and (4) holds at $n$.

3. **[Minor — §5 lines 131–137 & §6 line 211] Explicit $B \to \{b, c\}$ restriction in Forward when $|B| \ge 3$.**
   - *Observation:* Line 131 defines a bad window via $< J$ marks summed over "the allowed bases", line 135 finds an empty odd box and chooses an independent pair $\{b, c\}$ with distinct cuts at its left endpoint $U$, and line 137 switches to grouping "For each of the two bases" to get $\le J - 1$ groups; line 211 then multiplies the per-pair exception count by $|B|^2$.
   - *Mathematical impact:* None—when "allowed bases" is all of $B$, a bad window for $B$ has an odd box empty across all of $B$ (hence across $\{b, c\}$) and has $< J$ $s$-separated marks across $B$ (hence $< J$ across $\{b, c\}$ in $(U, 5T]$), and taking a union over $\binom{|B|}{2} < |B|^2$ fixed-order independent pairs yields the claimed $|B|^2 2^{HJ}$ bound.
   - *Suggested fix:* Add one phrase at line 135 explicitly stating that "allowed bases" is $B$ in the $\gcd(B) = 1$ branch, so both the empty-box property and the $< J$ selection cap restrict from $B$ to the selected pair $\{b, c\}$.

4. **[Minor — §9 lines 286–291 & §2 lines 57–83] Minor precision notes on verifier subset coverage and ResearchGate 403 audit boundary.**
   - *Observation (a):* In `scripts/phase63_w1_f_multibase_rate_astra.py:274`, `test_forward()` runs `subset_test([z0] + entries)` only on the 6 cases where `(b, c) == (2, 3)` and `z0 != 0` and `t >= 9` (not on all 36 forward rational vectors, since small `t` without merging does not meet (7)). Also, `audit()` syntactically checks literal unary-minus powers (`2**-1`) rather than dynamic negative exponents (consistent with its docstring "Syntactic guard for this closed source, not a sandbox", and independently verified to have zero negative exponents at runtime).
   - *Observation (b):* For Yaroshevskaya Y1 and Y2, direct HTTP fetches to ResearchGate return 403, so this reviewer independently verified DataCite, OpenAlex, and public search excerpts (confirming DOIs, dates, Section 6 scope, and Question 8.5), but could not independently byte-inspect internal page numbers (`p. 47`, `p. 55`, `p. 95`), exact Phoenix timestamps, Y2 Proposition 6.23 / 6.25 / 6.27 proof text, or the zero-match search for `"discrepancy"` inside the ResearchGate PDFs. Because Y1/Y2 are not used as lemmas and priority is strictly withheld, this does not weaken any theorem in the note.
   - *Suggested fix:* Mention in §9 line 289 that forward `subset_test` covers the 6 `(2, 3)` cases at $t \ge 9$.

### Nits

1. **[Nit — §7 line 253]** In the conditional extension, `retaining (1/2 + o(1))\ell/\log(D+1) windows after exceptions` uses `+ o(1)` for a lower bound, whereas `(1/(2\nu) - o(1))\ell/\log(D+1)` three sentences later uses `- o(1)`. Using `- o(1)` in both places is cleaner.
2. **[Nit — §1 line 23]** "At any prescribed large $N$, a sufficiently small positive irrational puts all $N$ points in all bases arbitrarily close to zero, giving $G_d \le 1 + o(1)$ there." In fact, choosing $0 < x < \varepsilon / (N P^N)$ places all $N$ points in $[0, \varepsilon/N)$, giving $G_d \le \varepsilon$ (arbitrarily close to $0$), which is even stronger than $1 + o(1)$.

---

## 4. Detailed Audit Against Mandatory Checklist

### 4.1 Audit of the $\gg \log\log N$ Rate and the Evertse–Ferretti Height-Trap Check

#### A. Evertse–Ferretti (2013) primary-text verification and height-trap check
The Annals of Mathematics PDF (`https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf`, 889,222 bytes, 78 pages) was fetched in memory and checked directly against §4:
- **PDF SHA-256:** `d6caa03fa7a17e162a5843c1152b2dd7b65bf3f5510b8c5fa56cec6c57812937` — exact match with §9 line 306.
- **Exact hypothesis check against EF §1 (1.3), (1.5)–(1.7), Theorem 1.2 (pp. 514–516), Theorem 2.3 (p. 522), Lemma 15.2–15.3 (pp. 566–568), and §18 proof (pp. 585–587):**
  - Ground field $K = \mathbb Q$, normalized places $|\cdot|_\infty$ and $|p|_p = p^{-1}$: matches EF §1.1.
  - Dimension $m \ge 2$ (EF's $n \ge 2$): both Forward and Reverse exclude $m = 1$ (Forward: $|z_0| \ge e^{-3T}$ vs $|z_0 + \sum z_g| < 2Le^{-5T}$ with $e^{2T} > 2L$; Reverse: $|z_0| < de^T < e^{2T}$ vs $p^{e(h+1)} > e^{2T}$). EF §18 (pp. 585–586) explicitly handles both $n - k \ge 2$ and $n - k = 1$, so $m = 2$ has no gap.
  - Linear forms (1.6) & (15.7): at every place $v \in M_{\mathbb Q}$, the $m$ forms are linearly independent and belong to $\{X_0, \dots, X_{m-1}, \sum_{i=0}^{m-1} X_i\}$ (replacing $X_0$ by $\sum X_i$ only at $\infty$ in Forward and only at $p$ in Reverse). Every $m \times m$ determinant of distinct forms from this set is $\pm 1$, giving $\Delta_L = 1$, $H_L = 1$, $r = m + 1 \le R = 2m$, and $C_0 = \max(H_L^{1/R}, m^{1/\delta}) = m^{1/\delta}$.
  - Place set $|S|$: EF Theorem 1.2 / 2.3 has **no dependence on $|S|$** (only on $m$, $\delta$, and the bound $R = 2m$ on distinct forms across all places); moreover, $S$ is fixed by the pair/base here.
  - Weights (1.5): $c_{iv} = (b_{iv} - \mu_v)/C$ with $\mu_v = m^{-1}\sum_i b_{iv}$ and $C = 4(D+1)$ satisfy $\sum_{i=0}^{m-1} c_{iv} = 0$ for every $v \in S$ and $c_{iv} = 0$ for $v \notin S$. Independently checked $\sum_{v\in S} \max_i c_{iv} \le \frac{3D+4}{4D+4} < 1$ in Forward and $\le \frac{2D+2}{4D+4} = \frac{1}{2} \le 1$ in Reverse for every $D \ge 5$, $J \ge 2$, $2 \le m \le J$.
  - Exponent $\delta = 1/(2Cm) \in (0, 1/96] \subset (0, 1]$ and $Q = e^{CT}$: verified $H_Q(z) \le \exp(T \sum_{v \in S} \mu_v) \le \exp(-5T/(8m)) < \exp(-T/(2m)) = Q^{-\delta}$ (using $\max_i |z_i|_v \le 1$ for every $v \notin S$: true in Forward because denominators divide $bc$-powers, and in Reverse because $z \in \mathbb Z^m$). Also verified $Q > m^{1/\delta} \iff T > 2m \log m$, easily implied by (7). No lower bound on the projective height $H(z)$ is required by EF Theorem 1.2 (and $H_Q(\alpha z) = H_Q(z)$ is scale-invariant).
  - **Height-trap elimination (CRITICAL CHECK):** Standard quantitative Subspace Theorems (like EF Theorem 1.1) output $t_3$ proper subspaces with **ineffective/unbounded coefficient heights**, blocking ultrametric subsum-exclusion arguments. EF Theorem 1.2 instead outputs **one** proper subspace $E = T(L, c)$ ($\dim E < m$, so $p = m - \dim E \ge 1$) together with at most $M_{\mathrm{EF}} = \lfloor 10^5 4^m m^{10} \delta^{-2} \log(6m/\delta) \rfloor$ intervals $[Q_i, Q_i^\omega)$ ($\omega = \delta^{-1}\log(6m)$) of ineffective location. By EF Lemma 15.3 (p. 567), (15.7) forces $E = \{z : \sum_{j \in I_r} z_j = 0 \text{ for } r = 1, \dots, p\}$ for $p \ge 1$ nonempty pairwise disjoint subsets $I_r \subseteq \{0, \dots, m-1\}$ (including the possibility $I_1 = \{0, \dots, m-1\}$ if $E$ is the full-sum hyperplane, or $E = \{0\}$ if $p = m$). Every nonzero vector $z$ with **no nonempty zero subsum** lies strictly outside $E$, with zero height bound needed.
  - **No hidden point-dependence or $T_0$-dependence:** For fixed $(b, c)$ (or $(d, p)$), branch, and $J$, the systems $(m, S, L, c, \delta)$ depend only on the rounded profile $(r'_1, d'_1), \dots, (r'_{m-1}, d'_{m-1})$ with $r'_i \in \{1, 1+\eta, \dots, D\}$ ($\eta = 1/(16J)$) — never on $x$, $N$, $T_0$, $U$, $B_g$, or exact positions. Along ANY geometric progression $T_k = T_0 (D+1)^k$ (including $T_0 = \ell^2$ varying with $N$), the ratios $\log Q^{(k_{\max})} / \log Q^{(k_{\min})} = (D+1)^{k_{\max} - k_{\min}}$ cancel $T_0$ completely, so each interval $[Q_i, Q_i^\omega)$ captures at most $1 + \log\omega / \log(D+1) \le \omega$ indices $k$.
  - **Elimination of the $J!$ factor:** Permuting group coordinates $1, \dots, m-1$ preserves both $z_0 + \sum_{i=1}^{m-1} z_i$ and the non-vanishing of every nonempty subsum. Sorting groups by nondecreasing $r_g$ turns $(\Theta(J))^J$ ordered tuples into multisets of size $\le J - 1$ from at most $16DJ + 1$ grid values, bounded via stars-and-bars (with one padding symbol) by $\binom{(16D+1)J}{J-1} \le \binom{(16D+1)J+1}{J}$. Multiplying by $2^J$ base-tag assignments gives $\le 2^{(16D+3)J}$ profiles (using $\binom{n}{k} \le 2^n$ and $J \ge 1$). Combined with $M_{\mathrm{EF}} \cdot \omega \le 10^5 \cdot 576 C^4 \cdot 4^J J^{16}$ and $J \le 2^J$, total bad scales per fixed pair and branch are at most $2^{HJ}$ with $H \ge 16D + 21 + \lceil \log_2(10^5 \cdot 576 C^4) \rceil + \lceil \log_2(A+1) \rceil$. For $D = 5, C = 24, A = 32$: $10^5 \cdot 576 \cdot 24^4 = 19{,}110{,}297{,}600{,}000 \in (2^{44}, 2^{45})$, giving $H_{\min} = 80 + 21 + 45 + 6 = 152 \le 160$, confirming **$H = 160$**.

#### B. Step-by-step verification of §§3, 5, 6, 7, 8
- **§3 cuts & valuation margin:** Verified (3), (4), prime-weight advantage $\gamma$, cross-multiplication (5) giving $v_p(r_d) \ge e\sigma n$ ($\sigma = \gamma/2$) once $e\gamma n \ge 2 v_p(f-1)$, and explicit $(6, 12)$ inequalities $3^5 = 243 > 216 = 6^3$, $4^9 = 262144 > 248832 = 12^5$, $3/5 + 5/9 - 1 = 7/45 > 1/8$, giving $\gamma = 1/8$, $A = 32 \ge 4/\gamma$, $D = 5$ with $5 w_6(3) > 3 \ge 2$ and $5 w_{12}(2) > 25/9 > 2$.
- **§5 Forward merge & subsum exclusion:** Left-open right-closed odd boxes $(U, U + T/(4J)]$ align cleanly with $k > \lfloor U/\log d \rfloor \iff k\log d > U$. Merge recurrence increases $\max_g(l_g + s)$ by at most $(A+1)$ per merge over $\le J - 2$ merges from $< 2s$, yielding (8) $l_g + s \le 2(A+1)^J s \le T/(32AJ)$. Amplitude bound $1 \le |B_g| < \frac{Ld}{d-1} e^{l_g} < 2LP e^{l_g} \le \exp(l_g + s)$ holds strictly, and crucially $\log|B_g|_p \ge -\log|B_g| \ge -(l_g + s)$ holds even when $p \mid L$ or $p \mid B_g$. Unique maximum of $|z_i|_p$ at the largest-$y_g$ participating group $g$ beats: (i) earlier same-base groups by $Aw_d(p) \ge 4 > 1$; (ii) other-base groups (including position ties $y_{g'} = y_g$) by $\gamma T > (4/A)T > T/(32AJ)$; (iii) $z_0$ by $w_d(p) \frac{T}{4J} \ge \frac{T}{AJ} > \frac{T}{32AJ}$. This excludes **every** nonempty zero subsum, including the full sum $z_0 + \sum_g z_g = 0$.
- **§5 Reverse reflection & subsum exclusion:** Identity (9) expands exactly to $(d-1)\lfloor d^n x \rfloor + a_{n+1} = r_d$. With $n \ge 2/\sigma$ and $DT \le \sigma n \log d / 2$, $h = \lfloor DT/\log d \rfloor$ obeys $h < n$ and $h + 1 \le \sigma n$, giving $p^{e(h+1)} \mid (z_0 + \sum_g z_g)$ and $p^{e(h+1)} > \exp(D w_d(p) T) \ge e^{2T}$. Every group has $j_g \ge 2$, $d \nmid B_g$, and $l_g < s$, giving $\log|B_g| < 2s \ll \eta T$. Every subsum containing $z_0$ is $\equiv z_0 \not\equiv 0 \pmod d$; every subsum of groups alone divided by its smallest $d^{j_g}$ is $\equiv B_g \not\equiv 0 \pmod d$.
- **§6 Table & scaling:** Every cell in the Forward and Reverse $b_{iv}$ table was independently verified at both endpoints of $[r_g, r_g + \eta]$ (including boundary $t_g = D$), yielding row-sum totals $\le -13/8 \le -5/8$ (Forward) and $\le -5/8$ (Reverse).
- **§7 Common horizon, explicit rates, and no universal onset:**
  - Verified $2^{2HJ} \ge 128 JA(A+1)^J$ holds for all $J \ge 2, D \ge 5, A \ge 4$ from the general definition of $H$.
  - Verified the $\gcd(B) = 1$ complete-multipartite graph connectedness argument (common cuts force denominator dividing $L$, excluded once $e^{-\ell^2} < \operatorname{dist}(x, L^{-1}\mathbb Z)$; $\ge 2$ multiplicative-dependence classes give a connected graph, forcing an independent edge with distinct cuts).
  - Verified the common-horizon retention of exactly $J$ marks per good window, inter-window gap $\ge T_i \ge \ell^2 \ge 2\ell = s$, conversion to $G_d \ge K_d J_d$ (with $K_d J_d = O_B(\ell^2 \log\ell) < \ell^3 \le N d^{-K_d-2}$), explicit constants in (1), finite-quota tower bound $N_j = 2^{2^{320j+1}} \le E_{j+5}$, rational grid bound $\gg_B (\log\log q)\log\log\log q$, and conditional all-horizon extension (including that $M$ drops into $o(1)$ so the asymptotic constant depends only on $B, \nu$).
  - Verified that **no universal onset over all irrationals** is claimed or possible: at any fixed $N$, a sufficiently small positive irrational drives $G_d$ arbitrarily close to $0$ simultaneously in all bases.
- **§8 Packing bound (11) & common-prime trough:**
  - Independently verified $\|(d-1)u_{k-1}\| \ge d^{-2}$ for all $d \ge 2$ and $a_k \neq a_{k+1}$, the circular-arc reduction without assuming attainment of $D_N$, the consecutive-inside-pair anchor giving $\|(d-1)u_j\| \le dl$ for **all** inside $0 \le j < N$ (including $j = N-1$, so $k = N$ is genuinely covered), and $V_K = \sum_i \min(K, k_i - k_{i-1})$ with $K P_K \le V_K \le (2K-1)P_K + K - 1$.
  - Independently verified the common-prime trough $x = \sum_j p^{-h_j}$ ($h_1 = 4, h_{j+1} = 2^{h_j}$, $N = \lfloor h_{j+1}/(2C)\rfloor$), giving $M_B = O_B(1/\log N)$ along the troughs, the $(6, 12)$ peak-before-trough geometry ($N_{\text{peak}} = h_j \ll N_{\text{trough}} = 2^{h_j}/8$ with true depths $h_j$ in $6$ and $h_j/2$ in $12$, base $6$ winning orientation with $v_3(r_6) = h_j$), the odd-base non-collapse for $d = 3, 15$, and the common-power converse.

### 4.2 Primary-Text Literature & Priority Audit

- **Bugeaud (2012) §5 verification:** Both the published EMS PDF (`https://ems.press/content/serial-article-files/38399?nt=1`, SHA-256 `25a78d7c80b0c48107fa254b8ee31177ccc3a181a3803bc81c0341fc46a3cc25`) and the author PDF (`https://irma.math.unistra.fr/~bugeaud/travaux/BasesdiffDEF1.pdf`, SHA-256 `c41466b77811293cb0cb8b929ea3de3d4b4db878bdbd45d7b78119814ed65642`) were fetched in memory; both SHA-256 hashes match §9 line 306 verbatim.
  - Direct inspection of EMS pp. 941–944 (Author pp. 13–15) confirms every displayed formula: (5.1) $h + 1 \le \lambda(2N - n + c - 1) < h + 2$, (5.3) $r(b')^h(b'-1) = r' b^n(b-1)$, (5.4) $v_p(r) = un + \delta$ with $\delta > -\log_p b'$ (which passes when $p \mid b, p \nmid b'$ because $v_p(r') \ge 0$ and $v_p(b'-1) < \log_p b'$), and the final equal-support paragraph on EMS p. 944 (Author p. 15), which literally states: *"Looking at (5.3), we see that for at least one of the primes $p_1$ or $p_2$ we have an equality of type (5.4). Namely, there is $i \in \{1, 2\}$ and a positive integer $c$ such that $v_{p_i}(r) \ge cn$."*
  - The counterexample $b = 6, f = 12, n_i = 32 \cdot 10^{i-1}, x = \sum_i 6^{-n_i}, N = 2n_i$ genuinely satisfies every hypothesis of Bugeaud's §5 display (quiet run in base $6$ through $4n+6$, minimal depth $n$, $C = 5$, $h = \lfloor \log_{12}(6^{3n+4}) \rfloor - 1 > n$, integer $r' = 11 P \cdot 12^h / 6^n$, exact eq. (5.3)), yet $r = 5P$ with $P \equiv 1 \pmod 6$ has **$v_2(r) = v_3(r) = 0$**, directly refuting the printed p. 944 inference; moreover $12 \mid r'$ prevents reusing $r'$ at the padded depth $h$ without shortening to the true depth $n$ and re-orienting. Theorem 2.3 itself survives, and $\mathrm{DC}_d(N) \le 2\mathrm{NZ}_d(N) + 1$ holds sharply even when $\mathrm{DC}_d(N)$ reads $a_{N+1}$.
- **Yaroshevskaya Dec 2026 preprints (Y1 & Y2) & priority discipline:**
  - Independently queried DataCite and OpenAlex APIs:
    - **Y1:** DOI `10.13140/rg.2.2.14607.21924`, *Digit Changes in Several Coprime Bases: Above and at the Critical Ratio*, Irina Yaroshevskaya, DataCite created/registered `2026-12-03T16:59:45Z`, OpenAlex `W7242512896` (`publication_date: 2026-12-03`, `pdf_url: None`, `referenced_works_count: 0`).
    - **Y2:** DOI `10.13140/rg.2.2.35110.15686`, *Digit Changes at the Critical Ratio*, Irina Yaroshevskaya, DataCite created/registered `2026-12-11T03:11:55Z`, OpenAlex `W7250369335` (`publication_date: 2026-12-11`, `pdf_url: None`, `referenced_works_count: 0`).
  - Public search snippets independently confirm Y2's ResearchGate date (`5 December 2026`), Y1's critical ratio $s/(s-1)$, Y2 Section 6 dropping pairwise coprimality (Theorem 6.11, Theorem 6.19 finite irrationality exponent, Theorem 6.22 weaker Diophantine hypothesis, Theorems 6.25/6.26), and Question 8.5 verbatim (*"For multiplicatively independent bases with a common factor, is $(\mathrm{DC}_p(n) + \mathrm{DC}_q(n))/\ln n$ unbounded for every irrational number?"*).
  - Priority is **strictly and accurately withheld** (§2 line 83: *"Priority is withheld for the rate, orientation repair and discrepancy results. No exhaustive forward search or global novelty claim is made."*), and methodological overlaps (collective gcd, orientation reversal, interval counting) are credited transparently.

### 4.3 Independent Dual-Mode Replay & AST Audit

Executed on Windows with CPython 3.13.13 from `C:\Users\chaos\MathematicsResearch`:

| Command | Exit | Stdout Bytes | Stdout SHA-256 | Stderr Bytes | Stderr SHA-256 |
|---|---:|---:|---|---:|---|
| `python -I -B scripts/phase63_w1_f_multibase_rate_astra.py` | 0 | 250 | `70b1d8dec62d68ed66e4a4688d81c4e98ed7d620356af9fc3ed478644ad74f0e` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `python -I -B -O scripts/phase63_w1_f_multibase_rate_astra.py` | 0 | 250 | `70b1d8dec62d68ed66e4a4688d81c4e98ed7d620356af9fc3ed478644ad74f0e` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `python -I -B scripts/phase63_w1_f_multibase_rate_astra.py --fail` | 1 | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 550 | `e50ed9a1f4742c379b1bd432877fdf1a534c5d6b1d5e3d038c2a6982251b703f` |
| `python -I -B -O scripts/phase63_w1_f_multibase_rate_astra.py --fail` | 1 | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 550 | `e50ed9a1f4742c379b1bd432877fdf1a534c5d6b1d5e3d038c2a6982251b703f` |

- Normal and `-O` stdout are **byte-identical**, ending in `PASS 96476 checks`, matching the note's receipt (`250` bytes, exact SHA-256). Both `--fail` runs exit `1` with `Failure: requested negative control` and empty stdout.
- **Independent AST walk** of `scripts/phase63_w1_f_multibase_rate_astra.py`:
  - `float` constants/names: `0`
  - `complex` constants/names: `0`
  - `ast.Div` (true division / `/=`): `0`
  - `ast.Assert`: `0`
  - Dynamic execution (`eval`, `exec`, `compile`, `__import__`, `getattr`, `setattr`, `globals`, `locals`, `vars`): `0`
  - Imports: strictly standard library (`ast`, `fractions.Fraction`, `itertools.product`, `math.{comb, floor, gcd, lcm}`, `pathlib.Path`, `sys`)
  - All 78 `**` power expressions audited: all exponents are guaranteed nonnegative integers at runtime.
  - All 12 negative AST fixtures and live failure control pass; exact discrepancy formula `gap(x, d, N)` independently confirmed exact including tie handling.

### 4.4 Evidence Discipline Check

- **`Kernel-verified`:** Strictly confined to existing Phase 62 Lean theorems (`NormalityChecker/Phase62MultiBaseDiscrepancy.lean` lines 671, 899, 940 and `NormalityChecker/Phase62MultiBaseLimsup.lean` lines 448, 1070, 1521, 1553, 1639 — all line anchors and `normalizedGap` normalization independently verified). Zero new Lean or Lean-supported paper proofs are claimed.
- **`Paper proof`:** Clearly tagged on §§2 (Bugeaud counterexample), 3, 5, 6, 7, 8.
- **`External input`:** Evertse–Ferretti (2013) explicitly declared as the sole deep external input for (1); Bugeaud (2012) and Yaroshevskaya (2026) separated as attribution/comparison inputs.
- **`Finite certificate`:** Strictly confined to §9, with explicit statement that it neither evaluates transcendental logs nor tests the Subspace Theorem.
- **`Conditional`:** Strictly confined to the optional all-horizon extension in §7 (line 253), explicitly detached from (1).
- **`Open`:** Explicitly enumerates optimal rates, effective thresholds for every single late window by this method, and global priority.
- **Permanent benchmarks (`BC-01`–`BC-50`) & registry:** No benchmark status changes claimed; cross-model disclaimer explicitly stated.
