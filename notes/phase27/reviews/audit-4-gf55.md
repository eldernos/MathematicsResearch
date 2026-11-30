# Phase 27 Stage 0.2 — Independent Deep Mathematical Audit 4: `GF-55` ($q$-Padé Nonvanishing for Euler's Product $E_b$ and Explicit Run-Bound Transfer to $P_b = 1/E_b$)

**Audit target:**
- Primary note: `notes/phase26/classical-constants-and-nonlinear-boundaries.md` (§0, Summary table `F2.1`–`F2.5`, §2 `2.0`–`2.5`, §4.1/§4.3 $E_b$/$P_b$ rows, §5–§10)
- Companion verifier: `scripts/phase26_classical_nonlinear.py` (`section_F2`, plus `section_F4` ceiling witness)
- Registry entry: `docs/registry/GF.toml` (`GF-55`)
- Referenced dependencies spot-checked: `notes/phase23/binary-partition-and-carry-complexity.md` (`GF-32` Lemma 5.3) and `notes/phase25/partitions-and-reciprocals.md` (`GF-45` Theorems E3–E4)

**Independent verification note:** This is an independent cross-model mathematical audit (all derivations reconstructed from scratch and stress-tested by in-memory Python scripts plus full execution of `scripts/phase26_classical_nonlinear.py`). **Cross-model review is not independent human peer review.**

---

## Verdict: `VALIDATED WITH REFINEMENTS`

Every theorem statement in §2 — **Lemma 2.0**, **Theorem 2.1(1)–(4)** (including consecutive $2 \times 2$ determinant nonvanishing for **all** $b \ge 2$ and **all** $n \ge 1$), **Theorem 2.2** ($\mu(E_b) = \mu(P_b) \le 7/3$ with both explicit lower bounds), **Corollary 2.3(1)–(3)** ($L \le \frac{4}{3}N + 4.63\sqrt{N} + O_b(1)$, $\chi_N(P_b) \ge (\frac{1}{\ln(7/3)} - o(1))\ln N = (0.818\ldots - o(1))\log_2 N$, escapes, and $1 - D_N(P_b; b) \gg_b (\log N)/N$), **Proposition 2.4** ($N^2$-isolation sharpness for $b$-power denominators), **Proposition 2.5** ($\log_\lambda N + O(1)$ run-method ceiling), and **Proposition 2.6** ($b$-adic Ridout equivalence for sublinear runs) — is **mathematically true** and backed by a sound core proof and clean prior-art attribution.

No **Critical** flaws were found. Two **Major** refinements are required before publication-grade lock-in:
1. **(M1)** The proof of **Corollary 2.3** (line 258) omits the $n_A = 2$ branch (where Theorem 2.2's second bound does not apply and the asserted intermediate bound on $n_A$ is literally false at $N = 1$ for every $b \ge 3$), and `n_A` appears unquantified in Corollary 2.3(1). One sentence handling $n_A = 2$ via Theorem 2.2's first bound closes the gap completely.
2. **(M2)** The **Summary table** (`F2.5`, line 37) and **`GF-55` registry statement** (`docs/registry/GF.toml`, line 981) overstate Proposition 2.6 by asserting that *"going beyond $\log N$"* is *"equivalent"* to sublinear runs / a $b$-adic Ridout property. Proposition 2.6 itself is completely accurate (it proves only a one-way implication to $\chi_N(P_b)/\log N \to \infty$, whose converse is false in general); the summary and registry should scope the equivalence to *sublinear runs* (the uniform run-bound route of Prop. 2.5).

Five **Minor** refinements (including four non-outward enclosure checks in `scripts/phase26_classical_nonlinear.py` whose tightened outward-rounded versions all pass) are logged below.

---

## Summary of Findings

### Critical Findings
None.

### Major Findings

#### M1. Omitted $n_A = 2$ case and false intermediate inequality in the proof of Corollary 2.3
- **Location:** `notes/phase26/classical-constants-and-nonlinear-boundaries.md`, §2.3, lines 253 and 258.
- **Issue:**
  1. In Theorem 2.2 (lines 227–233), $n_A \ge 2$ is minimal with $b^{e_n} \ge 4A$, and both the explicit bound $|A E_b - B| \ge \frac{1}{6}(4A)^{-4/3} b^{-17 n_A/3 - 3}$ and the quadratic upper bound $n_A < \frac{1}{6}(1 + \sqrt{1 + 24\log_b(4A)})$ are explicitly restricted to **$n_A \ge 3$** (because minimality only forces $b^{e_{n-1}} < 4A$ when $n - 1 \ge 2$).
  2. Yet in the proof of Corollary 2.3 (line 258), stated for *every* $b \ge 2$ and $N \ge 1$, the text invokes both inequalities without splitting on $n_A = 2$:
     > *"Theorem 2.2 then gives $L \le \log_b(6(b-1)E_b) + \frac{4}{3}\log_b(4A) + \frac{17 n_A}{3} + 3$, with $\log_b(4A) \le N + 1 + \log_b(4P_b)$ and $n_A \le \frac{1}{6}(1 + \sqrt{1 + 24(N + 1 + \log_b 4P_b)})$."*
  3. At $N = 1$, $4A \le 4 b^2 P_b < b^{12} = b^{e_2}$ for **every** $b \ge 2$ (e.g. $4 \cdot 4 \cdot P_2 \approx 55.4 < 4096$; for $b = 10$, $n_A = 2$ holds for every $1 \le N \le 10$), so $n_A = 2$ always occurs.
  4. Moreover, the stated intermediate inequality $n_A \le \frac{1}{6}(1 + \sqrt{1 + 24(N + 1 + \log_b 4P_b)})$ is **false** at $N = 1$ for every $b \ge 3$:
     - $b = 3, N = 1$: RHS $= 1.7648 < 2 = n_A$;
     - $b = 5, N = 1$: RHS $= 1.5980 < 2 = n_A$;
     - $b = 10, N = 1$: RHS $= 1.5069 < 2 = n_A$.
  5. Likewise, when $n_A = 2$, Theorem 2.2's first bound gives $L \le 21 + \log_b(6(b-1)E_b)$, requiring $C_b \ge \frac{25}{3} + \log_b(6(b-1)E_b)$ for $L \le \frac{4}{3}N + \frac{17}{3}n_A + C_b$ at $N = 1$; for every $b \ge 3$ this exceeds the $n_A \ge 3$ constant $\frac{13}{3} + \log_b(6(b-1)E_b) + \frac{4}{3}\log_b(4P_b)$ (e.g. $10.068$ vs $8.454$ at $b = 3$; $10.015$ vs $6.885$ at $b = 10$).
  6. In addition, the symbol $n_A$ appears in the displayed statement of Corollary 2.3(1) (line 253) without $A$ being introduced or quantified in the statement.
- **Impact:** The *statement* of Corollary 2.3(1)–(3) remains true (since $C_b$ and $O_b(1)$ are unspecified $b$-dependent constants), and the leading $\frac{4}{3}N + \frac{17\sqrt{6}}{9}\sqrt{N} + O_b(1)$ and $\le \frac{4}{3}N + 4.63\sqrt{N} + O_b(1)$ bounds are completely correct.
- **Recommended repair:**
  - In Corollary 2.3(1), either quantify $A$ ("with $A$ from Lemma 2.0 and $n_A$ from Theorem 2.2") or move the intermediate $\frac{17}{3}n_A$ bound to the proof / explicitly state it for $n_A \ge 3$.
  - In the proof (line 258), split cleanly: *"If $n_A = 2$, the first bound of Theorem 2.2 gives $L \le 21 + \log_b(6(b-1)E_b)$, which is absorbed into $C_b$ and $O_b(1)$. If $n_A \ge 3$, the second bound of Theorem 2.2 and its bound on $n_A$ give..."*

#### M2. Overstated equivalence between "going beyond $\log N$" and the $b$-adic Ridout property in the Summary table and `GF-55` registry
- **Location:** `notes/phase26/classical-constants-and-nonlinear-boundaries.md`, Summary table row `F2.5` (line 37); `docs/registry/GF.toml`, `GF-55` `statement` (line 981).
- **Issue:**
  - Summary table line 37 states: *"going beyond $\log N$ for $X_{b,m}$ or $P_b$ is equivalent to sublinear runs (a $b$-adic Ridout property, Prop. 2.6), which is open."*
  - `GF.toml` line 981 states: *"(going beyond $\log N$ is equivalent to a $b$-adic Ridout property for $E_b$)."*
  - **Proposition 2.6 itself (lines 284–290) is completely accurate** and does *not* make this claim: it proves `(1) sublinear runs <=> (2) ||(b-1)b^N P_b|| >= b^{-o(N)} <=> (3) min_A |A E_b - (b-1)b^N| >= b^{-o(N)}`, and then correctly states the **one-way** implication *"Each of them implies $\chi_N(P_b)/\log N \to \infty$."*
  - The converse (`chi_N / log N -> infinity ==> sublinear runs`) is **false**: a binary number that alternates $0101\ldots$ on $[2^{2k}, 2^{2k+1})$ and has $0\cdots 0$ on $[2^{2k+1}, 2^{2k+2})$ satisfies $\chi_N \ge N/8 \gg \log N$ for every $N \ge 4$, yet has infinitely many constant runs of length $L = N$ after $N = 2^{2k+1} - 1$ (violating both sublinear runs and the $b$-adic Ridout property).
  - What Proposition 2.5 + Proposition 2.6 establish is that *beating $\log N$ via a uniform linear-scale run bound* requires sublinear runs, and *sublinear runs* are equivalent to the $b$-adic Ridout property (which §10 Question 2, line 492, states accurately: *"the only route beyond $\log N$ transitions allowed by Prop. 2.5"*).
- **Recommended repair:** Reword Summary table line 37 and `GF.toml` line 981 to say that *uniform run-bound methods* can beat $\log N$ only via sublinear runs, and that *sublinear runs for $P_b$* are equivalent to the $b$-adic Ridout property (Prop. 2.6).

---

### Minor Findings

#### m1. Theorem 2.1(4) proof: notation overload on $f$ and unstated $Q_1 \ne 0$ in the ratio
- **Location:** `notes/phase26/classical-constants-and-nonlinear-boundaries.md`, §2.1 lines 219 & 221, §2.2 line 235.
- **Details:**
  1. In line 219, $f(r) = r(2n+1) + \frac{n^2+n}{2} - \frac{r^2+r}{2}$ is a function of $r$ (for fixed $n$), with $f(n) = 2n^2+n$. In lines 221 and 235, $f$ is silently overloaded as the single-variable function $f(m) = 2m^2+m$ (writing $f(n+1) - f(n)$ and $f(n+1) = 2n^2+5n+3$). Renaming the single-variable exponent $F(m) = 2m^2+m$ (or indexing $f_n(r)$ in (3)) eliminates the clash.
  2. In line 221, the proof forms the ratio $|Q_{n+1}\lambda_n| / |Q_n\lambda_{n+1}|$ for all $n \ge 1$, implicitly dividing by $|Q_1|$, whereas Part (3) only stated the lower bound $|Q_n| \ge \frac{1}{2}b^{2n^2+n}$ for $n \ge 2$. In fact $Q_1 = -(b^3 - b + 1)$ satisfies $|Q_1| \ge \frac{7}{8}b^3 > \frac{1}{2}b^3 > 0$ directly for every $b \ge 2$ (so Part (3)'s lower bound actually holds for $n = 1$ too!), or one can write $|Q_{n+1}\lambda_n| \ge \frac{13 E_b}{30} b^{F(n+1)-e_n} > 341 \cdot 6 b^{F(n)-e_{n+1}} \ge 341 |Q_n \lambda_{n+1}|$ without dividing by $|Q_n|$. (Note also an extra reinforcement: $\operatorname{sgn}(Q_n) = (-1)^n$ and $\lambda_n < 0$ for all $n \ge 1$, so $Q_{n+1}\lambda_n$ and $-Q_n\lambda_{n+1}$ even have the same sign $(-1)^n$ and never cancel.)

#### m2. Corollary 2.3 proof: implicit use of $N \ge 1$ in $A \le b^{N+1}P_b$ and implicit upper bound on $A$ in Lemma 2.0(2)
- **Location:** `notes/phase26/classical-constants-and-nonlinear-boundaries.md`, §2.0 line 163, §2.3 line 258.
- **Details:**
  - Line 258 remarks that Lemma 2.0's hypothesis $b^N P_b \ge 1$ holds for every $N \ge 0$, and immediately writes $1 \le A \le b^{N+1} P_b$. However, Lemma 2.0(1)'s bound $(b-1)b^N P_b + (b-1) \le b^{N+1} P_b$ holds iff $b-1 \le b^N P_b$, which **fails at $N = 0$ for all $b \ge 3$** (e.g. $b = 3$: $(b-1)P_3 + (b-1) = 5.571 > 5.356 = 3 P_3$; $b = 10$: $19.112 > 11.236$). Because Corollary 2.3 assumes $N \ge 1$, $b^N P_b > b > b - 1$ does hold and $A \le b^{N+1} P_b$ is completely true — noting *"since $N \ge 1$ and $P_b > 1$, $(b-1)b^N P_b + (b-1) < b^{N+1} P_b$"* prevents a reader from thinking it holds at $N = 0$.
  - Similarly, Lemma 2.0(2) does not explicitly state the upper bound $A < (b-1)b^N Z + \frac{1}{2b}$ in its statement, though it follows trivially from $A$ being the nearest integer to $(b-1)b^N Z$.

#### m3. Proposition 2.4 proof: undefined index $i$ in the pentagonal gap inequality
- **Location:** `notes/phase26/classical-constants-and-nonlinear-boundaries.md`, §2.4 line 272.
- **Details:** The proof writes *"Consecutive gaps satisfy $g_{k+1} - g_k \le 2i + 1 \le \sqrt{8g/3} + 2$"* without defining $i$. Defining $i = \lceil k/2 \rceil \ge 1$ (so $g_{2i-1} = i(3i-1)/2 \le g_k \le g$ and $g_{2i} = i(3i+1)/2$, giving $g_{k+1} - g_k \in \{i, 2i+1\}$ and $\frac{8}{3}g \ge 4i^2 - \frac{4}{3}i \ge (2i-1)^2$ for all $i \ge 1$, hence $2i + 1 \le \sqrt{8g/3} + 2$) makes the step completely self-contained. (In fact, checking $k = 2i - 1$ and $k = 2i$ separately even yields $g_{k+1} - g_k \le \sqrt{8g/3} + 1$.)

#### m4. Propositions 2.5 and 2.6: small convention and quantifier clarifications
- **Location:** `notes/phase26/classical-constants-and-nonlinear-boundaries.md`, §2.5 lines 278–280 and 292.
- **Details:**
  1. In **Proposition 2.5**, explicitly clarify that "digits switch at the distinct positions $t_k$" means $d_{s_j} \ne d_{s_j - 1}$ for the strictly increasing enumeration $1 = s_0 < s_1 < \dots$ of $\{t_k = \lceil \lambda^k \rceil : k \ge 0\}$ (so constant blocks are $[s_j, s_{j+1})$). When $1 < \lambda < 2$, consecutive $t_k$ collide, and taking $k$ maximal with $t_k = s_j$ gives $t_{k+1} = s_{j+1}$, preserving $s_{j+1} - s_j = t_{k+1} - t_k < (\lambda - 1) s_j + 1$. Also note that the $O(1)$ in $\chi_N(w_\lambda) = \log_\lambda N + O(1)$ depends on $\lambda$ as $\lambda \to 1^+$ (e.g. $O_\lambda(1)$; at $\lambda = 1.01$, $\chi_{2000} - \log_\lambda 2000 \approx -363.9$ due to early collisions).
  2. In **Proposition 2.6**, line 292 (`(1) => (2)`), state *"for an integer $L \ge 1$"* so that $b^{-L} \le \frac{1}{2}$ explicitly ensures the nearest integer $d$ to $(b-1)t \in (0, b-1)$ is unique and lies in $\{0, \dots, b-1\}$.

#### m5. `scripts/phase26_classical_nonlinear.py` (`section_F2`): four non-outward enclosure assertions
- **Location:** `scripts/phase26_classical_nonlinear.py`, lines 152, 157, 200, 209.
- **Details:** Although the script header states that all theorem-supporting checks use exact arithmetic or outward-rounded enclosures, four checks in `section_F2` round in the wrong direction or omit an interval-crossing guard:
  1. **Line 152:** `lo_abs ** 2 * b ** two_e >= (Fr(13, 15) * Elo) ** 2` checks against `Elo` (lower bound on $E_b$) instead of `Ehi` (upper bound on $E_b$). Certifying $|\lambda_n| \ge \frac{13}{15} E_b b^{-e_n}$ outwardly requires `Ehi`.
  2. **Line 157:** `abs(abs(Q) - b ** f) * (b ** (n + 1) - 1) * Elo <= b ** f` uses `Elo` instead of `Ehi`. Since $P_b = 1/E_b$, certifying $||Q_n| - b^f| \le \frac{b^f P_b}{b^{n+1}-1}$ outwardly requires $||Q_n| - b^f|(b^{n+1}-1)\,\text{Ehi} \le b^f$ (using `Elo` only verifies the weaker inequality with $P_b$ replaced by $1/\text{Elo}$).
  3. **Line 200:** `dist = min(abs(A * Elo - B), abs(A * Ehi - B))` is a valid lower bound on $|AE_b - B|$ only when $(A\,\text{Elo} - B)(A\,\text{Ehi} - B) > 0$; adding that assertion matches line 148's guard.
  4. **Line 209:** `lo = min(dist_int(b ** g * Elo), dist_int(b ** g * Ehi))` is a valid lower bound on $\|b^g E_b\|$ only when no integer lies in $[b^g\,\text{Elo}, b^g\,\text{Ehi}]$; asserting `frac_floor(b**g * Elo) == frac_floor(b**g * Ehi)` closes this.
- **Verification:** Independent in-memory execution confirmed that **all four tightened outward-rounded assertions pass cleanly** (because `Ehi - Elo` is $< b^{-1000}$ to $< b^{-2485}$).

---

## Line-by-Line Mathematical Audit of §2

### §0 (Lines 9–26) — Definitions, notation, and scope
- Radix digits $d_j(x) = \lfloor b\{b^{j-1}x\} \rfloor$ (canonical, not ending in $(b-1)^\infty$), constant run after $N$ ($d_{N+1} = \dots = d_{N+L}$), transitions $\chi_N(x)$ ($1 \le j < N$ with $d_j \ne d_{j+1}$), fixed-point set $F_b = (b-1)^{-1}\mathbb{Z}/\mathbb{Z}$, escapes ($\|(b-1)b^j x\| \ge 1/(2b)$), and $(q;q)_k = D_k b^{-k(k+1)/2}$: **all exact and internally consistent**.
- Scope statement (line 25) explicitly confirms zero benchmark status changes on `BC-01`…`BC-50` and zero normality/nonnormality/$D^+ < 1$/$K_b$ claims for $E_b, P_b$.

### §2.0 (Lines 158–170) — Lemma 2.0 (Reciprocal run transfer)
- **Part (1):** For $d_{N+1} = \dots = d_{N+L} = d \in \{0, \dots, b-1\}$ and $I = \lfloor b^N Z \rfloor \ge 1$ (from $b^N Z \ge 1$), writing $b^N Z = I + \frac{d(1 - b^{-L})}{b-1} + b^{-L}\theta$ with $\theta = \{b^{N+L}Z\} \in (0, 1)$ gives $(b-1)b^N Z = A + \eta$ with $A = (b-1)I + d$ and $\eta = b^{-L}((b-1)\theta - d)$.
  - Lower/upper bounds on $A$: $1 \le b - 1 \le A \le (b-1)b^N Z + (b-1)$. Exact.
  - All digit classes & carry/wrap-around checked:
    - $d = 0$: $\eta = (b-1)\theta b^{-L} \in (0, (b-1)b^{-L})$.
    - $d = b - 1$: $\eta = -(b-1)(1 - \theta)b^{-L} \in (-(b-1)b^{-L}, 0)$, and $A = (b-1)(I + 1) \in \mathbb{Z}$ handles the carry cleanly with no wrap-around error.
    - $1 \le d \le b - 2$: $|\eta| < \max(d, b-1-d)b^{-L} \le (b-2)b^{-L} < (b-1)b^{-L}$.
  - Multiplying by $y = 1/Z > 0$ yields $|Ay - (b-1)b^N| < (b-1)y b^{-L}$. **Verified.**
- **Part (2):** While $\|u\| < \frac{1}{2b}$, $\|bu\| = b\|u\|$ identically. Iterating from $k = N$ to $k = N + L$ under $\|(b-1)b^k Z\| < \frac{1}{2b}$ gives $b^L \|(b-1)b^N Z\| = \|(b-1)b^{N+L}Z\| < \frac{1}{2b}$, hence $\|(b-1)b^N Z\| < \frac{1}{2}b^{-L-1}$. Since $(b-1)b^N Z \ge b - 1 \ge 1$, the unique nearest integer $A$ satisfies $A \ge 1$ (and $A < (b-1)b^N Z + \frac{1}{2b}$; see **m2**). Multiplying by $y$ gives $|Ay - (b-1)b^N| < \frac{1}{2}y b^{-L-1}$. **Verified.**
- **Counterexample for necessity of $b^N Z \ge 1$ (line 167):** At $b = 2, y = 100\sqrt{2}, N = 1, L = 6$, $Z = \sqrt{2}/200 < 2^{-7}$ (since $128^2 \cdot 2 = 32768 < 40000 = 200^2$), so $d_2 = \dots = d_7 = 0$ and $A = 0$, while for every $A \ge 1$, $|Ay - 2| \ge y - 2 > y/64$ (since $63 \cdot 100\sqrt{2} > 128$). **Verified.**

### §2.1 (Lines 171–224) — Theorem 2.1 (Explicit $q$-Padé forms for $E_b$)
- **$q$-binomial expansion of $C_n(x) = \prod_{j=n+1}^{2n}(x - b^j)$:** Re-derived by induction via the $q$-Pascal identity $\begin{bmatrix}n\\r\end{bmatrix}_b + b^{n-r+1}\begin{bmatrix}n\\r-1\end{bmatrix}_b = \begin{bmatrix}n+1\\r\end{bmatrix}_b$. Setting $r = n - i$ yields $c_i = (-1)^r b^{r(n+1) + r(r-1)/2}\begin{bmatrix}n\\r\end{bmatrix}_b$. **Exact.**
- **Euler's $q$-exponential identity (External input, Andrews Cor. 2.2):** $F(z) = (z;q)_\infty = \sum_{k \ge 0} \frac{(-1)^k q^{k(k-1)/2}}{(q;q)_k} z^k$ for $|q| < 1, z \in \mathbb{C}$, with $F(q^j) = E_b/(q;q)_{j-1}$ ($j \ge 1$). Independently verified via $F(z) = (1-z)F(qz)$. **Exact.**
- **Combination & Part (1) (integrality and tail identity):**
  - Left side: $\sum_{i=0}^n c_i F(q^{n+1-i}) = E_b \alpha_n$; using $1/(q;q)_r = b^{r(r+1)/2}/D_r$ and $r(n+1) + \frac{r(r-1)}{2} + \frac{r(r+1)}{2} = r(n+1) + r^2$ yields $D_n \alpha_n = Q_n \in \mathbb{Z}$ since $\begin{bmatrix}n\\r\end{bmatrix}_b \in \mathbb{Z}$ and $D_n/D_r \in \mathbb{Z}$. **Exact.**
  - Right side: $T_k = \frac{(-1)^k q^{k(k-1)/2 + (n+1)k}}{(q;q)_k} C_n(q^{-k}) = \frac{(-1)^k C_n(b^k)}{b^{nk} D_k}$ (using $-\frac{k(k-1)}{2} - (n+1)k + \frac{k(k+1)}{2} = -nk$). Vanishes for $n < k \le 2n$. **Exact.**
  - For $0 \le k \le n$: $C_n(b^k) = (-1)^n b^{nk} D_{2n-k}/D_{n-k}$, so $T_k = (-1)^{n+k}\begin{bmatrix}n\\k\end{bmatrix}_b \prod_{j=n+1}^{2n-k}(b^j - 1) \in \mathbb{Z}$ and $D_n \sum_{k=0}^n T_k = P_n \in \mathbb{Z}$. **Exact.**
  - For $k \ge 2n + 1$: $\sum_{j=n+1}^{2n} j = n(3n+1)/2$, so $C_n(b^k) = b^{n(3n+1)/2} D_{k-n-1}/D_{k-2n-1}$, yielding the displayed $T_k$ and $\lambda_n = Q_n E_b - P_n = D_n \sum_{k \ge 2n+1} T_k$. **Exact.**
- **Part (2) (two-sided bounds on $|\lambda_n|$ and sign):**
  - For $k \ge 2n + 1 \ge 3$: $|T_{k+1}|/|T_k| = \frac{b^{k-n} - 1}{b^n(b^{k-2n} - 1)(b^{k+1} - 1)}$. Since $(b^{m+n}-1)/(b^m-1) < b^n/(1-b^{-1}) = b^n \frac{b}{b-1} \le 2 b^n$ ($m = k - 2n \ge 1$) and $b^{k+1} - 1 \ge 2^4 - 1 = 15$, $|T_{k+1}|/|T_k| \le \frac{2}{b^{k+1}-1} \le \frac{2}{15}$.
  - Alternating signs $\operatorname{sgn}(T_k) = (-1)^k$ with $T_{2n+1} < 0$ give $\lambda_n < 0$ and $\frac{13}{15}|D_n T_{2n+1}| \le |\lambda_n| \le |D_n T_{2n+1}|$.
  - $D_n T_{2n+1} = -b^{-(n^2+n)/2} D_n^2 / D_{2n+1} = -b^{-e_n} \pi_n^2 / \pi_{2n+1}$ with $e_n = \frac{n^2+n}{2} + (n+1)^2 = \frac{(3n+2)(n+1)}{2} \in \mathbb{Z}_{>0}$.
  - $\pi_n^2/\pi_{2n+1} = \pi_n / \prod_{j=n+1}^{2n+1}(1 - b^{-j}) \in (E_b, 2)$ (since the denominator is $> 1 - \frac{b^{-n}}{b-1} \ge \frac{1}{2}$; in fact $\pi_n^2/\pi_{2n+1} < 1$). **Verified.**
- **Part (3) (two-sided bounds on $|Q_n|$):**
  - Term $r = n$ is $(-1)^n b^{2n^2+n}$.
  - For $0 \le r < n$: $\begin{bmatrix}n\\r\end{bmatrix}_b = b^{r(n-r)} \frac{\pi_n}{\pi_r \pi_{n-r}} \le P_b b^{r(n-r)}$ (since $\pi_n \le \pi_r$ and $\pi_{n-r} > E_b = 1/P_b$) and $D_n/D_r < b^{(n(n+1)-r(r+1))/2}$.
  - Combined exponent $f_n(r) = r(2n+1) + \frac{n^2+n}{2} - \frac{r^2+r}{2}$ satisfies $f_n(n) - f_n(r) = \frac{(n-r)(3n+1-r)}{2} \ge (n-r)(n+1)$ for $r \le n - 1$.
  - Geometric sum gives $||Q_n| - b^{2n^2+n}| \le b^{2n^2+n} P_b/(b^{n+1} - 1)$. Using $P_b \le P_2 = 3.462746\ldots < 3.463$:
    - $n \ge 1$: $P_2/(2^2 - 1) < 1.1544 < 1.16 \implies |Q_n| \le 3 b^{2n^2+n}$.
    - $n \ge 2$: $P_2/(2^3 - 1) < 0.4948 < \frac{1}{2} \implies |Q_n| \ge \frac{1}{2} b^{2n^2+n}$.
    - (Directly at $n = 1$: $Q_1 = -(b^3 - b + 1)$, so $|Q_1| \ge \frac{7}{8}b^3 > \frac{1}{2}b^3$ holds for $n = 1$ too.) **Verified.**
- **Part (4) (consecutive $2 \times 2$ determinant nonvanishing for ALL $b \ge 2, n \ge 1$):**
  - Identity $Q_n P_{n+1} - P_n Q_{n+1} = Q_{n+1}\lambda_n - Q_n \lambda_{n+1}$ is exact.
  - Because $n \ge 1 \implies n + 1 \ge 2$, both $|Q_{n+1}| \ge \frac{1}{2}b^{F(n+1)}$ and $|Q_n| \le 3 b^{F(n)}$ hold for all $n \ge 1$.
  - Exponent difference: $(F(n+1) - F(n)) + (e_{n+1} - e_n) = (4n + 3) + (3n + 4) = 7(n + 1)$.
  - Since $b \ge 2$, $n \ge 1$, and $E_b \ge E_2 = 0.288788\ldots > 0.2887$:
    $$|Q_{n+1}\lambda_n| \ge \frac{13 E_b}{30} b^{F(n+1) - e_n} \ge \frac{13 \cdot 0.2887 \cdot 2^{14}}{180} \cdot 6 b^{F(n) - e_{n+1}} > 341.6\,|Q_n\lambda_{n+1}| \ge 0.$$
  - Checked explicitly for small $(b, n)$: at $b = 2, n = 1$, $Q_1 = -7, P_1 = -2, Q_2 = 883, P_2 = 255$, $\det = -19 \ne 0$, actual ratio $|Q_2\lambda_1|/|Q_1\lambda_2| \approx 24{,}225$; checked for all $2 \le b \le 30, 1 \le n \le 4$ with zero exceptions. (See **m1** for the minor notation/division polish.) **Verified.**

### §2.2 (Lines 225–246) — Theorem 2.2 ($\mu(E_b) = \mu(P_b) \le 7/3$)
- For $A \ge 1, B \in \mathbb{Z}$, minimal $n = n_A \ge 2$ with $b^{e_n} \ge 4A$, and $m \in \{n, n+1\}$: $A|\lambda_m| \le 2 A b^{-e_m} \le \frac{1}{2}$.
- Theorem 2.1(4) implies $A P_m - B Q_m \ne 0$ for at least one $m \in \{n, n+1\}$, giving $1 \le |A P_m - B Q_m| = |Q_m(A E_b - B) - A\lambda_m| \le |Q_m||AE_b - B| + \frac{1}{2}$, hence $|AE_b - B| \ge \frac{1}{2|Q_m|} \ge \frac{1}{6 b^{2(n+1)^2 + (n+1)}}$. **Exact.**
- For $n \ge 3$, minimality yields $b^{e_{n-1}} < 4A$ with $e_{n-1} = (3n-1)n/2$. The algebraic identity
  $$2(n+1)^2 + (n+1) = 2n^2 + 5n + 3 = \frac{4}{3} \cdot \frac{3n^2 - n}{2} + \frac{17n}{3} + 3 = \frac{4}{3} e_{n-1} + \frac{17n}{3} + 3$$
  holds identically, giving $|AE_b - B| \ge \frac{1}{6}(4A)^{-4/3} b^{-17n/3 - 3}$.
- Solving $3n^2 - n < 2\log_b(4A)$ gives $n < \frac{1}{6}(1 + \sqrt{1 + 24\log_b(4A)})$.
- Since $n = O(\sqrt{\log A})$, $\mu(E_b) \le 1 + \frac{4}{3} = \frac{7}{3}$, and Möbius/$x \mapsto 1/x$ invariance gives $\mu(P_b) = \mu(E_b) \le \frac{7}{3}$. **Verified.**

### §2.3 (Lines 247–261) — Corollary 2.3 (Explicit run-bound transfer to $P_b$)
- **Part (1):** Lemma 2.0(1) (constant run) and Lemma 2.0(2) (escape-free stretch, using $\frac{1}{2}E_b b^{-L-1} < (b-1)E_b b^{-L}$) both produce $A, B \in \mathbb{Z}$ with $1 \le A \le b^{N+1} P_b$ (valid for $N \ge 1$; see **m2**) and $|AE_b - B| \le (b-1)E_b b^{-L}$.
  - For $n_A \ge 3$: Theorem 2.2 gives $L \le \log_b(6(b-1)E_b) + \frac{4}{3}(N + 1 + \log_b(4P_b)) + \frac{17}{3}n_A + 3$. Using $\sqrt{24N + K_b} \le 2\sqrt{6}\sqrt{N} + \sqrt{K_b}$ (with $K_b = 25 + 24\log_b(4P_b) > 0$) gives
    $$\frac{17}{3} n_A \le \frac{17}{18} \cdot 2\sqrt{6}\sqrt{N} + O_b(1) = \frac{17\sqrt{6}}{9}\sqrt{N} + O_b(1),$$
    where $\frac{17\sqrt{6}}{9} = 4.6268139586\ldots < 4.63$ (exact square check: $578/27 = 21.4074\ldots < 21.4369 = 4.63^2$).
  - For $n_A = 2$: **see Major finding M1** — omitted in line 258, repaired in one sentence via Theorem 2.2's first bound $L \le 21 + \log_b(6(b-1)E_b) = O_b(1)$.
- **Part (2):** Index off-by-one checks pass for both transitions (no transition in $(N, M]$ implies a run of length $M + 1 - N$ after $N$) and escapes (no escape in $(N, M]$ implies an escape-free stretch $[N+1, M]$ of parameter $L = M - N - 1$ starting at $N+1$). Iterating disjoint windows of ratio $\frac{7}{3} + \varepsilon$ yields $\chi_N(P_b) \ge (\frac{1}{\ln(7/3)} - o(1))\ln N$ and the same for escapes in $[0, N)$. Constant check: $\frac{\ln 2}{\ln(7/3)} = 0.818067899\ldots > 0.818$. **Verified.**
- **Part (3):** Each escape $j < N$ has $\|(b-1)b^j(P_b - c_0)\| = \|(b-1)b^j P_b\| \ge \frac{1}{2b}$, hence $\|b^j(P_b - c_0)\| \ge \frac{1}{2b(b-1)}$ for every $c_0 \in F_b$. Plugging into `GF-32` Lemma 5.3 ($\frac{2}{5}\mu_N(z) - \frac{1}{N} \le 1 - D_N(z; b)$, independently verified in `notes/phase23/binary-partition-and-carry-complexity.md`, lines 407–414) yields $1 - D_N(P_b; b) \ge \frac{E(N)}{5b(b-1)N} - \frac{1}{N} \gg_b \frac{\log N}{N}$ (and at $N = 1$, $\log 1 = 0$; for $N \ge 2$, irrationality of $P_b$ forces $1 - D_N(P_b; b) > 0$). **Verified.**
- **Möbius remark (line 260):** Verified for every $(aE_b + c)/(a'E_b + c')$ with $ac' - a'c \ne 0$ (the $A = 0$ case gives $K/((b-1)b^N) = a/a' \ne y$, bounding $L = O_{b,y}(1)$, and otherwise $A = O_{b,y}(b^N)$ preserves $\frac{4}{3}N + 4.63\sqrt{N} + O_{b,y}(1)$). **Verified.**

### §2.4 (Lines 262–275) — Proposition 2.4 ($N^2$-isolation barrier for $b$-power denominators)
- For $g \ge 1$, the least pentagonal number $g_{k+1} > g$ satisfies $g_{k+1} \ge 2$, and every subsequent pentagonal gap ($3, 2, 5, 3, \dots$; generally $i + 1 \ge 2$ and $2i + 1 \ge 3$) is at least $2$.
- Thus $b^g E_b \equiv \varepsilon_{k+1} b^{g - g_{k+1}}(1 + \theta) \pmod 1$ with $|\theta| \le \frac{1}{1 - b^{-2}} b^{-(g_{k+2} - g_{k+1})} \le \frac{4}{3} \cdot \frac{1}{4} = \frac{1}{3} < \frac{1}{2}$ (and the note's looser bound $2 b^{-(g_{k+2}-g_{k+1})} \le \frac{1}{2}$ holds too).
- Setting $u = b^{-(g_{k+1}-g)}(1+\theta) \in [\frac{1}{2}b^{-(g_{k+1}-g)}, \frac{3}{2}b^{-(g_{k+1}-g)}] \subseteq (0, \frac{3}{4}]$: wrap-around $u > \frac{1}{2}$ occurs iff $b = 2$, $g_{k+1} - g = 1$, and $\theta > 0$ (genuinely realized at $g = 4, 11, 21, 34, 50, 69, \dots$), and then $1 - u = \frac{1}{2}(1 - \theta) \ge \frac{1}{4} = \frac{1}{2} \cdot 2^{-1}$.
- Gap bound $g_{k+1} - g \le g_{k+1} - g_k \le \sqrt{8g/3} + 2$ holds for all $g \ge 1$ (see **m3** for defining $i$).
- Barrier consequence: in any comparison with $p/b^g$, $A|\eta_g| \le \frac{1}{2}$ (even $< 1$) forces $\sqrt{8g/3} + O(1) \ge \log_b A$, i.e. $g \ge \frac{3}{8}(\log_b A - O(1))^2$, capping run bounds for $P_b$ at $(\frac{3}{8} + o(1))N^2$, proving sharpness of `GF-45` E4's constant $\frac{3}{8}$ in this class. **Verified.**

### §2.5 (Lines 276–297) — Propositions 2.5 & 2.6, and Mahler's functional equation
- **Proposition 2.5 (lines 278–282):** For $\lambda > 1$ and $t_k = \lceil \lambda^k \rceil$, $t_{k+1} < \lambda t_k + 1$ gives $t_{k+1} - t_k < (\lambda - 1)t_k + 1$, which survives deduplication when $\lambda < 2$ and yields $L \le (\lambda - 1)(n + 1) + 1$ for every $n \ge t_0 - 1 = 0$, with $\chi_N(w_\lambda) = \log_\lambda N + O_\lambda(1)$. Independently stress-tested for $\lambda \in \{1.01, 1.10, 7/3\}$ from $n = 0$. (See **m4**.) **Verified.**
- **Proposition 2.6 (lines 284–294):**
  - $(2) \Leftrightarrow (3)$: exact via $\min_{A \in \mathbb{Z}} |AE_b - (b-1)b^N| = E_b \|(b-1)b^N P_b\|$.
  - $(2) \Rightarrow (1)$: direct from Lemma 2.0(1).
  - $(1) \Rightarrow (2)$: for integer $L \ge 1$ (see **m4**), $\|(b-1)b^N P_b\| < b^{-L} \le \frac{1}{2}$ forces unique nearest integer $d \in \{0, \dots, b-1\}$ to $(b-1)t$ ($t = \{b^N P_b\} \in (0, 1)$), $t = \frac{d}{b-1} + \eta$ with $|\eta| < \frac{b^{-L}}{b-1}$, and $b^L t = d\frac{b^L-1}{b-1} + \gamma$ with $\gamma = \frac{d}{b-1} + b^L \eta \in [0, 1)$ in all three cases:
    - $1 \le d \le b - 2$: $\gamma \in (\frac{d-1}{b-1}, \frac{d+1}{b-1}) \subseteq (0, 1)$.
    - $d = 0$: $t \ge 0 \implies \eta \ge 0 \implies \gamma \in [0, \frac{1}{b-1}) \subseteq [0, 1)$ (strict at $b = 2$).
    - $d = b - 1$: $t < 1 \implies \eta < 0 \implies \gamma \in (1 - \frac{1}{b-1}, 1) \subseteq (0, 1)$ (strict at $b = 2$).
    Hence $d_{N+1} = \dots = d_{N+L} = d$ with no carry/wrap-around failure.
  - Sublinear runs $\Rightarrow$ every $(n, (1+\varepsilon)n]$ ($n \ge N_0(\varepsilon)$) contains a transition $\Rightarrow \liminf \chi_N/\ln N \ge 1/\ln(1+\varepsilon)$ for all $\varepsilon > 0 \Rightarrow \chi_N(P_b)/\log N \to \infty$. **Verified.** (See **M2** for the overstated converse in the Summary table and `GF-55` registry.)
- **Mahler's functional equation remark (line 296):** $(b-1)b^N X_{b,m} = b^{N+1} X_{b^m, m}$ converts a run of length $L$ after $N$ into $|\eta| < (b-1)b^{-L} < b^{-(L-1)}$, giving at least $L - 1$ consecutive $0$s or $(b-1)$s of $X_{b^m, m}$ in base $b$ starting at digit $N + 2$; $k$-fold iteration yields exactly `GF-45` E3's $A_k/b^{s_k}$. **Verified.**

---

## Prior Art, Attribution, and Verification Check

### Prior Art & Attribution (§2.2, §6, §7, §10, `GF.toml`)
- **Bundschuh (1969/70):** *Ein Satz über ganze Funktionen und Irrationalitätsaussagen*, *Invent. Math.* **9** (1969/70), 175–184 — bibliographic data confirmed; accurately credited for $\mu(E_b) \le 7/3$ in Summary (`F2.2`), §2.2, §4.3, §7, and `GF.toml` (`GF-55`). Zero novelty is claimed for $\mu(E_b) \le 7/3$.
- **Leinonen, Leinonen, and Matala-aho (2016):** *On approximation measures of $q$-exponential function*, *Int. J. Number Theory* **12** (2016), 287–303 (arXiv:1412.4115) — bibliographic data, attribution to Bundschuh, restricted shape $d^s/N$, and exponent $2 + \frac{1}{3+2\sqrt{3}} = 1 + \frac{2}{\sqrt{3}} = 2.1547005\ldots$ independently confirmed; §10 Question 3's hypothetical binary run constant $2/\sqrt{3} = 1.1547\ldots$ is algebraically exact and appropriately kept as an open question / external-input remark rather than a claimed proof.
- **Scope & provisional priority:** Explicit separation of evidence labels (`Paper proof`, `External input`, `Finite certificate`, `Finite measurement`, `Open`), explicit provisional-priority caveat for the digit transfer to $P_b$, and zero benchmark changes on `BC-01`…`BC-50`.

### Computational Verification (`scripts/phase26_classical_nonlinear.py`)
- Executed `python -B scripts/phase26_classical_nonlinear.py` directly on Windows (no WSL):
  - **Exit code:** `0` in `18.0s` (`F2` in `0.5s`).
  - **Exact assertion counts:** `{'F1': 109874, 'F2': 8295, 'F3': 22951, 'F4': 38215}`, total `179,335` — matches §9 (line 479) and `GF-55` scope (line 982) identically.
  - `E_enclosure(b, K)` relies on $E_b = F(q) = \sum_{k \ge 0} (-1)^k / D_k$ (verified directly from Euler's identity at $z = q$); for $K \ge 1$ the series is strictly alternating with strictly decreasing magnitudes, yielding a valid outward rational enclosure.
  - Independent in-memory tests verified all four tightened outward-rounded assertions for **m5**, all signs/determinants for $2 \le b \le 30$ and $1 \le n \le 4$, the wrap-around cases of Proposition 2.4, the duplicate-$t_k$ cases of Proposition 2.5 ($\lambda \in \{1.01, 1.10\}$), and the numerical counterexamples for **M1**.
