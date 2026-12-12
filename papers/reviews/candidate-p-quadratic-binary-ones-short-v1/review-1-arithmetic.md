# Independent Referee Report 1: Arithmetic, Proof Reconstruction & Literature Audit

- **Reviewer:** Gemini 4 Neon (Provider: Antigravity)
- **Role:** Independent Arithmetic & Literature Referee
- **Manuscript:** `papers/candidate-p-quadratic-binary-ones-short-v1/` (*Lower bounds for the number of ones in binary expansions of quadratic irrationals*)
- **Edition:** `candidate-p-quadratic-binary-ones-short-v1` v1.0 (dated 12 December 2026)
- **Date:** 2026-12-12
- **Note:** Cross-model review is not independent human peer review.

---

## Verdict

**Accept**

Every mathematical step, algebraic inequality, analytic limit, combinatorial counting bound, finite Fourier certificate calculation, Lean declaration pin, literature comparison, and packaging boundary in `candidate-p-quadratic-binary-ones-short-v1` has been independently reconstructed from scratch and verified without flaw. There are **0 Critical** findings and **0 Major** findings. Six **Minor** expository/defensive polish suggestions are logged below; none affects correctness or blocks acceptance.

---

## Findings Summary

### Critical Findings

None.

### Major Findings

None.

### Minor Findings (Optional Polish)

1. **M1 — Intermediate fraction in Proposition 5.1 packing step (`paper.tex`, lines 316–319).**
   From $\frac{3}{20}N \le 5\sqrt{3}\,L^{5/4}N^{1/4}$, direct division gives $L^{5/4} \ge \frac{3}{100\sqrt{3}}N^{3/4}$, which is then loosened to $N^{3/4}/(40\sqrt{3})$ using $\frac{3}{100} = \frac{6}{200} > \frac{5}{200} = \frac{1}{40}$ (explicitly verified in `independent_check.py`, line 67: `5*20 < 40*3`).
   - *Concrete repair:* Write "This implies $L^{5/4}\ge 3N^{3/4}/(100\sqrt3)>N^{3/4}/(40\sqrt3)$ as required" so a referee does not pause over $20\cdot 5 = 100$ vs $40$.

2. **M2 — Explicit $2N$ sum bound in the repeated-gap injection (`paper.tex`, lines 294–300).**
   The proof defines $A = E\cap[1,N]$ and $L = L(2N)$ on lines 291–292, then maps distinct $i,j$ with $i,i+h,j,j+h\in A$ to the ordered pair $(i,j+h)$ of sum $i+j+h$. Because $i\in[1,N]$ and $j+h\in[1,N]$, we indeed have $i+j+h \le 2N$, which is why the sum lands in $L(2N)$ rather than $L(N)$.
   - *Concrete repair:* Write "two different unordered representations of $i+j+h\le 2N$" on line 295 to make the appearance of $L(2N)$ immediately transparent.

3. **M3 — Dependency subscript on $O_x(1)$ under the contradiction assumption (`paper.tex`, lines 324–326, 339).**
   In §4 (line 193), the error $O_x(N^{-1/2})$ genuinely depends only on $x$ (via $B = 2\lfloor x\rfloor - s$). In §6 (lines 325–326), the constant bounding $\max_{0\le j < M}(S(j)-c\sqrt j)_+$ depends on the hypothetical eventual threshold $M$ arising from the assumed failure of Theorem B for $x$, as well as on $x$. Since $x$ and that counterexample cut are fixed throughout the contradiction, this is valid, though writing $O(1)$ (or noting that the implied constant depends on the assumed threshold) is slightly cleaner.
   - *Concrete repair:* Either drop the subscript in §6 ("$+O(1)$" / "$+O(\sqrt N)$") or note in one clause that implied constants in §6 may depend on $x$ and the assumed eventual threshold.

4. **M4 — Direct polynomial-form Lean pointer for Theorem B (`paper.tex`, line 480; `submission/alphaxiv.md`, line 13).**
   `VERIFICATION.md` (line 8) correctly pins both `irreducible_monic_quadratic_overshoot` (`Phase58SaturationEndpoint.lean#L1801`, which takes the literal irreducible polynomial $X^2 - sX + p$ hypotheses of Theorem B) and `monic_quadratic_overshoot` (`L1788`, which takes `Irrational x`, $x'<x$, $x+x'=s$, $xx'=p$). Both `paper.tex` (line 480) and `submission/alphaxiv.md` (line 13) link only `L1788`.
   - *Concrete repair:* Point line 480 of `paper.tex` (and `submission/alphaxiv.md` line 13) to `L1801` (`irreducible_monic_quadratic_overshoot`), or cite both `L1801` and `L1788`, for an exact hypothesis match with Theorem B.

5. **M5 — Explicit denominator-positivity guard for Type 1 (`independent_check.py`, line 193).**
   Line 193 computes `lo, hi = w*S/(cp(2*h)+E), w*S/(cp(2*h)-E)` after verifying `h < 16`. Since $0 \le h \le 15$, $\cos(2h\alpha) \ge \cos(15\pi/32) > 0.098$, so `cp(2*h) > 9.8e16 >> E = 100`, and `maximum()` also checks `lo <= hi`.
   - *Concrete repair:* Add `check(cp(2*h) > E, "secant denominator")` right before line 193 so denominator positivity is locally self-certifying without inspecting the magnitude of $\cos(15\pi/32)$.

6. **M6 — Link resilience for Kaneko (2012) and Machin pairing wording (`references.bib`, line 34; `paper.tex`, line 398).**
   - In `references.bib` (line 34) and `LEDGER.md` (line 32), the `pcwww.liv.ac.uk` URL for Kaneko (2012) timed out during live fetch (while the bibliographic data *Unif. Distrib. Theory* 7(2) (2012), 141–168 are verified). Consider adding a secondary archival link if desired.
   - In `paper.tex` (line 398), "by the alternating sums of lengths 16 and 17 in $\pi = 16\arctan(1/5) - 4\arctan(1/239)$" is accurate (lower bound uses $(16,17)$ and upper bound uses $(17,16)$, as implemented in `independent_check.py` lines 84–85); optionally clarify "(lengths 16 and 17 for the lower bound, reversed for the upper bound)".

---

## Complete Independent Verification Log

### 1. Algebraic Setup, Digit Indexing, Orientations, and Named Pairs (§1, §3)

- **Irreducibility, irrationality, and root ordering (`paper.tex`, lines 25–27, 115–122):**
  Let $P(X) = X^2 - sX + p \in \mathbb{Z}[X]$ be irreducible over $\mathbb{Q}$ with real roots $x' < x$. Its discriminant $\Delta = s^2 - 4p$ satisfies $\Delta > 0$ (distinct real roots) and is non-square (otherwise $(s\pm\sqrt\Delta)/2 \in \mathbb{Q}$, contradicting irreducibility). Since $s^2 \equiv 0, 1 \pmod 4$, $\Delta \equiv 0, 1 \pmod 4$; excluding the squares $1, 4$ forces $\Delta \ge 5$, hence $\sqrt\Delta > 2$. Both $x = (s+\sqrt\Delta)/2$ and $x' = (s-\sqrt\Delta)/2$ are irrational, and Vieta's identities give $x + x' = s$ and $x x' = p$.
- **Floor translation (including $x < 0$):**
  Setting $a = \lfloor x\rfloor \in \mathbb{Z}$ and $y = x - a \in (0,1)$ gives $(a+y)^2 - s(a+y) + p = 0 \iff y^2 + By = C$ with $B = 2a - s \in \mathbb{Z}$ and $C = sa - a^2 - p \in \mathbb{Z}$. Since $2x - s = \sqrt\Delta$, we have $B = 2(x - y) - s = \sqrt\Delta - 2y > 2 - 2 = 0$, so $B \ge 1$. Then $C = y(y + B) > 0$, so $C \ge 1$. This relies only on $y \in (0,1)$ and $\Delta \ge 5$, so it holds verbatim when $x < 0$ (verified on e.g. $s = -5, p = 5, \Delta = 5, x \approx -1.382, a = -2, B = 1, C = 1$).
- **Digit indexing and word-count normalization (`paper.tex`, lines 28–35):**
  For any real $z$, writing $2^{j-1}z = m + r$ with $m = \lfloor 2^{j-1}z\rfloor \in \mathbb{Z}$ and $r = \{2^{j-1}z\} \in [0,1)$ gives $\lfloor 2^j z\rfloor = 2m + \lfloor 2r\rfloor$, so $a_j(z) = \lfloor 2^j z\rfloor - 2\lfloor 2^{j-1}z\rfloor = \lfloor 2\{2^{j-1}z\}\rfloor \in \{0,1\}$ for every $j \ge 1$ (valid identically for $z < 0$; the integer part $\lfloor z\rfloor$ cancels out). Telescoping $\sum_{j=1}^N a_j(z)2^{-j} = \lfloor 2^N z\rfloor 2^{-N} - \lfloor z\rfloor \to z - \lfloor z\rfloor$ gives $z = \lfloor z\rfloor + \sum_{j\ge 1} a_j(z)2^{-j}$. One-letter word starts $0 \le n < N$ read $a_{n+1}(z)$, indexing positions $1 \le j \le N$ with raw count $C_1(N;z)$ (no $1/N$ factor).
- **Both orientations (`paper.tex`, lines 129–134):**
  Since $x' = s - x = (s - a - 1) + (1 - y)$ with $0 < 1-y < 1$, we have $\lfloor x'\rfloor = s - a - 1$ and $\{x'\} = 1 - y$. Because $2^n y \notin \mathbb{Z}$ for every $n \ge 0$, $\lfloor 2^n(1-y)\rfloor = 2^n + \lfloor -2^n y\rfloor = 2^n - 1 - \lfloor 2^n y\rfloor$ (holds at $n=0$: $0 = 1 - 1 - 0$). Differencing gives $a_j(x') = 1 - a_j(x)$ for all $j \ge 1$, so $C_0(N;x') = C_1(N;x)$ at every cut $N \ge 1$. For the opposite orientation (ones of $x'$, equivalently zeros of $x$), setting $y' = 1 - y$ gives $(1-y')^2 + B(1-y') = C \iff y'^2 - (B+2)y' = C - B - 1 < 0$; the negative linear coefficient $-(B+2)$ breaks the positivity of the carry tails $T_n$, so that orientation is genuinely excluded.
- **Explicit arithmetic for the two named conjugate pairs (`paper.tex`, lines 123–127):**
  - $(\sqrt2, -\sqrt2)$: $\sqrt2 > -\sqrt2$, $s = 0$, $p = -2$, $\Delta = 8$ (non-square, irreducible), $\lfloor\sqrt2\rfloor = 1$, $\lfloor-\sqrt2\rfloor = -2$, $\{-\sqrt2\} = 2-\sqrt2 = 1-(\sqrt2-1)$, $(B, C) = (2\cdot 1 - 0, 0 - 1 - (-2)) = (2, 1)$.
  - $(\varphi, 1-\varphi)$ with $\varphi = (1+\sqrt5)/2$: $\varphi > 1-\varphi$, $\varphi^2 - \varphi - 1 = 0$, $s = 1$, $p = -1$, $\Delta = 5$ (non-square, irreducible), $\lfloor\varphi\rfloor = 1$, $\lfloor 1-\varphi\rfloor = -1$, $\{1-\varphi\} = 2-\varphi = 1-(\varphi-1)$, $(B, C) = (2\cdot 1 - 1, 1 - 1 - (-1)) = (1, 1)$.

### 2. Carry-to-Pairs Stability Lemma (Lemma 3.1, `paper.tex`, lines 136–175)

- **Ordered pairs with repetition:** $a_0 = 0$, $r_j = \sum_{i=0}^j a_i a_{j-i} = \sum_{i=1}^{j-1} a_i a_{j-i}$ for $j \ge 1$ ($r_1 = 0$). This counts ordered pairs $(i, k) \in E^2$ with $i + k = j$, including the diagonal $(j/2, j/2)$ when $j$ is even and $j/2 \in E$.
- **Positive integral carries:** Multiplying $y = \sum_{j\ge 1} a_j 2^{-j}$ gives $C = \sum_{j\ge 1}(r_j + B a_j)2^{-j}$. The tails $T_n = \sum_{h\ge 1}(r_{n+h} + B a_{n+h})2^{-h}$ satisfy $T_0 = C \in \mathbb{Z}$ and $T_n = 2T_{n-1} - r_n - B a_n \in \mathbb{Z}$ for $n \ge 1$. Since $E$ is infinite and $B \ge 1$, $T_n > 0 \implies T_n \ge 1$. Since $r_{n+h} = \sum_{i=1}^{n+h-1} a_i a_{n+h-i} \le S(n+h-1) \le S(n) + h$, we obtain $T_n \le \sum_{h\ge 1}(S(n) + h + B)2^{-h} = S(n) + B + 2$.
- **Parity & indicator sum:** For $n \ge 1$, $T_n \equiv r_n + B a_n \pmod 2$. Off-diagonal pairs in $r_n$ pair up $(i, n-i) \leftrightarrow (n-i, i)$, so $r_n \equiv \mathbf{1}_{2\mid n} a_{n/2} \pmod 2$. Hence odd $T_n$ (in particular $T_n = 1$) forces $a_n = 1$ or ($2\mid n$ and $a_{n/2} = 1$). Summing $e_n = \mathbf{1}_{\{T_n = 1\}}$ over $0 \le n \le N$ gives $\sum_{n=0}^N e_n \le e_0 + S(N) + S(\lfloor N/2\rfloor) \le 1 + 2S(N)$.
- **Interval excess & defect bounds:** With $s_n = T_n - 2 \ge -e_n$ and $h_n = (2 - r_n)_+$, we verify:
  - $r_n - 2 = 2s_{n-1} - s_n - B a_n$;
  - $s_n \ge h_n - 2e_{n-1} - e_n - B a_n$ (for $r_n \le 2$, from $s_n = h_n + 2s_{n-1} - B a_n$ and $s_{n-1} \ge -e_{n-1}$; for $r_n > 2$, from $h_n = 0$ and $s_n \ge -e_n$).
  - Summing over $I = (l, u]\cap\mathbb{Z}$ ($0 \le l \le u \le N$): $\sum_{n=l+1}^u (2s_{n-1} - s_n) = \sum_{n=l+1}^u s_n + 2(s_l - s_u)$.
  - Boundary charge: $s_l \ge -1$ and $s_u = T_u - 2 \le S(u) + B \le S(N) + B$, so $2(s_l - s_u) \ge -2(S(N) + B + 1)$.
  - Total allowance: $2\sum_{n=l}^{u-1} e_n + \sum_{n=l+1}^u e_n + 2B\sum_{n\in I} a_n + 2(S(N) + B + 1) \le 3(1 + 2S(N)) + 2B S(N) + 2S(N) + 2B + 2 = (8 + 2B)S(N) + 2B + 5 = A$.
  - Therefore $V_I - 2|I| \ge \sum_I h_n - A \ge -A$, and using $|r_n - 2| = (r_n - 2) + 2h_n$ gives $L_I = V_I - 2|I| + 2\sum_I h_n \le 3(V_I - 2|I|) + 2A$. Every constant is exact.

### 3. Eventual $\sqrt{23N/10}$ Proof & Appendix A Witness (§4, Appendix A)

- **Measure normalization and interval transfer (`paper.tex`, lines 185–197):**
  Assuming $S(N)^2 \le 23N/10 = 2(1+d)N$ ($d = 3/20$) along an unbounded sequence (dropping finitely many initial cuts with $S(N) = 0$), $\mu_N = \frac{\sqrt{1+d}}{S(N)} \sum_{i\in E\cap[1,N]} \delta_{i/N}$ has exact mass $\sqrt{1+d}$ even when $S(N)^2 < 23N/10$, and $\nu_N = \mu_N * \mu_N$ has exact mass $1+d = 23/20$ on $[0, 2]$ with pair weights $\frac{1+d}{S(N)^2} \ge \frac{1}{2N}$. For $0 \le u < v \le 1$, any $(i,k)\in E^2$ with $Nu < i+k \le Nv$ satisfies $\lfloor Nu\rfloor < i+k \le \lfloor Nv\rfloor \le N$, which automatically forces $i, k \le N-1 < N$ (zero truncation loss). Lemma 3.1 gives $\nu_N((u,v]) \ge \frac{1}{2N}(2(\lfloor Nv\rfloor - \lfloor Nu\rfloor) - A) \ge v - u - \frac{2+A}{2N} = v - u - O_x(N^{-1/2})$. Lower Riemann sums over partitions of $[0,1]$ and refinement yield $\liminf \int g\,\mathrm{d}\nu_N \ge \int_0^1 g(t)\,\mathrm{d}t$ for every continuous $g \ge 0$ on $[0,2]$.
- **272-mode compactness, functional $R$, and difference bound (1) (`paper.tex`, lines 199–218):**
  Boundedness ($|\int e^{i\theta_f t}\,\mathrm{d}\nu_N| \le 1+d$ for $1 \le f \le 272$) gives a convergent subsequence with limits $Z_f$. $R(g) = \lim\int g\,\mathrm{d}\nu_N - \int_0^1 g(t)\,\mathrm{d}t$ is positive on trigonometric polynomials nonnegative on $[0,2]$ with $R(1) = d$, so $R(H) \le d\max_{[0,2]} H$ and $|U_f| = |Z_f - z_f| \le d$ (testing $1 - \cos(\theta_f t - \arg U_f) \ge 0$). Since $|\widehat\mu_N(\theta_f)|^2 = |\int e^{i\theta_f t}\,\mathrm{d}\nu_N| = \iint_{[0,1]^2} \cos(\theta_f(u-v))\,\mathrm{d}\mu_N(u)\,\mathrm{d}\mu_N(v)$, evenness of $\cos$ and $|u-v| \le 1$ give $\sum_f D_f |Z_f| \le (1+d)\max_{0\le t\le 1}\sum_f D_f \cos(\theta_f t)$ in the limit.
- **Appendix A exactness (`paper.tex`, lines 349–470):**
  - $z_f = \int_0^1 e^{i\pi f t/16}\,\mathrm{d}t = e^{i\pi f/32}\frac{32\sin(\pi f/32)}{\pi f}$; for $32\mid f$, $z_f = 0$; for $32\nmid f$, $\sin(\pi f/32) = (-1)^{\lfloor f/32\rfloor}\sin(\pi(f\bmod 32)/32)$ gives $z_f = m e^{i\alpha\beta}$ with $\alpha = \pi/64$, $\beta = 2f + 64\lfloor f/32\rfloor$, $m > 0$.
  - Verified all six term types $k \in \{0, 1, 2, 5, 7, 8\}$ satisfy $-(D_f/w)|Z_f| \le (J/w) + (P/w)\Re(e^{-i\alpha b'} U_f)$, including when $Z_f = 0$:
    - $k=0$: $|U_f| \le d$ ($z_f = 0$).
    - $k=1$: $a = 2b$, $0 \le h < 16 \implies 0 \le 2h\alpha < \pi/2$, $|\arg Z_f - a\alpha| \le 2h\alpha \implies |Z_f| \le \frac{1}{\cos(2h\alpha)}\Re(e^{-i\alpha a} U_f)$.
    - $k=2$: $-|Z_f| \le -\Re(e^{-i\alpha(\beta - a)} Z_f) = -m\cos(\alpha a) - \Re(e^{-i\alpha(\beta - a)} U_f)$; since $|a| \le 32$, $\cos(\alpha a) \ge 0$, so replacing $m\cos(\alpha a)$ by a nonnegative lower bound yields a valid upper bound on $J/w$.
    - $k=5$: $|a - 2b| = 2(16 - h)$ in $\mathbb{Z}$ forces $h \le 16$ and $|\phi - a| \le |\phi - 2b| + |2b - a| \le 2h + 2(16 - h) = 32$ for every $\phi \in [2b - 2h, 2b + 2h]$, hence $(\phi - a)\alpha \in [-\pi/2, \pi/2]$ and $\Re(e^{-i\alpha a} U_f) \ge 0$ (boundary exact).
    - $k=7$: $2u|Z_f| \le u^2 + |m e^{i\alpha\beta} + U_f|^2 \le u^2 + m^2 + d^2 + 2m\Re(e^{-i\alpha\beta} U_f)$ with $u = a/64 > 0$, dividing by $2u$.
    - $k=8$: $-|Z_f| \le -\Re(e^{-i\alpha a} U_f)$ ($z_f = 0$).
  - **Sector covering:** For $0 \le h \le 16$, $[i, i+1]\pmod{64} \subseteq [b-h, b+h]\pmod{64} \iff (i - b + h)\bmod 64 < 2h$ (correctly rejects $h = 0$, no wrap-around ambiguity since $2h \le 32 < 64$). Deduplicating per-coordinate bitmasks preserves exactness of the $64^4$ closed-cell cover test.
  - **Cosine table & error budget:** Machin alternating sums of lengths $(16,17)$ and $(17,16)$ certify $P < Q\pi < P+1$ ($Q = 10^{18}$, $P = 3141592653589793238$), $\pi > 25/8$, and $\pi^2 < 10$. For $0 \le j \le 8M$ ($M = 4096$), $0 < \frac{j\pi}{16M} - \frac{\lfloor Pj/(16M)\rfloor}{Q} < \frac{3}{2Q} < \frac{2}{Q}$. Taylor remainder $\le (8/5)^{26}/26! < 1/Q$. In the floor recurrence $t_i = \lfloor -t_{i-2} x^2/(Q^2 i(i-1))\rfloor$, multipliers satisfy $r_2 \le 1.28$ and $r_{2k} \le (8/5)^2/12 = 16/75 < 1/4$ for $k \ge 2$, giving $|t_2 - u_2| < 1$ and $|t_{2k} - u_{2k}| < 4/3 < 2$ by induction, so total cosine error $< (2 + 1 + 16)/Q = 19/Q < 100/Q$. Splitting $c_r\cos\psi - \tilde c_r \tilde C = (c_r - \tilde c_r)\cos\psi + \tilde c_r(\cos\psi - \tilde C) \le (r - v) + 100|v|/Q$ (with $v = \lfloor Q l\rfloor/Q \le l \le c_r \le r$) and secant interpolation error $\frac{1}{8M^2}\max|W''| \le \sum \max(|l|,|r|)\frac{10 f^2}{8\cdot 16^2 M^2}$ are completely rigorous.
  - **Independent decoding & cross-check:** Decoded all 24 rows (428 terms, $k \in \{0,1,2,5,7,8\}$, $f \in [4, 272]$, $b \in [0, 60]$, $h \in [1, 16]$, $a \in [-32, 120]$, $w \in [1, 65535]$) directly from `paper.tex`. All arc/type constraints hold. An independent floating-point evaluation at $M = 16384$ gave values slightly below every exact rational upper bound in `independent_check.py`, with tightest row (row 3) at $-0.375603$ vs exact rational upper bound $-0.375585 < -0.375 = -3/8$.

### 4. Saturation Endpoint & Unconditional Growing Excess (Proposition 5.1 & Theorem B, §§5–6)

- **Abel profile & caps (`paper.tex`, lines 244–271):**
  For $0 < t < 1$, partial summation gives $|F(t)^2 - \frac{2t}{1-t}| \le (1-t)\sum_{N\ge 1} L(N)t^N = o((1-t)^{-1})$ under $L(N) = o(N)$, hence $F(t) \sim \sqrt{2/(1-t)}$. The finite Borel measures $\sigma_N = N^{-1/2}\sum_{j\in E} e^{-j/N}\delta_{e^{-j/N}}$ have bounded total masses ($\to \sqrt2$) and $k$-th moments $N^{-1/2}F(e^{-(k+1)/N}) \to \sqrt{2/(k+1)}$, matching the pushforward $\sigma$ of $\sqrt{2/\pi} e^{-v}v^{-1/2}\,\mathrm{d}v$ under $v \mapsto e^{-v}$ via $\int_0^\infty e^{-w}w^{-1/2}\,\mathrm{d}w = \sqrt\pi$. Continuous sandwiching of $t^{-1}\mathbf{1}_{[e^{-1},1]}(t)$ (zero near $0$; $\sigma(\{e^{-1}\}) = 0$) gives $S(N)/\sqrt N \to \sqrt{2/\pi}\int_0^1 v^{-1/2}\,\mathrm{d}v = \sqrt{8/\pi} = c$. Since $\pi > 25/8$, $c < 8/5$; since $\sqrt2 > 7/5$, $(2-\sqrt2)c < (3/5)(8/5) = 24/25 < 1$, so $r_j \le 1 + 2(S(j) - S(\lfloor j/2\rfloor))$ gives $\max_{j\le N} r_j \le \sqrt N$ eventually.
- **Circle energy (`paper.tex`, lines 273–288):**
  With $z = t e^{i\theta}$ and $q = t^2$, Parseval and $a_j^2 = a_j$ give $\|F(z)^2\|_1 = F(q)$; $|1-z|^2 = (1-t)^2 + 4t\sin^2(\theta/2)$ and $|\sin(\theta/2)| \ge |\theta|/\pi$ give $\|2z/(1-z)\|_1 = O(\log(1/(1-t)))$. By Parseval, $L^2 \ge L^1$, and reverse triangle inequality, $(\sum_{j\ge 1}(r_j-2)^2 q^j)^{1/2} \ge F(q) - O(\log(1/(1-t)))$, so $\liminf_{q\uparrow 1}(1-q)\sum_{j\ge 1}(r_j-2)^2 q^j \ge 2$. Partial summation then forces $\sum_{j\le N}(r_j-2)^2 \ge 19N/10$ for infinitely many $N$.
- **Shift injection with diagonal & Cauchy–Schwarz packing (`paper.tex`, lines 290–319):**
  At such an $N$ satisfying (3), $A = E\cap[1,N]$, $L = L(2N) \ge |r_1 - 2| = 2$, $D = 3\sqrt L$. For $h > 0$ and distinct $i, j$ with $i, i+h, j, j+h \in A$, the unordered multisets $\{i, j+h\}$ and $\{j, i+h\}$ are distinct (since $i \ne j$ and $h > 0$) and at most one is diagonal (since $i - j = h$ and $j - i = h$ are mutually exclusive for $h > 0$). Thus column $s = i + j + h \le 2N$ has either $4$ (no diagonal) or $3$ (one diagonal) distinct ordered representations, so $r_s \ge 3$ in all cases. For fixed $h$, $(i, j) \mapsto (i, j+h)$ is injective, and $r \le 3(r-2) = 3|r-2|$ for $r \ge 3$ gives $d_h(d_h-1) \le 3L$, hence $d_h \le 3\sqrt L = D$ (since $9L - 3\sqrt L > 3L$ for $L \ge 2$).
  With $m = 5\sqrt{D\sqrt N} > 10 > 2$, sets $A_j = \{i\in A : j-i\in A\}$ ($j \le N, r_j \ge m$) have $|A_j| = r_j$ and $|A_j \cap A_k| \le d_{k-j} \le D$ for $j < k$ (via $i \mapsto j-i$). Cauchy–Schwarz yields $T^2 \le S(N)(T + D(T/m)^2)$, and $S(N)D/m^2 = S(N)/(25\sqrt N) \le 8/125$ gives $T \le \frac{200}{117}\sqrt N < \frac{7}{4}\sqrt N$. Large columns contribute $\le \sqrt N T \le \frac{7}{4}N$ to $\sum_{j\le N}(r_j-2)^2$; small columns have $|r_j-2| \le m$ and contribute $\le mL$. Thus $\frac{3}{20}N \le mL = 5\sqrt3\,L^{5/4}N^{1/4} \implies L^{5/4} \ge \frac{3}{100\sqrt3}N^{3/4} > \frac{1}{40\sqrt3}N^{3/4} \implies L(2N) \ge \eta N^{3/5}$.
- **Unconditional discharge of saturation & contradiction at $2N$ (`paper.tex`, lines 322–347):**
  Assuming Theorem B fails gives $S(j) \le c\sqrt j + K j^{1/10}$ ($K = 1/480$) eventually, so $D_N = \max_{0\le j\le N}(S(j)-c\sqrt j)_+ \le K N^{1/10} + O(1)$. The counting measure $\mu_E$ on $[0,N]$ is stochastically dominated on initial intervals $[0,u]$ (and by left-continuity on $[0,u)$) by $\nu = D_N\delta_0 + \frac{c}{2\sqrt t}\,\mathrm{d}t$. Applying layer-cake dominance twice to $u + v \le N$ gives $V(N) \le D_N^2 + 2c\sqrt N D_N + \frac{c^2}{2}\int_0^N \sqrt{(N-t)/t}\,\mathrm{d}t = D_N^2 + 2c\sqrt N D_N + 2N$ (via $t = N\sin^2\theta$). Lemma 3.1 then gives $L(N) \le 6cKN^{3/5} + O(\sqrt N) = o(N)$, **unconditionally discharging the saturation hypothesis of Proposition 5.1** — zero unproved saturation premise remains. Evaluating at $2N$ along the Proposition 5.1 sequence gives $\eta \le 6cK\cdot 2^{3/5}$, contradicting $\eta > 1/30$ ($40^2\cdot 3 = 4800 < 4900 = 70^2$, $70^4 = 24{,}010{,}000 < 24{,}300{,}000 = 30^5$) and $6cK\cdot 2^{3/5} < 6\cdot\frac{5}{3}\cdot\frac{1}{480}\cdot\frac{8}{5} = 1/30$ ($c < 8/5 < 5/3$, $2^3\cdot 5^5 = 25{,}000 < 32{,}768 = 8^5$).
- **Asymptotic scope:** $N^{1/10}/480 \to \infty$, while $(N^{1/10}/480)/\sqrt N = N^{-2/5}/480 \to 0$. Positive lower density, existence of a density, simple normality, and larger $\limsup$ coefficients are explicitly left open (`paper.tex`, lines 50–54).

### 5. Audit of `independent_check.py`

- **AST & exactness audit:** Zero `float` literals, zero `assert` nodes (all checks use custom `check(test, message)` raising `ArithmeticError`), standard-library-only imports (`fractions.Fraction`, `math.factorial`, `math.isqrt`, `pathlib.Path`, `itertools.product`, `string`). All 7 true-division `/` expressions operate on `Fraction` operands, producing exact `Fraction` values.
- **Direct witness parsing:** `read_rows()` parses the `\begin{verbatim}...\end{verbatim}` block directly from `paper.tex` with no external or Lean imports.
- **Live execution:** Both `python -I -B` and `python -I -B -O` exited with code `0` and produced identical output matching `VERIFICATION.md` lines 63–67 byte-for-byte.
- **Root floor certification:** Lines 30–31 certify both $\lfloor 2^i x\rfloor$ and negative-input $\lfloor 2^i x'\rfloor$ via strict squared-integer inequalities without trusting `isqrt`.

### 6. Literature & Primary-Source Audit (§2, `LEDGER.md`, `references.bib`)

- **Dubickas (2019), *Appl. Anal. Discrete Math.* 13, 346–360:** Verified Theorem 1 & eq. (4) (p. 347, $\omega_1(E)^2 \ge (4/\pi)\sigma_1(E)$ for arbitrary positive support $E$), Theorem 3 (p. 348, square-free $d > 1$, $D(\sqrt d, L) > \sqrt{2L} - 2$ and $\limsup D(\sqrt d, L)/\sqrt L \ge \sqrt{8/\pi}$), and eqs. (24), (29) (leading-one indexing $d_0 = 1$). Verified the exact conversion $C_1(N; \sqrt d) = D(\sqrt d, N+\ell) - w(m)$ with $m = \lfloor\sqrt d\rfloor$, $\ell = 1 + \lfloor\log_2 m\rfloor$, giving $C_1(N;\sqrt2) = D(\sqrt2, N+1) - 1 > \sqrt{2(N+1)} - 3$, preserving $\limsup$, excluding $\varphi$ (trace $1$), and not implying an infinitely-often growing excess above $\sqrt{8N/\pi}$.
- **Vandehey (2017 preprint / 2018 print / May 2021 talk):** Directly inspected live PDFs of `s30.pdf` (*Integers* 18 (2018) A30) and `vandehey_2010518.pdf` (18 May 2021 talk). Confirmed: Theorems 1–2 in print (1.1–1.2 in arXiv:1711.01722); **Remark 1** on printed p. 6 of `s30.pdf` corresponds to **Remark 7.1** in the 2017 preprint (suggesting $\sqrt{8/\pi}$ without proof); **slide 11** of the 18 May 2021 talk literally writes `A(N) ≥ √(2.119N)(1+o(1))? (V., unpublished)`.
- **Bailey–Borwein–Crandall–Pomerance (2004), Theorem 7.1:** Verified $(1-\epsilon)(2A_D)^{-1/D}N^{1/D}$ after scaling $|y|$ to $[1,2)$; applied to $1+\{x\}\in(1,2)$ ($D=2, A_2=1$), yields any coefficient below $1/\sqrt2$.
- **Rivoal (2008), *J. Aust. Math. Soc.* 85, 95–111:** Verified class S ($y^2 + By - C = 0$ with $B, C > 0$, $B(1) = 1$) gives lower-limit coefficient $1$ (Corollary 2(i), p. 98 in print).
- **Adamczewski–Faverjon (2012), *C. R. Math.* 350, 1–4, Théorème 1:** Verified $C = (b-1)^{-1}((1-\epsilon)/(d(A_d+1)))^{1/d}$ for $0 < \epsilon \le 1/2$, specializing at $b=2, d=2, A_2=1$ to $\sqrt{1-\epsilon}/2$.
- **Bugeaud (2012), Theorem 8.5 & p. 177:** Verified effective $(1/(b-1))(n/(2(d+1)A_d))^{1/d}$ gives $1/\sqrt6$ at $b=2, d=2, A_2=1$, and ineffective Ridout remark on p. 177 gives $1-\epsilon$.
- **Kaneko (2010, Theorem 1.1; 2012, Theorems 2.1–2.2):** Verified separation of binary one-count ($=$ digit sum), digit changes ($\le 2\cdot C_1(N;x)$ inside the prefix, one-way bound), and $00$/$11$ counts (2012 Thm 2.2); verified monic $A_2 = 1$ precludes the odd-prime (2010 Thm 1.1) and odd-integer $> 1$ (2012 Thm 2.1) divisor conditions. (Live fetch of `pcwww.liv.ac.uk` for Kaneko 2012 timed out; see M6.)

### 7. Scope Boundaries, Formal Pins & Packaging Hygiene

- **Scope exclusions verified (0 leaks):** Full-directory scan confirmed zero claims or leakage of nonmonic quadratics, other radices ($b \ge 3$), ternary bounds, conditional radical results, or $\sqrt{585561}/500$ (435-leaf certificate).
- **Pinned Lean lines & SHA-256 hashes verified:** Every declaration line reference (~40 links across `paper.tex`, `VERIFICATION.md`, `LEDGER.md`, `submission/alphaxiv.md`) matched the exact declaration start in commit `3a5340bcc04018353848c9b7a4bef005eb28b91f`. Verified `paper.pdf` (8 pages, SHA-256 `04387f53b1a201c01c52d1c9166a34b3d12690dfeb894419ab0882a2ad7e3e27`) and both Phase 58 Lean blob hashes (LF and CRLF) match `VERIFICATION.md` lines 52 and 80 exactly.
- **Submission & metadata checks:**
  - `submission/abstract.txt`: **134 words** ($\le 250$), matches `metadata.toml` and `submission/alphaxiv.md` verbatim.
  - `submission/announcement.md` X draft: **244 characters** ($\le 280$).
  - `references.bib`: exact 1-to-1 match with `\cite` keys in `paper.tex` (0 uncited, 0 undefined).
  - Evidence labels: strictly from the 7 official labels (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Open`) across `paper.tex` and `VERIFICATION.md`.
  - Disclaimers & status: pending license, unreleased candidate status, overlap with P v7 and Q v4, and explicit statement that cross-model review is not independent human peer review are consistently maintained across all files.
