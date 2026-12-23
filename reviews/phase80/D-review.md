# Phase 80 · Wave 2 Independent Adversarial Review · Package D (Algebraic families, powers and the golden mean)

- **Reviewed commit SHA:** `47a2a8be2b261e178c8487fc5eb2a685b8fc56f9`
- **Assigned files audited:**
  - `notes/phase80/Bases/README.md` (git LF blob SHA-256 `ac2e9346b37a18898a44f4e9ddde24758054b430a33df80e7a7fc4f018dcc1cf`, 41,493 bytes, 251 lines)
  - `notes/phase80/Bases/check_bases80.py` (git LF blob SHA-256 `5728f221cc42225aac6156e593f902f273fddfefc2ff8c61a7a3287a370a471e`, 59,710 bytes, 1,436 lines)
  - `notes/phase80/Bases/expected_output.txt` (git LF blob SHA-256 `917a90e402b720b431a323f5d892613fd86d5b8dbd81200dfb56f9eddb17cdc1`, 19,506 bytes, 223 lines)
- **Primary reference sources inspected:** `AGENTS.md`, `docs/phase80-dispatch.md` (§D & Review section), `notes/phase79/Bases/README.md` (`GF-594`), `NormalityChecker/Phase78Multipliers.lean` (`GF-589`), `docs/representation-geometry.md` (§Algebraic bases).
- **Reviewer scope note:** Independent adversarial reconstruction of Claims D1–D14 (including D5′), code and directed-rounding audit of `check_bases80.py`, and independent Hail replay. **Cross-model review is not independent human peer review.**

---

## 1. Executive Summary

Package D delivers a clean, well-scoped, and mathematically substantial pair of studies addressing every item in `docs/phase80-dispatch.md` §D. Both centerpiece results — the separation between the ordinary and non-square irrationality exponents in Theorem 5 ($\mu(x^2) = \infty$ while $\mu_{\mathrm{sq}}(x^2) \le 3$ for $x = 1 + \sum 10^{-k!}$) and the exact dissection of `GF-589` at the golden mean $\beta = \varphi$ (refutations in Theorem 9; restricted positive analogues G1, G2, G3) — are **mathematically true**. The checker `check_bases80.py` contains zero `assert` statements, uses genuine outward rounding (`MARG = 10^-50` with `ROUND_FLOOR`/`ROUND_CEILING`) on every certified numerical bound, and replays byte-identically on Hail (`Python 3.14.4`) in both `python3 -I -B` and `python3 -I -B -O`.

Adversarial auditing nonetheless uncovered **two `REVISE`-level defects** (one conflation of working-base enlargement vs. approximant enlargement in D7, and a cluster of localized inequality/rounding/evidence-label bugs inside the proofs and table of D11) and **three `ACCEPT WITH MINOR REVISIONS` issues** (display/bookkeeping mismatches in D4, D8, and D9):

1. **D7 (`REVISE`) — Working-base vs. approximant-family conflation (`README.md:25, 56`):** Claiming "The enlargement [from $F$ to $F \cup (A - F)$] changes neither the counting exponent nor the score... the score of the enlarged family is their maximum" is **false if read as the score $S^{F \cup (A - F)}(x)$ of the enlarged family approximating $x$**. Hostile counterexample: at $x = \sqrt{2}$ and $A = 3$, $S^F(\sqrt{2}) = \mu_{\mathrm{sq}}(2) = 1$, whereas $S^{F \cup (3 - F)}(\sqrt{2}) = \max(\mu_{\mathrm{sq}}(2), \mu_{\mathrm{sq}}((3 - \sqrt{2})^2)) = \max(1, 2) = 2 \ne 1$. What remains unchanged is the two-sided Diophantine score $S^F(x)$ when $A - \beta \in A - F$ is restricted strictly to serve as the *working base* for the reflected target $A - x$ (corresponding to upper approximants $\beta \in F$ with $\beta > x$).
2. **D11 (`REVISE`) — Localized false intermediate inequalities in G1/G2/G3 proofs and missing `External input` label for G3 (`README.md:29, 190, 194, 198, 238`):**
   - *G2 (`README.md:194`):* Writes `|A − φB| > 1/(1 + √5 Q²) ≥ 1/(3.236 Q²)`, which is **literally false at $Q = 1$** because $1 + \sqrt{5} = 3.2360679\dots > 3.236$ ($1/(1 + \sqrt{5}) = 0.309017\dots < 0.309023\dots = 1/3.236$; downward rounding in a denominator). Theorem G2 itself remains valid because $\varphi^2 (1 + \sqrt{5}) = 4 + 2\sqrt{5} < 9$ (since $20 < 25$). Also `README.md:238` candidate (d) omits the hypothesis $B \ne 0$.
   - *G1 (`README.md:190`):* Writes `|J| ≤ 3 Q² δ < 1` with $\delta = 1/(3 Q^2)$, whereas $3 Q^2 \delta = 1$ (not $< 1$); the strict inequality occurs at the first sign: $|J| < 3 Q^2 \delta = 1$ (since $|E_k| < \delta$ strictly and $q_k \ge 1$).
   - *G3 (`README.md:29, 198`):* Line 198 writes `h ≤ cφ = 1.1708` whereas $c\varphi = (5 + 3\sqrt{5})/10 = 1.17082039\dots > 1.1708$ (downward rounding of an upper bound; the subsequent bounds $\mu(B_Q) \le c\varphi/2 = 0.58541\dots \le 0.586$ and $\mu(G_Q) \ge 0.414 > 0.41$ remain valid). More importantly, line 29 labels D11 solely `Paper proof`, omitting that G3 invokes ergodicity of $T_\varphi$ (Rényi 1957, Parry 1960) and Birkhoff's ergodic theorem — the exact dependency properly labeled `External input` in §7 (`README.md:145`) and D12 (`README.md:30`).
3. **D9 (`ACCEPT WITH MINOR REVISIONS`) — Misattributed Lean identifier (`README.md:155`, `check_bases80.py:1188`):** Both files claim that integer-base multiplier commutation $T_b M_m = M_m T_b$ "is the identity `shift_add` used in GF-589." In `NormalityChecker/Phase78Multipliers.lean`, `shift_add` (`lines 44–50`) is the semigroup shift identity $T_b^{n+i} x = \operatorname{fract}(b^i T_b^n x)$, whereas multiplier commutation $T_b^n M_m = M_m T_b^n$ enters in `cut_card` (`lines 236–239`, `hsm`/`hsl`).
4. **D4 (`ACCEPT WITH MINOR REVISIONS`) — Display omissions in §5 (`check_bases80.py:726`, `expected_output.txt:80–90`, `README.md:115`):** Column `Q_{j-1}` prints `10^(12)`, `10^(72)`, … instead of `10^(12)/9`, `10^(72)/9`, … (the upper-bound calculation itself properly includes `- ln9[1]`); and `README.md:115` states "three square convergents" for proxy $s_6$ without noting that convergent #0 ($1/1$, $q = 1$) is a fourth rational square excluded by `q > 1` at `check_bases80.py:736`.
5. **D8 (`ACCEPT WITH MINOR REVISIONS`) — Overstated enclosure width for $\pi - 3$ and $e - 2$ (`README.md:149`, `check_bases80.py:1403`, `expected_output.txt:214`):** Reports enclosure width `4e-720` for all three constants, whereas `check_bases80.py:1390, 1394, 1401` uses widths `4e-720` ($\sqrt{2}-1$), `2e-716` ($\pi-3$), and `2e-717` ($e-2$). All three enclosures are mathematically valid and rigorously certify the 2,500 greedy digits.

---

## 2. Claim-by-Claim Verdict Table

| Claim | Locations | Verdict | Earliest Gap / Defect | Prior Art vs. New Work |
| --- | --- | --- | --- | --- |
| **D1** | `README.md:18, 36–54`, `check_bases80.py:287–455` | **ACCEPT** | None (minor letter reuse of $c$ in Prop. 1(d)–(e)) | Classical Möbius lattice count applied to square-root family; matched-height comparison vs. Phase 79 translates is project work |
| **D2** | `README.md:19, 58–72` | **ACCEPT** | None (minor parenthetical omission of $A - \beta$ at line 60) | Elementary Diophantine reformulation (explicitly labeled so) |
| **D3** | `README.md:20, 74–86`, `check_bases80.py:477–518` | **ACCEPT** | None | Elementary Diophantine / Farey-neighbour proof; prime-power boundary and $8/1 \sim 9/1$ control are project work |
| **D4** | `README.md:21, 105–120`, `check_bases80.py:692–797` | **ACCEPT WITH MINOR REVISIONS** | Cosmetic display gaps only: `Q_{j-1}` column omits `/9` (`check_bases80.py:726`); "three square convergents" omits `q > 1` filter excluding $1/1$ (`README.md:115`) | Original self-contained Liouville separation constructions (Thms. 5 and 5′) |
| **D5** | `README.md:22, 88–92`, `check_bases80.py:589–640` | **ACCEPT** | None | Elementary consequences of D2, D3, and Khintchine/Phase 79 Prop. 7 |
| **D5′** | `README.md:23, 90–103`, `check_bases80.py:620–686` | **ACCEPT** | None (attribution polish: cite Hurwitz 1896 alongside Euler 1737/1744 for the 5-block pattern of $e^2$) | Classical external inputs (Roth 1955; Euler 1737/1744 & Hurwitz 1896) properly labeled `External input` |
| **D6** | `README.md:24, 121–132`, `check_bases80.py:456–471, 803–980` | **ACCEPT** | None (minor phrasing: $T^{2/\ell} \le T$ at line 129 is per prime $\ell \mid k$) | Classical Capelli criterion (Lang VI Thm. 9.1) combined with project counting/height/reduction analysis |
| **D7** | `README.md:25, 56`, `check_bases80.py:365–384` | **REVISE** | `README.md:25, 56`: claims enlarging $F$ to $F \cup (A - F)$ leaves the score unchanged — false as an approximant family at $x = \sqrt{2}, A = 3$ ($1 \to 2$) | Reflection bookkeeping applying Phase 79 Lemma 1′ & Lemma 2 to $F$ |
| **D8** | `README.md:26, 133–150`, `check_bases80.py:987–1138, 1388–1419` | **ACCEPT WITH MINOR REVISIONS** | `README.md:149`, `check_bases80.py:1403`: claims width `4e-720` for all three 2,500-digit enclosures (actual widths `4e-720`, `2e-716`, `2e-717`) | Classical Rényi–Parry golden-mean shift; exact $\mathbb{Q}(\sqrt{5})$ cylinder verification is project work |
| **D9** | `README.md:27, 151–160`, `check_bases80.py:1141–1189` | **ACCEPT WITH MINOR REVISIONS** | `README.md:155`, `check_bases80.py:1188`: misidentifies $T_b M_m = M_m T_b$ as `shift_add` (actual Lean location: `cut_card`, lines 236–239) | Elementary $\beta$-transformation identities & Lean audit |
| **D10** | `README.md:28, 163–186`, `check_bases80.py:1204–1343` | **ACCEPT** | None (tiny checker nit: `check_bases80.py:1212` uses `.val()` Decimal rather than exact `E` comparison despite line 1213 label) | Pisot trace decay is classical; terminating & 3-cycle orbit refutations ($Q = 5, 21, 22$) are project work |
| **D11** | `README.md:29, 188–202, 238`, `check_bases80.py:1346–1386` | **REVISE** | `README.md:194` (`1/(1+\sqrt{5}Q^2) \ge 1/(3.236 Q^2)` false at $Q=1$); `README.md:190` (`|J| \le 3 Q^2 \delta < 1` strictness flip); `README.md:198` (`h \le c\varphi = 1.1708` downward rounding); `README.md:29` omits `External input` label for G3 | Original restricted analogues (G1, G2 self-contained; G3 uses external Rényi–Parry ergodicity + Birkhoff) |
| **D12** | `README.md:30, 145, 149`, `check_bases80.py:1128–1137, 1388–1419` | **ACCEPT** | None | Classical external input (Rényi 1957, Parry 1960, Birkhoff); properly labeled |
| **D13** | `README.md:31, 161`, `check_bases80.py:1189–1200` | **ACCEPT** | None | Elementary non-implication witnesses ($\beta = 3/2, \varphi$ at $x = 1/2$) |
| **D14** | `README.md:32, 229–236` | **ACCEPT** | None | Accurate open-problem inventory |

---

## 3. Detailed Claim-by-Claim Audit

### 3.1 Claim D1 — Square-Root Family $F(I)$, Minimal Polynomial, Height, and Counting Asymptotics

- **Locations:** `notes/phase80/Bases/README.md:18, 36–54`; `notes/phase80/Bases/check_bases80.py:287–455`; `notes/phase80/Bases/expected_output.txt:1–14`.
- **Verdict:** **ACCEPT.**
- **Independent reconstruction:**
  - Let $I = [a, b] \subset (1, \infty)$ with $a < b$, and $F(I) = \{\sqrt{p/q} \in I : p > q \ge 1,\ \gcd(p, q) = 1,\ p, q \text{ not both perfect squares}\}$.
  - *Density (a):* On any nondegenerate subinterval $[u, v] \subset [a^2, b^2]$, for any prime $\ell > 2/(v - u)$ the interval $[\ell u, \ell v]$ has length $> 2$, hence contains two consecutive integers and therefore at least one $m$ with $\ell \nmid m$. Then $\gcd(m, \ell) = 1$, $v_\ell(m/\ell) = -1$ (non-square), $m/\ell \ge u > 1 \implies m > \ell \ge 2$, and $\sqrt{m/\ell} \in [\sqrt{u}, \sqrt{v}]$. Sound.
  - *Uniqueness (b):* $\beta \mapsto \beta^2 = p/q$ is strictly increasing on $(0, \infty)$ and reduced positive fractions have unique $(p, q)$. Sound.
  - *Minimal polynomial and height (c):* $q\beta^2 - p = 0$ has no rational root because $p/q \notin \mathbb{Q}^2$, so $qX^2 - p$ is irreducible over $\mathbb{Q}$; $\gcd(q, p) = 1$ makes it primitive over $\mathbb{Z}$; $p > q \ge 1$ gives $H(\beta) = \max(p, q) = p$. Sound.
  - *Exact counting asymptotics (d):* Put $A = a^2 > 1$, $B = b^2 > A$, $c = a^{-2} - b^{-2} > 0$. For each $p \ge 1$, $p/B > 0$ implies $\lceil p/B \rceil \ge 1$, so no $q = 0$ term can ever enter. The count of integers $q \in [p/B, p/A]$ is $\lfloor p/A \rfloor - \lceil p/B \rceil + 1 = c p + \theta_p$ with $|\theta_p| \le 1$ (valid even when $p/A < 1$, where the count is $0$ and $cp < 1$). Summing over $1 \le p \le P$ gives $N_0(P) = \frac{c}{2} P^2 + O(P)$. Writing every pair uniquely as $d(p', q')$ with $\gcd(p', q') = 1$ yields $N_{\mathrm{coprime}}(T) = \sum_{d=1}^T \mu(d) N_0(\lfloor T/d \rfloor) = \frac{c}{2} T^2 \sum_{d=1}^T \frac{\mu(d)}{d^2} + O(T \log T) = \frac{3c}{\pi^2} T^2 + O(T \log T)$, since $\sum_{d > T} |\mu(d)|/d^2 = O(1/T)$ and $\sum_{d=1}^\infty \mu(d)/d^2 = 1/\zeta(2) = 6/\pi^2$. Excluded reduced square pairs $(u^2, v^2)$ have $1 \le v < u \le \sqrt{T}$, numbering at most $\sqrt{T}(\sqrt{T}-1)/2 < T = O(T) \subset O(T \log T)$. On $I = [3/2, 3]$, $a^{-2} - b^{-2} = 4/9 - 1/9 = 1/3$, giving $c_I = 1/\pi^2 = 0.101321\dots$, matching the checker's exact counts `1007, 101296, 10131496, 1013206771`.
  - *Translate comparison (e):* Phase 79 §5.3 proves $N_T(T) \le (b - a + 1) T$, and density of $T$ gives $N_T(T) \ge 1$ for large $T$, so $N_F(T)/N_T(T) \ge c' T$ for large $T$ (minor notational reuse: the symbol $c$ in Prop. 1(e) differs from $c = a^{-2} - b^{-2}$ in the proof of (d)).
  - *Checker audit:* `translate_count` (`check_bases80.py:387–420`) over-brackets $p$ safely using $1.4141 < \sqrt{2} < 1.4143$ with $\pm 2$ margin and decides membership exactly via integer squaring (`sqrt2_ge`/`sqrt2_le`), reproducing Phase 79 counts `[32, 307, 3051, 30557]`.
- **Earliest gap / hostile example / repair obligations:** None.

---

### 3.2 Claim D2 — Score Identity $S^F(x) = \mu_{\mathrm{sq}}(x^2)$

- **Locations:** `notes/phase80/Bases/README.md:19, 58–72`.
- **Verdict:** **ACCEPT.**
- **Independent reconstruction:**
  - For $x \in (a, b)$ and $\beta = \sqrt{p/q} \in F(I) \setminus \{x\}$, $x^2 - p/q = (x - \beta)(x + \beta)$ with $x + \beta \in [2a, 2b] \subset (2, \infty)$, so $-\log|x - \beta| = -\log|x^2 - p/q| + O(1)$.
  - Since $p/q \in [a^2, b^2]$, $H(\beta) = p \in [a^2 q, b^2 q]$ (with $p \ge 2$ always, so $\log H > 0$), giving $\log H(\beta) = \log q + O(1)$ and $H(\beta) \to \infty \iff q \to \infty$.
  - Any reduced non-square $p/q \notin [a^2, b^2]$ has $|x^2 - p/q| \ge \delta := \min(x^2 - a^2, b^2 - x^2) > 0$, contributing at most $\log(1/\delta)/\log q \to 0$ as $q \to \infty$, which cannot affect a non-negative limsup (and density of $F(I)$ together with $N_F(T) < \infty$ ensures $\limsup \ge 0$, indeed $\ge 1$).
  - By Phase 79 Proposition 3, the zero-run score $\sigma$ has the same limsup as $e(\beta) = -\log|x - \beta|/\log H(\beta)$ (minor prose nit at `README.md:60`: the parenthetical `(working base β, ...)` should mention `A - β` for upper approximants $\beta > x$).
- **Earliest gap / hostile example / repair obligations:** None.

---

### 3.3 Claim D3 — Farey-Neighbour Impossibility for Positive $\ell$-th Powers

- **Locations:** `notes/phase80/Bases/README.md:20, 74–86`; `notes/phase80/Bases/check_bases80.py:477–518`; `notes/phase80/Bases/expected_output.txt:25–31`.
- **Verdict:** **ACCEPT.**
- **Independent reconstruction:**
  - *Lemma 3:* For integers $\ell \ge 2$ and $a, b, c, d \ge 1$, put $X = cb \ge 1$ and $Y = ad \ge 1$. If $X = Y$, $X^\ell - Y^\ell = 0 \ne \pm 1$. If $X > Y \ge 1$, $X \ge Y + 1$ so
    $$X^\ell - Y^\ell \ge (Y + 1)^\ell - Y^\ell = \sum_{k=0}^{\ell-1} \binom{\ell}{k} Y^k \ge 1 + \ell Y \ge 1 + \ell \ge 3.$$
    For $\ell = 2$, $(cb - ad)(cb + ad)$ has $cb + ad \ge 2$ (in fact $\ge 3$ when $cb \ne ad$), so $\pm 1$ is impossible. Sound.
  - *Corollary 3 (irrational $y$):* Consecutive convergents $p_n/q_n, p_{n+1}/q_{n+1}$ of $y > 1$ have $p_n, q_n \ge 1$ for all $n \ge 0$ and $|p_{n+1} q_n - p_n q_{n+1}| = 1$, so they cannot both be $\ell$-th powers. (Indeed, for any $y \in \mathbb{R} \setminus \mathbb{Q}$, $p_n \ge 1$ for $n \ge 1$ when $y > 0$, while negative rationals are never squares, so $\mu_{\mathrm{sq}}(y) \ge 2$ for every irrational $y$.) Every non-square convergent satisfies $|y - p_n/q_n| < 1/(q_n q_{n+1}) < 1/q_n^2$, giving $\mu_{\mathrm{sq}}(y) \ge 2$. Sound.
  - *Corollary 3 (rational $y = p_0/q_0 > 0$):* Positive Farey neighbours $(p_k, q_k) = (p^* + k p_0, q^* + k q_0)$ solving $p_0 q_k - q_0 p_k = 1$ satisfy
    $$p_{k+1} q_k - p_k q_{k+1} = (p_k + p_0) q_k - p_k (q_k + q_0) = p_0 q_k - p_k q_0 = 1,$$
    so consecutive Farey neighbours of $y$ are *themselves* Farey neighbours! By Lemma 3, at least every other one is a non-$\ell$-th power, giving infinitely many non-squares at distance $1/(q_0 q_k)$, hence $\mu_{\mathrm{sq}}(y) = 1$. Completely airtight.
  - *Composite $k$ counterexample:* For $k = 6$ (excluded set squares $\cup$ cubes), $8/1$ (cube) and $9/1$ (square) are Farey neighbours and consecutive convergents of $[8; 1, 2, 3]$. (Independently, Pell solutions of $b^2 - 8 a^2 = 1$ generate infinitely many square–cube neighbour pairs such as $36/289 \sim 1/8$, $36 \cdot 8 - 289 \cdot 1 = -1$, all outside the checker's $\le 200$ box, confirming the checker's box claim.)
- **Earliest gap / hostile example / repair obligations:** None.

---

### 3.4 Claim D4 — Exceptional Squares Carry the Exponent (Theorems 5 and 5′)

- **Locations:** `notes/phase80/Bases/README.md:21, 105–120`; `notes/phase80/Bases/check_bases80.py:692–797`; `notes/phase80/Bases/expected_output.txt:75–112`.
- **Verdict:** **ACCEPT WITH MINOR REVISIONS.**
- **Independent reconstruction & adversarial attack:**
  - *Theorem 5 ($x = 1 + \sum_{k \ge 1} 10^{-k!}$, $y = x^2$):*
    - For every $j \ge 1$, $x_j = U_j / 10^{j!}$ has $U_j = 10^{j!} + \sum_{k=1}^j 10^{j! - k!} \equiv 1 \pmod{10}$ (including $j = 1$, $U_1 = 11$), so $\gcd(U_j, 10) = 1$ and $s_j = x_j^2 = U_j^2 / 10^{2 j!}$ is reduced with denominator $10^{2 j!}$.
    - Tail bound: $0 < x - x_j < \frac{10}{9} 10^{-(j+1)!}$ and $x + x_j < 2 x < 2.220004 < 2.25$, so $0 < y - s_j = (x - x_j)(x + x_j) < 2.5 \cdot 10^{-(j+1)!} < 4.5 \cdot 10^{-(j+1)!}$.
    - $\mu(y) = \infty$: exponent of $s_j$ is $> \frac{(j+1)! \log 10 - \log 4.5}{2 j! \log 10} = \frac{j+1}{2} - o(1) \to \infty$.
    - *Attack on $\mu_{\mathrm{sq}}(y) \le 3$:* Could a non-square reduced rational $r = p/q$ approximate $y$ with exponent $> 3$? Because every $s_j$ is a rational square, $r \ne s_j$ for ALL $j \ge 1$, forcing $|r - s_j| \ge \frac{1}{q \cdot 10^{2 j!}}$. Whenever $q \le Q_j := \frac{1}{9} 10^{(j+1)! - 2 j!}$, we have
      $$y - s_j < \frac{9}{2} 10^{-(j+1)!} \le \frac{1}{2 q \cdot 10^{2 j!}},$$
      so the reverse triangle inequality gives $|y - r| \ge |r - s_j| - (y - s_j) > \frac{1}{2 q \cdot 10^{2 j!}}$. For $j \ge 4$, $Q_{j-1} = \frac{1}{9} 10^{j! - 2(j-1)!}$ is strictly increasing to $\infty$, so every $q > Q_3$ falls into a unique $(Q_{j-1}, Q_j]$ ($j \ge 4$), where
      $$\frac{-\log|y - r|}{\log q} < 1 + \frac{\log 2 + 2 j! \log 10}{\log Q_{j-1}} = 1 + \frac{2 + O(1/j!)}{1 - 2/j - O(1/j!)} \xrightarrow{j \to \infty} 3.$$
      **The proof is completely airtight.** No non-square rational can evade the repulsion windows $(Q_{j-1}, Q_j]$.
    - Independent 100-digit verification confirms every printed upper bound for $j = 4 \dots 14$ (`5.3729, 4.3824, ..., 3.3334`) is a valid outward-rounded upper bound (e.g., $j = 4$: exact $5.3728128\dots \le 5.3729$; $j = 14$: exact $3.33333333\dots \le 3.3334$).
  - *Theorem 5′ ($y_B = 1 + \sum_{k \ge 1} 3^{-(k!+1)}$):*
    - For $j \ge 1$, $y_j = U_j / 3^{j!+1}$ has $U_j \equiv 1 \pmod 3$, hence reduced. For $j \ge 2$, $j! + 1$ is odd, so $3^{j!+1}$ is not a square; for $j = 1$, $y_1 = 10/9$ has non-square numerator $10$.
    - $0 < y_B - y_j < \frac{3}{2} 3^{-((j+1)! + 1)} = \frac{1}{2} 3^{-(j+1)!} < 3^{-(j+1)!}$, giving exponent $> \frac{(j+1)!}{j! + 1} \to \infty$ along non-squares, so $\mu_{\mathrm{sq}}(y_B) = \infty$ and $S^F(\sqrt{y_B}) = \infty$.
    - All six floored lower bounds (`0.999, 1.999, 3.428, 4.799, 5.950, 6.990`) are verified strictly valid below $(j+1)!/(j!+1)$.
- **Earliest gap (minor cosmetic/display issues only):**
  1. `check_bases80.py:726` (and `expected_output.txt:80–90`) prints `10^(12)`, `10^(72)`, … under column header `Q_{j-1}`, omitting the factor `/9` from the definition $Q_{j-1} = 10^{j! - 2(j-1)!}/9$ (the computation of `lnQ_lo` at line 721 correctly subtracts `ln9[1]`, so the printed upper bounds are unaffected).
  2. `README.md:115` says "there are three square convergents among its 1 693 partial quotients" for proxy $s_6$, whereas $s_6$ actually has **four** square convergents (`idx 0` = $1/1$, `idx 102` = $s_4$, `idx 402` = $s_5$, `idx 1692` = $s_6$); `check_bases80.py:736` filters by `q > 1`, excluding $1/1$.
- **Repair obligations:** Print `10^(%d)/9` in `check_bases80.py:726` (and refresh `expected_output.txt`) and add `(with q > 1)` at `README.md:115` and `check_bases80.py:737`.

---

### 3.5 Claims D5 and D5′ — Score Values and External Inputs (Roth, Euler's CF of $e^2$)

- **Locations:** `notes/phase80/Bases/README.md:22–23, 88–104`; `notes/phase80/Bases/check_bases80.py:523–687`; `notes/phase80/Bases/expected_output.txt:33–73`.
- **Verdict:** **ACCEPT** (both D5 and D5′).
- **Independent reconstruction:**
  - *D5 (a), (b), (e):* Rational $x^2 \implies S^F(x) = \mu_{\mathrm{sq}}(x^2) = 1$ (exact-match exclusion at $x = \sqrt{2}$, non-membership at $x = 3/2$). Almost every $x \in (a, b)$: $x \mapsto x^2$ is a $C^1$-diffeomorphism $(a, b) \to (a^2, b^2)$ preserving Lebesgue null sets, and $\mu(y) = 2$ a.e. (Khintchine / Phase 79 Prop. 7 with $\gamma = 2$), giving $2 \le \mu_{\mathrm{sq}}(x^2) \le \mu(x^2) = 2$ a.e. Irrational $x^2 \implies S^F(x) \in [2, \infty]$ by Corollary 3.
  - *D5′ (c), (d):*
    - Roth's theorem gives $\mu(x^2) = 2$ for algebraic irrational $x^2$ (e.g., $x = \sqrt[3]{2}$, $x^2 = \sqrt[3]{4}$), hence $S^F(x) = 2$. Properly labeled `External input`.
    - Continued fraction of $e^2$: the pattern $e^2 = [7; (3m-1, 1, 1, 3m, 12m+6)_{m \ge 1}] = [7; 2, 1, 1, 3, 18, 5, 1, 1, 6, 30, \dots]$ is verified genuine and classical (Euler's 1737/1744 *De fractionibus continuis dissertatio* introduced the Riccati/continued-fraction method for $e$ and $(e^2-1)/(e^2+1) = [0; 1, 3, 5, 7, \dots]$, while Hurwitz 1896 formalized the 5-block linear Hurwitz continued fraction of $e^2$). Since $a_{n+1} = O(n)$ and $q_n \ge F_{n+1} \gg \varphi^n$, Legendre's theorem gives $\mu(e^2) = 2 + \limsup \frac{\log a_{n+1}}{\log q_n} = 2$, so $S^F(e) = \mu_{\mathrm{sq}}(e^2) = 2$. Properly labeled `External input` with a 114-term certified rational-enclosure match.
  - *Checker audit (`exp_rows`, `zero_run`, `cf_enclosure`, `e`/`e^2` enclosures):* Every enclosure (`sqrt_enc`, `iroot`, Taylor tail $R < 2 \cdot 2^{161}/161!$ for $e^2$ and $2/161!$ for $e$), lower/upper window check, greedy zero-run check, and `ceil(-ln r / ln base) - 1` decision is mathematically sound.
- **Earliest gap / repair obligations:** None (optional citation polish: mention Hurwitz 1896 alongside Euler 1737/1744 for the explicit 5-block pattern of $e^2$).

---

### 3.6 Claim D6 — Higher Roots $(p/q)^{1/k}$, Capelli Irreducibility, Reduction, and Counting

- **Locations:** `notes/phase80/Bases/README.md:24, 121–132`; `notes/phase80/Bases/check_bases80.py:456–471, 803–980`; `notes/phase80/Bases/expected_output.txt:16–23, 114–132`.
- **Verdict:** **ACCEPT.**
- **Independent reconstruction:**
  - *Capelli criterion:* Confirmed at Serge Lang, *Algebra*, Ch. VI, Theorem 9.1: $X^m - \alpha$ ($\alpha \in K^\times$) is irreducible over $K$ iff $\alpha \notin K^\ell$ for all primes $\ell \mid m$ and (if $4 \mid m$) $\alpha \notin -4 K^4$. For $K = \mathbb{Q}$ and $\alpha = c_0^s > 0$, $-4 t^4 \le 0 < \alpha$ rules out the $4 \mid m$ obstruction automatically.
  - *Reduction and height:* Writing $c = p/q = \prod r^{v_r}$, $g = \gcd_r |v_r|$, $e = \gcd(k, g)$, $m = k/e$, $s = g/e$, $c = c_0^g$ with $c_0 = p_0/q_0 > 1$ reduced: $\gcd(m, s) = 1$ and $c_0$ is not a nontrivial perfect power, so $c_0^s \notin \mathbb{Q}^\ell$ for every prime $\ell \mid m$. Hence $X^m - c_0^s$ is irreducible over $\mathbb{Q}$, and $q_0^s X^m - p_0^s$ is primitive over $\mathbb{Z}$ with height $p_0^s$ (e.g., $\sqrt[6]{36} = \sqrt[3]{6}$ has height $6$, not $36$).
  - *Uniqueness & disjointness:* For fixed $k$, $\beta^k = p/q$ recovers $(p, q)$; across distinct $k$, elements of $F_k(I)$ have algebraic degree $k$, so the families are pairwise disjoint.
  - *Counting exponent 2 for every $k$:* For each prime $\ell \mid k$, excluded pairs $(u^\ell, v^\ell)$ with $1 \le v^\ell < u^\ell \le T$ number at most $T^{2/\ell} \le T$; summed over the $\omega(k)$ prime divisors of $k$, total excluded pairs are $\le \omega(k) T = O_k(T) \subset O_k(T \log T)$, leaving $N_{F_k}(T) = (3/\pi^2)(a^{-k} - b^{-k}) T^2 + O_k(T \log T)$. (Minor wording polish at `README.md:129`: specify "for each prime $\ell \mid k$" before "$T^{2/\ell} \le T$".)
  - *Score & prime-power restriction:* $x^k - \beta^k = (x - \beta)\sum_{i=0}^{k-1} x^{k-1-i}\beta^i$ with factor in $[k a^{k-1}, k b^{k-1}]$ gives $|x - \beta| \asymp |x^k - p/q|$; for prime-power $k = \ell^r$, only $\ell$-th powers are excluded so Lemma 3 applies verbatim.
  - *Checker audit:* Rabin irreducibility test `poly_mod_irreducible` (`lines 803–873`) and explicit $\mathbb{Z}[Y]$ factorization identities (`lines 940–953`) are exact; cross-$k$ collision check uses $\beta^{60}$ (`lcm(2..6) = 60`), exact.
- **Earliest gap / repair obligations:** None.

---

### 3.7 Claim D7 — Reflection of Upper Approximants ($F$ vs. $F \cup (A - F)$)

- **Locations:** `notes/phase80/Bases/README.md:25, 56`; `notes/phase80/Bases/check_bases80.py:365–384`; `notes/phase80/Bases/expected_output.txt:3`.
- **Verdict:** **REVISE.**
- **What is verified:**
  - For $\beta = \sqrt{p/q} \in F(I)$, the reflected primitive minimal polynomial of $A - \beta$ is $q X^2 - 2 A q X + (q A^2 - p)$ (primitive since $\gcd(q, p) = 1$, linear coefficient $-2 A q \ne 0$, so $A - \beta \notin F$).
  - Phase 79 Lemma 2 gives $K(2, 3) = \max(1 + 3 + 9, 1 + 6, 1) = 13$, and `check_bases80.py:366–383` verifies $H(3 - \beta)/H(\beta) \in [2/5, 1591/200] \subset [1/13, 13]$ over all non-square reduced pairs with $p \le 200$ (extremes attained at $15/1 \mapsto 6/15 = 2/5$ and $200/199 \mapsto 1591/200$).
  - The counting exponent of $F \cup (A - F)$ on a compact interval is indeed still $2$, since $H(A - \beta) \asymp_A H(\beta)$.
- **Earliest gap / faulty implication (`README.md:25, 56`):**
  - `README.md:25`: *"Reflecting upper approximants enlarges the admissible working-base family to $F \cup (A - F)$; heights and score are unchanged."*
  - `README.md:56`: *"The enlargement changes neither the counting exponent nor the score... the score of the enlarged family is their maximum."*
  - This conflates two distinct objects:
    1. Using working bases $\beta \in F$ to expand $x$ (when $\beta < x$) and working bases $A - \beta \in A - F$ to expand **$A - x$** (when $\beta > x$). This measures the two-sided Diophantine score $S^F(x) = \max(S^{F,-}(x), S^{F,+}(x))$ of $F$ alone — it does not approximate $x$ by elements of $A - F$.
    2. Treating the enlarged family $F_{\mathrm{enl}} := F \cup (A - F)$ as an admissible family of approximants to $x$ itself, with score $S^{F_{\mathrm{enl}}}(x) = \limsup_{\gamma \in F \cup (A - F),\, \gamma \ne x} -\log|x - \gamma|/\log H(\gamma)$.
- **Hostile counterexample (for reading 2):**
  - Take $x = \sqrt{2} \in (1, 2)$ and $A = 3 > x + 1$.
  - For $F$ alone, $x^2 = 2 \in \mathbb{Q}$, so $S^F(\sqrt{2}) = \mu_{\mathrm{sq}}(2) = 1$ (Corollary 4(a)).
  - For $\gamma = 3 - \beta \in 3 - F$, we have $|x - \gamma| = |(3 - \sqrt{2}) - \beta|$ and $H(\gamma) \asymp H(\beta)$, so the $(3 - F)$-contribution to the score at $x = \sqrt{2}$ is $S^F(3 - \sqrt{2}) = \mu_{\mathrm{sq}}((3 - \sqrt{2})^2) = \mu_{\mathrm{sq}}(11 - 6\sqrt{2}) = 2$ (since $11 - 6\sqrt{2}$ is an irrational quadratic; by Corollary 3 and Roth).
  - Therefore $S^{F \cup (3 - F)}(\sqrt{2}) = \max(1, 2) = 2 \ne 1 = S^F(\sqrt{2})$! (And conversely, relative to *lower-only* $F$-bases for $x$, adding reflected upper approximants strictly increases the score whenever $S^{F,+}(x) > S^{F,-}(x)$, as `README.md:56` itself acknowledges in its next sentence.)
- **Repair obligations:** Revise `README.md:25` and `README.md:56` to state explicitly that (i) pairing working bases $A - \beta \in A - F$ strictly with the reflected target $A - x$ computes the unchanged two-sided score $S^F(x) = \max(S^{F,-}(x), S^{F,+}(x))$ (with heights within the Lemma 2 constant $K(2, A)$ and counting exponent $2$), whereas (ii) allowing $A - F$ as *approximants to $x$ itself* enlarges the score to $\max(\mu_{\mathrm{sq}}(x^2), \mu_{\mathrm{sq}}((A - x)^2))$, which strictly increases at e.g. $x = \sqrt{2}, A = 3$ ($1 \to 2$).

---

### 3.8 Claim D8 — Golden Mean Map, Admissible Words, Parry Density, and Cylinder Masses

- **Locations:** `notes/phase80/Bases/README.md:26, 133–150`; `notes/phase80/Bases/check_bases80.py:987–1138, 1388–1419`; `notes/phase80/Bases/expected_output.txt:134–153, 214–221`.
- **Verdict:** **ACCEPT WITH MINOR REVISIONS.**
- **Independent reconstruction:**
  - $T(x) = \varphi x - \lfloor \varphi x \rfloor$ on $[0, 1)$, $d_1 = 0$ on $[0, \varphi^{-1})$, $d_1 = 1$ on $[\varphi^{-1}, 1)$, mapping $[1] \to [0, \varphi^{-1}) = [0]$, so `11` is forbidden.
  - Endpoint convention: $1 \notin [0, 1)$, greedy $1 = 0.11$, quasi-greedy $1 = 0.(10)^\infty$, $1/\varphi = 0.1$ (greedy) $= 0.0(10)^\infty$ (non-greedy). Infinite greedy sequences on $[0, 1)$ are exactly those with no `11` and no tail `(10)^\infty`; admissible length-$n$ words number $F_{n+2}$.
  - Parry density: $h(x) = c(1 + \varphi^{-1} \mathbf{1}_{x < \varphi^{-1}})$ with $c = \frac{\varphi + 2}{5} = \frac{\varphi^2}{\varphi + 2}$ (verified: $(\varphi + 2)^2 = 5\varphi^2$). Normalization: $c\varphi \cdot \varphi^{-1} + c(1 - \varphi^{-1}) = c(3 - \varphi) = \frac{(\varphi + 2)(3 - \varphi)}{5} = 1$. Perron–Frobenius: on $[0, \varphi^{-1})$, $(c\varphi + c)/\varphi = c\varphi = h(x)$; on $[\varphi^{-1}, 1)$, $c\varphi/\varphi = c = h(x)$.
  - Cylinder mass formula: $\mathrm{Leb}([w]) = \varphi^{-n - \varepsilon_n}$ and $h|_{[w]} \equiv \frac{\varphi^{3 - \varepsilon_1}}{\varphi + 2}$, so $\mu[w] = \frac{\varphi^{3 - n - \varepsilon_1 - \varepsilon_n}}{\varphi + 2}$ (including $n = 1$, where $\varepsilon_1 = \varepsilon_n$: $\mu[0] = \varphi^2/(\varphi + 2)$, $\mu[1] = 1/(\varphi + 2)$, sum $= 1$). Exact Markov transition matrix $P(0 \to 0) = \varphi^{-1}$, $P(0 \to 1) = \varphi^{-2}$, $P(1 \to 0) = 1$, stationary $(\varphi^2, 1)/(\varphi + 2)$.
  - *Independent error-bound audit of 2,500-digit enclosures (`check_bases80.py:1388–1408`):* At $S = 10^{720}$, for $\pi - 3$ via Machin's formula `16 * arctan_inv_int(5, S) - 4 * arctan_inv_int(239, S)`, the accumulated integer-division error across $\approx 516$ terms ($n = 5$) and $\approx 152$ terms ($n = 239$) is strictly bounded by $16 \cdot 521 + 4 \cdot 155 = 8{,}956 < 10^4$, so `pv ± 10^4` is a valid enclosure. For $e - 2$, $450! \gg 10^{720}$ and $450$ floor divisions give error $< 450 < 1000$, so `ev - 2*S ± 1000` is valid. Since every cylinder $[w]$ is a connected interval, agreement of the first 2,500 greedy digits at both endpoints rigorously certifies all 2,500 digits.
- **Earliest gap (minor prose/output inaccuracy):** `README.md:149`, `check_bases80.py:1403`, and `expected_output.txt:214` claim an enclosure width of `4·10^-720` for all three constants, whereas `check_bases80.py:1390, 1394, 1401` actually uses `4e-720` ($\sqrt{2}-1$), `2e-716` ($\pi-3$), and `2e-717` ($e-2$).
- **Repair obligations:** Replace `width 4e-720` with `width ≤ 2e-716` (or list the three widths) in `README.md:149`, `check_bases80.py:1403`, and `expected_output.txt:214`.

---

### 3.9 Claim D9 — Orbit Iteration vs. Power Reduction vs. Integer Multiplication

- **Locations:** `notes/phase80/Bases/README.md:27, 151–160`; `notes/phase80/Bases/check_bases80.py:1141–1189`; `notes/phase80/Bases/expected_output.txt:155–168`; `NormalityChecker/Phase78Multipliers.lean:44–50, 236–239`.
- **Verdict:** **ACCEPT WITH MINOR REVISIONS.**
- **Independent reconstruction:**
  - (a) $T^n x = \varphi^n x - P_n$ with $P_n = \sum_{k=1}^n d_k \varphi^{n-k} \in \mathbb{Z}[\varphi]$: immediate induction; $x = 1/2$ gives $P_2 = 1 \in \mathbb{Z}$ (agrees for $n \le 2$) and $P_3 = \varphi \notin \mathbb{Z}$ (differs from $n = 3$).
  - (b) $T(M_m x) \equiv \varphi m x - \varphi \lfloor m x \rfloor \pmod 1$ and $M_m(T x) = \operatorname{fract}(m(\varphi x - d_1)) = \operatorname{fract}(m \varphi x) \equiv \varphi m x \pmod 1$ since $m d_1 \in \mathbb{Z}$. Subtracting gives $T(M_m x) - M_m(T x) \equiv -\varphi \lfloor m x \rfloor \pmod 1$. Since both lie in $[0, 1)$ and $\varphi \notin \mathbb{Q}$, equality holds iff $\lfloor m x \rfloor = 0$. Sound.
  - (c) Replacing $\varphi$ by integer $b$ makes $-b\lfloor m x \rfloor \in \mathbb{Z}$, so $T_b M_m = M_m T_b$ identically.
- **Earliest gap (minor Lean cross-reference error):** `README.md:155` and `check_bases80.py:1188` state that $T_b M_m = M_m T_b$ "is the identity `shift_add` used in GF-589." Inspecting `NormalityChecker/Phase78Multipliers.lean` shows that `shift_add` (`lines 44–50`) is actually `shift b x (n + i) = Int.fract (b^i * shift b x n)` (power reduction vs. orbit iteration, corresponding to Proposition 8(a)), whereas multiplier commutation `shift b (m * x) n = Int.fract (m * (b^n * x))` ($T_b^n M_m = M_m T_b^n$) is used inside `cut_card` at `lines 236–239` (`hsm`, `hsl`).
- **Repair obligations:** Fix the Lean reference in `README.md:155` and `check_bases80.py:1188` to cite `cut_card` (`lines 236–239`) for $T_b M_m = M_m T_b$ and `shift_add` (`lines 44–50`) for $T_b^{n+i} x = \operatorname{fract}(b^i T_b^n x)$.

---

### 3.10 Claim D10 — Refutations of Naive `GF-589` at $\beta = \varphi$ (Theorem 9)

- **Locations:** `notes/phase80/Bases/README.md:28, 163–186`; `notes/phase80/Bases/check_bases80.py:1204–1343`; `notes/phase80/Bases/expected_output.txt:172–201`.
- **Verdict:** **ACCEPT.**
- **Independent reconstruction:**
  - *(i) Power form fails on all of $\mathbb{Q}(\sqrt{5})$:* With $D = \operatorname{lcm}(\operatorname{den}(a), \operatorname{den}(b))$ for $x = a + b\varphi$, $z = D \varphi^n x \in \mathbb{Z}[\varphi]$ has $\operatorname{Tr}(z) = z + z' \in \mathbb{Z}$, so $\|D \varphi^n x\| \le |z'| = D |x'| \varphi^{-n} \to 0$. Thus for every $Q \ge D$ and every $\delta > 0$, no cut $n \ge N$ separates once $N \ge N_0(x, Q, \delta)$.
  - *(ii) Orbit form fails on terminating $x$:* $T^n x = 0$ for $n \ge \mathrm{length}(x)$ gives $\|q T^n x\| = 0$ for all $Q \ge 1$; e.g. $\varphi^{-k} \in \mathbb{Z}[\varphi] \setminus \mathbb{Q}$ ($k \ge 1$).
  - *(iii) Orbit form fails on non-terminating irrational $x = (\varphi - 1)/2 = 1/(2\varphi) = 0.(001)^\infty$:* Exact 3-cycle $\{z_0, z_1, z_2\} = \{(\varphi-1)/2, 1/2, \varphi/2\}$. At $Q = 5$, threshold $1/(5 \varphi^2) = (2 - \varphi)/5 = 0.0763932\dots$:
    - $z_0$: $q = 3 \implies \|3 z_0\| = (5 - 3\varphi)/2 = 0.0729490\dots < (2 - \varphi)/5$ (exact check: $13\varphi > 21 \iff 845 > 841$).
    - $z_1$: $q = 2 \implies \|2 z_1\| = 0$.
    - $z_2$: $q = 5 \implies \|5 z_2\| = (5\varphi - 8)/2 = 0.0450850\dots < (2 - \varphi)/5$ (exact check: $61 > 27\sqrt{5} \iff 3721 > 3645$).
    - Independently verified for $Q = 21, 22$ as well — and in fact $x = (\varphi - 1)/2$ refutes `N-orb(φ)` for **infinitely many $Q$**: every Fibonacci number $Q = F_{6m+2}$ ($5, 21, 377, 6765, \dots$), via $q = F_{6m+1}$ at $z_0$ ($\|q z_0\| \approx \frac{\varphi}{2\sqrt{5} Q} \approx 0.3618/Q < 0.3820/Q$), $q = 2$ at $z_1$, and $q = F_{6m+2}$ at $z_2$ ($\|q z_2\| \approx \frac{1}{2\sqrt{5} Q} \approx 0.2236/Q$).
  - *Minor checker polish:* `check_bases80.py:1212` checks `(PHI + ONE).val() * abs(z.val()) < 1` in 60-digit `Decimal` while line 1213 prints `(exact in Q(sqrt5))`; replacing line 1212 with `elt_lt((PHI + ONE) * (z if z.sgn() >= 0 else -z), ONE)` makes the check literally exact in $\mathbb{Q}(\sqrt{5})$.
- **Earliest gap / repair obligations:** None blocking (optional exact-`E` cleanup at `check_bases80.py:1212`).

---

### 3.11 Claim D11 — Restricted Analogues G1, G2, and G3

- **Locations:** `notes/phase80/Bases/README.md:29, 188–202, 238`; `notes/phase80/Bases/check_bases80.py:1307–1319, 1346–1386`; `notes/phase80/Bases/expected_output.txt:187–195, 203–213`.
- **Verdict:** **REVISE** (the theorems G1, G2, and G3 are **all mathematically true**, but the proofs and table contain three localized inequality/rounding bugs and one missing `External input` evidence label).
- **Independent reconstruction & adversarial attack:**
  - **Theorem G1 ($x \notin \mathbb{Q}(\sqrt{5})$, constant $1/(3 Q^2)$, sharp in hypothesis):**
    - Proof architecture is completely sound: assuming $|q_n y_n - a_n| < \delta = 1/(3 Q^2)$ for all $n \ge N$, clearing denominators in $y_{n+2} - y_{n+1} - y_n = 0$ yields an integer $J = -(q_n q_{n+1} E_{n+2} - q_n q_{n+2} E_{n+1} - q_{n+1} q_{n+2} E_n)$ satisfying $|J| < 3 Q^2 \delta = 1$, hence $J = 0$. Thus $r_n = a_n/q_n$ and $e_n = y_n - r_n$ satisfy the Fibonacci recurrence with $|e_n| < \delta < 1$. Boundedness forces $e_{N+j} = B \psi^j$, while $r_{N+j} = A' \varphi^j + B' \psi^j$ with $A', B' \in \mathbb{Q}(\sqrt{5})$. Dividing $\varphi^N x \cdot \varphi^j = A' \varphi^j + (B + B') \psi^j$ by $\varphi^j$ and letting $j \to \infty$ gives $x = \varphi^{-N} A' \in \mathbb{Q}(\sqrt{5})$, contradiction. Sharpness follows from Theorem 9(i).
    - **Defect 1 (`README.md:190`):** Writes `so |J| ≤ 3 Q² δ < 1 and J = 0`. Since $\delta = 1/(3 Q^2)$, $3 Q^2 \delta = 1$ (not $< 1$). The strict inequality is at the first sign: `|J| < 3 Q² δ = 1` (because $|E_k| < \delta$ strictly and $1 \le q_k \le Q$).
  - **Theorem G2 (infinitely many digits $1$, constant $1/(9 Q^4)$):**
    - Hypothesis check: infinitely many $1$s $\iff$ non-terminating greedy expansion; any terminating $x \in [0, 1)$ lies in $\mathbb{Z}[\varphi]$ since $\varphi^{-1} = \varphi - 1 \in \mathbb{Z}[\varphi]$, so $x \notin \mathbb{Z}[\varphi]$ automatically satisfies the hypothesis (without needing Frougny–Solomyak).
    - Proof architecture is completely sound (and in fact shows that for every $n \ge N$ with $d_{n+1} = 1$, at least one of $n$ or $n+1$ satisfies the $1/(9 Q^4)$ separation!): assuming $|q_k t_k - a_k| < \delta = 1/(9 Q^4)$ at $n$ and $n+1$, we have $0 \le a_k \le q_k$, $t_n \ge 1/\varphi$, $t_{n+1} = \varphi t_n - 1$, and $|A - \varphi B| < \varphi^2 \delta Q^2 = \varphi^2/(9 Q^2) < 0.2909$ with $A = a_{n+1} q_n + q_n q_{n+1}$ and $B = a_n q_{n+1} \in [0, Q^2]$. If $B = 0$, then $a_n = 0$ and $t_n < \delta \le 1/9 < 1/\varphi$, contradiction. If $B \ge 1$, then $A^2 - A B - B^2 = (A - \varphi B)(A - \psi B) \in \mathbb{Z} \setminus \{0\}$ and $|A - \psi B| = |(A - \varphi B) + \sqrt{5} B| < 0.2909 + \sqrt{5} Q^2 < 1 + \sqrt{5} Q^2 \le (1 + \sqrt{5}) Q^2$, whence
      $$|A - \varphi B| > \frac{1}{(1 + \sqrt{5}) Q^2} > \frac{\varphi^2}{9 Q^2},$$
      contradiction — because algebraically $\varphi^2 (1 + \sqrt{5}) = \frac{3 + \sqrt{5}}{2}(1 + \sqrt{5}) = 4 + 2\sqrt{5} < 9$ (as $(2\sqrt{5})^2 = 20 < 25 = 5^2$).
    - **Defect 2 — Literally false intermediate inequality (`README.md:194`):** Writes
      `so |A − φB| > 1/(1 + √5 Q²) ≥ 1/(3.236 Q²) > φ²/(9 Q²)`.
      **Hostile example ($Q = 1$):** Since $\sqrt{5} = 2.236067977\dots$, we have $1 + \sqrt{5} = 3.236067977\dots > 3.236$, so
      $$\frac{1}{1 + \sqrt{5} \cdot 1^2} = 0.3090169944\dots < 0.3090234858\dots = \frac{1}{3.236 \cdot 1^2}.$$
      Rounding $1 + \sqrt{5}$ *downward* to `3.236` in a denominator reverses the inequality at $Q = 1$.
    - Also at `README.md:238` (Lean candidate (d)), the norm-form lemma `|A − φB| ≥ 1/(1 + √5|B|)` requires the explicit hypothesis $B \ne 0$ (otherwise $A = B = 0$ gives $0 \ge 1$, false; for all $A \in \mathbb{Z}, B \in \mathbb{Z} \setminus \{0\}$, the lemma holds).
  - **Theorem G3 (Lebesgue-a.e. $x$, constant $1/(4 Q)$, lower density $\ge 0.41$):**
    - For each $q \in \{1, \dots, Q\}$, $\mathrm{Leb}(\{t \in [0, 1) : \|q t\| < 1/(4 Q)\}) = 2/(4 Q) = 1/(2 Q)$, so $\mathrm{Leb}(B_Q) \le 1/2$.
    - Since $\max h = c\varphi = \frac{5 + 3\sqrt{5}}{10} = 1.17082039\dots$, we get $\mu(B_Q) \le \frac{5 + 3\sqrt{5}}{20} = 0.585410\dots < 0.586$, hence $\mu(G_Q) = 1 - \mu(B_Q) \ge 0.414589\dots > 0.414 > 0.41$.
    - By ergodicity of $T_\varphi$ for $\mu$ and Birkhoff's ergodic theorem, the actual limiting visit frequency to $G_Q$ equals $\mu(G_Q) \ge 0.414$ on a $\mu$-full-measure (hence Lebesgue-full-measure, as $0 < c \le h \le c\varphi < \infty$) set $\Omega_Q$; intersecting $\bigcap_{Q \ge 1} \Omega_Q$ yields the simultaneous statement for all $Q \ge 1$.
    - **Defect 3 (`README.md:198`):** Writes `With h ≤ cφ = 1.1708, μ(B_Q) ≤ 0.586`, truncating the upper bound $c\varphi = 1.17082039\dots$ downward to `1.1708` (so `h ≤ 1.1708` is strictly false on $[0, \varphi^{-1})$, though $\mu(B_Q) \le 0.586$ and $\mu(G_Q) \ge 0.414$ remain true).
    - **Defect 4 — Evidence label omission (`README.md:29`):** D11 is labeled solely `Paper proof`, whereas Theorem G3 relies on ergodicity of $T_\varphi$ for $\mu$ (Rényi 1957, Parry 1960) and Birkhoff's ergodic theorem — the exact dependency labeled `External input` in §7 (`README.md:145`) and D12 (`README.md:30`). Also note `check_bases80.py` tests G1 (§10) and G2 on cycles (§9), but does not include any numerical check for G3.
- **Repair obligations:**
  1. In `README.md:190` (G1), replace `|J| ≤ 3 Q² δ < 1` with `|J| < 3 Q² δ = 1`.
  2. In `README.md:194` (G2), replace `≥ 1/(3.236 Q²)` with `≥ 1/((1 + √5) Q²) > φ²/(9 Q²)` (noting $\varphi^2 (1 + \sqrt{5}) = 4 + 2\sqrt{5} < 9$, or using the upper bound `3.237`), and add `B ≠ 0` to `README.md:238` candidate (d).
  3. In `README.md:198` (G3), replace `h ≤ cφ = 1.1708` with `h ≤ cφ = (5 + 3√5)/10 < 1.1709`.
  4. In `README.md:29`, separate the evidence label of D11 as `Paper proof (G1, G2); External input for ergodicity/Birkhoff (G3)` (or split G3 into its own row D11′).

---

### 3.12 Claims D12, D13, and D14

- **D12 (`README.md:30, 145, 149`, `check_bases80.py:1128–1137, 1388–1419`) — Verdict: ACCEPT.**
  - Ergodicity of $([0, 1), T_\varphi, \mu)$ (Rényi 1957, Parry 1960) plus Birkhoff's ergodic theorem applied to indicator functions of the countably many admissible cylinders $[w]$, combined with mutual absolute continuity of $\mu$ and Lebesgue measure, rigorously yields limiting word frequency $\mu[w]$ (not $2^{-|w|}$) for Lebesgue-a.e. $x$. Properly labeled `External input`. Non-invariance of Lebesgue measure (marginal of $\{d_n = 1\}$ oscillating toward $1/(\varphi + 2) = 0.27639\dots$) and finite 2,500-digit tables are clearly labeled as measurements, not normality evidence.
- **D13 (`README.md:31, 161`, `check_bases80.py:1189–1200`) — Verdict: ACCEPT.**
  - Both exact witnesses — $\beta = 3/2, x = 1/2$ ($T^3(1/2) = 3/16 \ne 11/16 = \operatorname{fract}((3/2)^3 / 2)$) and $\beta = \varphi, x = 1/2$ ($T^3(1/2) = 1/2 \ne \operatorname{fract}(\varphi^3 / 2) = 0.11803\dots$) — rigorously confirm that neither Phase 79 Lemma R nor a raw-power cut theorem (like G1) supplies a greedy $\beta$-shift theorem without an additional transfer.
- **D14 (`README.md:32, 229–236`) — Verdict: ACCEPT.**
  - All five open items (Parry-normality of $M_m x$ for Parry-normal $x$, joint tails deferred to Phase 81, sharp $Q$-exponents in G1 and G2, $\mu_{\mathrm{sq}} \ge 2$ for composite $k$, exact value of $\mu_{\mathrm{sq}}(x^2) \in [2, 3]$ in Theorem 5) are genuinely open within the package and accurately scoped.

---

## 4. External-Input Verification Summary

| Cited External Result | Where Used | Verification Status | Notes |
| --- | --- | --- | --- |
| Roth's theorem ($\mu(\alpha) = 2$ for algebraic irrational $\alpha$) | D5′ (`README.md:23, 92`) | **Confirmed** | Classical (Roth 1955); properly labeled `External input`. |
| Continued fraction of $e^2 = [7; (3m-1, 1, 1, 3m, 12m+6)_{m \ge 1}]$ | D5′ (`README.md:23, 92, 103`) | **Confirmed with attribution polish** | Pattern is genuine and gives $\mu(e^2) = 2$. Euler (1737/1744) gave the foundational Riccati/CF method for $e$ and $(e^2-1)/(e^2+1)$; Hurwitz (1896) formalized the 5-block Hurwitz CF of $e^2$. Certified for 114 terms in `check_bases80.py`. |
| Capelli's irreducibility theorem (Lang, *Algebra*, Ch. VI, Thm. 9.1) | D6 (`README.md:127`) | **Confirmed** | Exact chapter and theorem number; $c > 0$ excludes $-4 \mathbb{Q}^4$. |
| Rényi (1957) & Parry (1960), ergodicity of $T_\varphi$ for Parry measure $\mu$ | D8/D12 (`README.md:145`), D11/G3 (`README.md:198`) | **Confirmed** | Classical; properly labeled `External input` in D12, must also be flagged in D11 (for G3). |
| Frougny–Solomyak (1992), *Ergodic Theory Dynam. Systems* **12**, 713–723 | D10 context (`README.md:177`) | **Confirmed** | Property (F) for Pisot base $\varphi$; used strictly as context, not as a proof dependency. |

---

## 5. Checker Audit & Hail Replay Receipt

### 5.1 Static Audit of `notes/phase80/Bases/check_bases80.py`

- **Zero `assert` statements:** Confirmed via Python AST parse (`AST_ASSERTS: 0`). All 1,742,878 exact checks pass through `require()`, so `-O` strips nothing.
- **Exact arithmetic & directed rounding:**
  - `E` (`lines 188–242`) and `floor_phi` (`lines 1032–1040`): exact $\mathbb{Q}(\sqrt{5})$ arithmetic with integer-`isqrt` floor/sign decisions verified sound for positive, zero, and negative irrational parts.
  - `ln_int`, `ln_frac`, `fl` (`ROUND_FLOOR`), `ce` (`ROUND_CEILING`): every certified bound widens by `MARG = 10^-50` and rounds outward. Independent 100-digit re-evaluation confirmed all 11 upper bounds in §5A (`5.3729`…`3.3334`) and all 6 lower bounds in §5B (`0.999`…`6.990`) are strictly valid. No printed `>=`/`<=` bound in `expected_output.txt` bypasses outward rounding.
  - Minor code cleanups (non-blocking): dead variable `err_hi_ln` (`line 791`) and dead list `targets` (`lines 1350–1356`); `line 1212` uses `.val()` Decimal instead of exact `E` comparison; `line 726` omits `/9` in displayed `Q_{j-1}`; `line 1188` misattributes `shift_add`; `line 1403` states `width 4e-720` instead of `width <= 2e-716`.

### 5.2 Independent Hail Replay

- **Environment:** Remote Linux build server `Hail` via `ssh -o BatchMode=yes hail` (`Linux Hail 7.0.0-43-generic #43-Ubuntu SMP PREEMPT_DYNAMIC Fri Oct 23 13:25:25 UTC 2026 x86_64 GNU/Linux`, `Python 3.14.4`). Not WSL. Executed in a private temporary directory `/tmp/p80-d-review.Ph7UMD` removed automatically via `trap 'rm -rf "$T"' EXIT`. Neither `~/wave3b-timing` nor `~/phase79-hail` was touched.
- **Transfer method:** Exported raw LF blobs from commit `47a2a8be2b261e178c8487fc5eb2a685b8fc56f9` via `git -c core.autocrlf=false archive --format=tar HEAD notes/phase80/Bases` streamed over SSH stdin into `tar -xf - -C "$T"`.
- **Commands & Results:**
  - `sha256sum check_bases80.py` → `5728f221cc42225aac6156e593f902f273fddfefc2ff8c61a7a3287a370a471e` (matches git LF blob and `README.md:251`).
  - `sha256sum expected_output.txt` → `917a90e402b720b431a323f5d892613fd86d5b8dbd81200dfb56f9eddb17cdc1` (223 lines; matches git LF blob and `README.md:251`).
  - `/usr/bin/time -p python3 -I -B check_bases80.py > out_n.txt` → exit `0`, `real 2.59s` (`user 2.58s`, `sys 0.01s`), SHA-256 `917a90e402b720b431a323f5d892613fd86d5b8dbd81200dfb56f9eddb17cdc1`.
  - `/usr/bin/time -p python3 -I -B -O check_bases80.py > out_o.txt` → exit `0`, `real 2.65s` (`user 2.63s`, `sys 0.01s`), SHA-256 `917a90e402b720b431a323f5d892613fd86d5b8dbd81200dfb56f9eddb17cdc1`.
  - `cmp out_n.txt out_o.txt` → exit `0` (**byte-identical**).
  - `cmp out_n.txt expected_output.txt` → exit `0` (**byte-identical**, 223 lines, 1,742,878 exact requirements passed).

---

## 6. Consolidated Wave 3 Repair Checklist

1. **D7 (`README.md:25, 56`):** Disambiguate working-base enlargement ($A - \beta$ paired strictly with $A - x$, preserving the two-sided score $S^F(x)$) from approximant-family enlargement ($F \cup (A - F)$ approximating $x$, which strictly increases the score at $x = \sqrt{2}, A = 3$ from $1$ to $2$).
2. **D11 (`README.md:29, 190, 194, 198, 238`):**
   - Fix G1 (`line 190`): `|J| < 3 Q² δ = 1`.
   - Fix G2 (`line 194`): replace false `≥ 1/(3.236 Q²)` with `≥ 1/((1 + √5) Q²) > φ²/(9 Q²)` via $\varphi^2(1 + \sqrt{5}) = 4 + 2\sqrt{5} < 9$; add `B ≠ 0` to `line 238` candidate (d).
   - Fix G3 (`line 198`): replace `h ≤ cφ = 1.1708` with `h ≤ cφ = (5 + 3√5)/10 < 1.1709`.
   - Fix evidence label (`line 29`): separate G3's `External input` (Rényi–Parry ergodicity + Birkhoff) from G1/G2's `Paper proof`.
3. **D9 (`README.md:155`, `check_bases80.py:1188`):** Cite `cut_card` (`NormalityChecker/Phase78Multipliers.lean:236–239`) for $T_b M_m = M_m T_b$ rather than `shift_add`.
4. **D4 & D8 (`README.md:115, 149`, `check_bases80.py:726, 737, 1403`):** Display `10^(%d)/9` under `Q_{j-1}`, note `q > 1` for the 3 square convergents of $s_6$, and state `width ≤ 2e-716` (or individual widths `4e-720`, `2e-716`, `2e-717`) for the 2,500-digit enclosures, then regenerate `expected_output.txt` and refresh SHA-256 digests in `README.md:251`.
