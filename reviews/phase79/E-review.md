# Phase 79 · Wave 2 Independent Cross-Provider Review · Package E (Algebraic bases and near misses)

- **Reviewed commit SHA:** `e25a83499559ea80b490f19b8299dd57e7411b40`
- **Assigned files audited:**
  - `notes/phase79/Bases/README.md`
  - `notes/phase79/Bases/check_bases.py` (git blob SHA-256 `7f5d4f091aab2536784c96c5a4ae12356b15ccdae66f9ba2fbdfb7e2f48d6b4a`, 41,279 bytes, LF)
  - `notes/phase79/Bases/expected_output.txt` (git blob SHA-256 `b11d004ec7f8a52fb06c91178d6bdf5f65ed7dcdc6f745d8f48711dad8291ebf`, 124 lines, 10,794 bytes, LF)
- **Primary reference sources inspected:** `AGENTS.md`, `docs/phase79-dispatch.md` (§E), `docs/representation-geometry.md` (§Algebraic bases), `NormalityChecker/Phase78Multipliers.lean`.
- **Reviewer scope note:** Independent adversarial audit of Claims E1–E10 and independent Hail replay of `check_bases.py`. *Cross-model review is not independent human peer review.*

---

## 1. Executive Summary

Package E's core mathematical architecture is sound, honest about its scope (explicitly labeling the Koksma translation as a classical reformulation rather than a novel normality theorem), and faithfully aligned with `docs/phase79-dispatch.md` §E. The Hail replay of `check_bases.py` succeeds byte-identically in both `python3 -I -B` and `python3 -I -B -O`.

However, adversarial auditing uncovered **one systematic numerical-certification bug in `check_bases.py`** and **several localized logical/hypothesis gaps** that require narrow repair before Wave 3 integration:

1. **Upward rounding of four "certified" `>=` lower bounds (`check_bases.py:269-274`, affecting E5/§4 and E6/§5.1):** The display helpers `d3` and `d4` use default `ROUND_HALF_EVEN` rather than `ROUND_FLOOR`. As a result, four printed lower bounds strictly exceed the true values and are literally false:
   - Nearest degree-$\le 2$ unit to $\sqrt{2}$: printed `>= 0.204` (`expected_output.txt:92`, `README.md:130`), true $\varphi - \sqrt{2} = 0.2038204\dots < 0.204$.
   - Cubic quadratic search `(27, -11, -29)`: printed `exponent>=3.360` (`expected_output.txt:63`, `README.md:114`), true `3.3595523... < 3.360`.
   - Cubic quadratic search `(13, -14, -3)`: printed `exponent>=3.355` (`expected_output.txt:64`; `README.md:114` prints `3.36`), true `3.3547105... < 3.355`.
   - Liouville `n=4`: printed `-log r/log H >= 4.9906 (certified)` (`expected_output.txt:82`), true `4.9905754... < 4.9906`.
2. **Missing window intersection in Lemma 1(3) (E1, `README.md:34`):** Asserts $L = m - 1$ is constant on all of $[\beta^{-m}, \beta^{-m+1})$, which exits the window $x < \beta^2$ whenever $1 < \beta < \varphi$ and $r \ge \beta^2 - \beta$ (explicit counterexample: $\beta = \sqrt{2}, m = 2, r = 3/5$).
3. **Division by zero at $H(\alpha) = 1$ in Proposition 3 (E4, `README.md:72-76`):** Missing hypothesis $H(\alpha) \ge 2$ (explicit counterexample: $\alpha = \varphi \in W^+_3(\sqrt{2})$ has $H(\varphi) = 1$, $\log H(\varphi) = 0$). Also garbled wording for the Lemma 2 denominator shift and an unstated real-vs-complex $\alpha$ distinction when importing external transcendental bounds for $d \ge 3$.
4. **Missing hypotheses in Proposition 7 (E10, `README.md:148`):** Needs $H : F \to [1, \infty)$, $\gamma \ge 0$, and restriction of the finiteness conclusion to $\alpha \in F \cap [a, b]$ (explicit counterexample using $F \setminus [a, b]$ with $H = 1$); proof should also note countable union over $E_m = \gamma + 1/m \downarrow \gamma$ and include the two-line proof of $N_T(T) \le CT$ ($\gamma = 1$).
5. **Expositional / factual inaccuracies in §3.3(b), §4, §5.2, §7:**
   - §3.3(b) (`README.md:94`) attributes Schmidt's Subspace Theorem (Ch. VI Cor. 1E) only to the lower bound, omitting that for $d < r - 1$ it is also needed for the upper bound $w_d^*(x) \le d$ and must be paired with Wirsing's transference inequality (or Schmidt Ch. VIII) to deduce the lower bound $w_d^*(x) \ge d$.
   - §4 (`README.md:118`) claims the greedy algorithm was run on "all $\sqrt{2}$ and $\sqrt[3]{2}$ rows", whereas `check_bases.py:608-643` never calls `greedy()` on the §3 $\sqrt{2}$ Pell rows (only `run_rat`).
   - §7 (`README.md:174`) lists `22, 32, 42, 52, 63, 73` as the "first six" Pell zero runs starting at $7/5$, whereas `check_bases.py:797` slices `runs[1:7]` (omitting `runs[0]` for $7/5$, which has $L = 12$); and $x_A, x_B, x_C$ agree to 58 fractional (59 significant) digits, not 60, due to a decimal carry at the 60th fractional digit (`9`) of $\sqrt{2}$.

### Claim-by-Claim Verdict Table

| Claim | Location | Verdict | Prior Art vs New Work |
| --- | --- | --- | --- |
| **E1** | `README.md:26-43`, `check_bases.py:205-413` | **Needs narrow repair** (Lemma 1(3) upper interval boundary) | Elementary Rényi $\beta$-expansion property; window & exact-power certificate are project work |
| **E2** | `README.md:45-52`, `check_bases.py:312-314,405-412,483-492` | **Verified** | Elementary affine reduction; project construction |
| **E3** | `README.md:54-66`, `check_bases.py:418-493` | **Verified** | Classical height comparison folklore; explicit sharp $K(d, A)$ & box check are project work |
| **E4** | `README.md:68-89` | **Needs narrow repair** ($H(\alpha) \ge 2$, Lemma 2 wording, real-vs-complex $\alpha$) | **Classical reformulation** (explicitly labeled so) |
| **E5** | `README.md:90-118`, `check_bases.py:585-774` | **Verified for §3.3(a); Needs narrow repair** (§3.3(b) Schmidt role, 3 rounded-up `>=` bounds in §4, §4 greedy-run claim) | §3.3(a) elementary proof; §3.3(b)-(c) classical external theorems (Schmidt, Wirsing, Davenport–Schmidt, Sprindžuk, Poëls, Cohn) |
| **E6** | `README.md:122-130`, `check_bases.py:824-859` | **Proof verified; Needs narrow repair** (`>= 0.204` false due to upward rounding) | Elementary unit/Northcott fact; algebraic-base obstruction framing is project work |
| **E7** | `README.md:132-145`, `check_bases.py:860-955` | **Verified with minor caveats** (implicit $x > 1$, §0 scope vs $\omega = \sqrt{2}$, label for (d), `$H \approx 2q^2$`) | Elementary Diophantine height calculation; family conversion & controls are project work |
| **E8** | `README.md:154-171`, `check_bases.py:960-1028`, `Phase78Multipliers.lean` | **Verified** (exact Lean audit, counterexamples, and Lemma R) | Pisot trace convergence is classical; Lean audit, $\beta = 3/2$ failure, and Lemma R are project work |
| **E9** | `README.md:172-177,205-215`, `check_bases.py:775-817` | **Hail replay & core claim verified; Needs minor prose repair** (`runs[1:7]` off-by-one, 59-digit carry) | Indiscernibility argument & Bugeaud (2002) separation are classical/external; 3-number certificate is project work |
| **E10** | `README.md:146-153`, `check_bases.py:873-884` | **Needs narrow repair** ($H \ge 1$, $\gamma \ge 0$, $\alpha \in F \cap [a, b]$, countable $E_m$, explicit proof of $\gamma = 1$) | Classical Borel–Cantelli counting lemma (explicitly labeled "not new") |

---

## 2. Detailed Claim-by-Claim Audit

### 2.1 Claim E1: Greedy $\beta$-Expansion Lower Window & Zero-Run Formula

- **Locations:** `notes/phase79/Bases/README.md:26-43`; `notes/phase79/Bases/check_bases.py:205-413`; `notes/phase79/Bases/expected_output.txt:1-15`.
- **Reconstructed statement & quantifiers:** For every real $x > 1$ and real $\beta$ with $\max(\sqrt{x}, x - 1) < \beta < x$ (the lower window $W^-(x)$), writing $r = x - \beta \in (0, 1)$: (1) $\beta \le x < \beta^2$ and $0 < r < 1$ characterize $W^-(x)$ given $\beta > 1$, and the greedy expansion begins `10.`; (2) the initial fractional zero count $L$ is the unique integer $\ge 0$ satisfying $\beta^{-(L+1)} \le r < \beta^{-L}$, equivalently $L = \lceil -\log r / \log \beta \rceil - 1$; (3) at $r = \beta^{-m}$ ($m \ge 1$), $L = m - 1$ with finite expansion `10.`$0^{m-1}$`1`, $L$ is constant ($= m-1$) on $[\beta^{-m}, \beta^{-m+1})$ and equals $m$ just below $\beta^{-m}$; (4) $\beta = x$ gives $r = 0$, expansion `10.000...`, no first nonzero digit, formula undefined and excluded.
- **Verdict:** **Needs narrow repair** (only on the upper endpoint of the interval in item 3).
- **Verification of parts (1), (2), (4) and boundary controls:**
  - *Equivalence in (1):* Given $\beta > 1$, the conjunction $\beta \le x < \beta^2 \land 0 < x - \beta < 1$ forces $\beta < x$ strictly (from $0 < x - \beta$), $\beta > \sqrt{x}$ (from $x < \beta^2$ and $\beta > 0$), and $\beta > x - 1$ (from $x - \beta < 1$). Conversely, $\beta \in W^-(x)$ implies $\beta > \sqrt{x} > 1$ and all three inequalities. Also $W^-(x) \ne \emptyset$ since $x > 1 \implies \max(\sqrt{x}, x-1) < x$. Because $x < \beta + 1 < 2\beta$ and $x < \beta^2$, $N = 1$, $d_1 = 1$, $r = x - \beta \in (0, 1)$, so $d_0 = 0$ and $s_0 = r$.
  - *Behavior at $\beta = x$, $x - \beta = 1$, and $\beta = \sqrt{x}$:* At $\beta = x$, $\beta \le x < \beta^2$ holds ($x > 1$) but $r = 0$ fails $0 < r < 1$; greedy expansion is `10.000...`, no first nonzero digit, $\log r$ undefined. At $x - \beta = 1$ (with $\beta > \varphi$ so $x < \beta^2$), $d_1 = 1$ leaves remainder $1 = \beta^0$, so $d_0 = 1$ and the integer digits are `11` (not `10`). At $\beta = \sqrt{x}$, $x = \beta^2$ gives $N = 2$ and integer digits `100`. Both negative controls in `README.md:43` (`cbrt2 + 1/2` giving `100.` with actual $L = 7$ vs formula $L = 2$; `9/5, 29/10` giving `11.`) are verified.
  - *Exact-power boundary in (2)–(3):* While fractional digits vanish, $s_j = \beta^j r$. The least $j_0 \ge 1$ with $\beta^{j_0} r \ge 1$ is $j_0 = \lceil -\log r / \log \beta \rceil$, giving $L = j_0 - 1$ and $\beta^{-(L+1)} \le r < \beta^{-L}$. At $r = \beta^{-m}$ ($m \ge 1$), $j_0 = m$, $L = m - 1$, $d_{-m} = \lfloor \beta^m \beta^{-m} \rfloor = 1$, $s_m = 0$, so the expansion terminates as `10.`$0^{m-1}$`1`. Just below $\beta^{-m}$, specifically on $[\beta^{-(m+1)}, \beta^{-m})$, $L = m$; and since $r < \beta^{-m} < \beta^2 - \beta$ whenever $\beta^{-m}$ lies in the window, the entire lower adjacent interval $[\beta^{-(m+1)}, \beta^{-m})$ remains inside $W^-(\beta + r)$.
- **First faulty implication:** `README.md:34` claims "$L$ is constant ($= m-1$) on $[\beta^{-m}, \beta^{-m+1})$". While the *formula* $\lceil -\log r / \log \beta \rceil - 1$ equals $m - 1$ on all of $[\beta^{-m}, \beta^{-m+1})$, the greedy expansion of $x = \beta + r$ leaves the lower window $W^-(x)$ whenever $r \ge \beta^2 - \beta$, which occurs inside $[\beta^{-m}, \beta^{-m+1})$ for the minimal admissible $m$ whenever $1 < \beta < \varphi$.
- **Explicit counterexample:** Take $\beta = \sqrt{2}$, $m = 2$. At $r = \beta^{-2} = 1/2$, $x = \sqrt{2} + 1/2 \approx 1.9142 < 2 = \beta^2$ lies in the window and $L = m - 1 = 1$. Now take $r = 3/5 \in [\beta^{-2}, \beta^{-1}) = [0.5, 0.7071\dots)$. Since $3/5 > 2 - \sqrt{2} = \beta^2 - \beta \approx 0.5858$, we have $x = \sqrt{2} + 3/5 \approx 2.0142 > 2 = \beta^2$. The greedy expansion of $x$ in base $\sqrt{2}$ begins `100.` with remainder $s_0 = x - \beta^2 = \sqrt{2} - 7/5 \approx 0.0142136$, yielding actual fractional zero run $L = 12 \ne 1 = m - 1$. (Similarly, for $\beta = 3/2$ and $m = 1$, $r = 4/5 \in [2/3, 1)$ gives $x = 23/10 > 9/4 = \beta^2$ and integer digits `100`.)
- **Smallest defensible correction:** Replace "on $[\beta^{-m}, \beta^{-m+1})$" in `README.md:34` with "on $[\beta^{-m}, \min(\beta^{-m+1}, \beta^2 - \beta))$ (all of $[\beta^{-m}, \beta^{-m+1})$ whenever $\beta^{-m+1} \le \beta^2 - \beta$, in particular whenever $\beta \ge \varphi$)".
- **Remaining obligations:** Apply this one-line window intersection to `README.md:34`. (Note also `check_bases.py:323` comments "60-digit Decimal" while `getcontext().prec = 40` at line 14; harmless, since `1e-20` is well within 40-digit precision.)
- **Prior art vs new work:** Rényi greedy $\beta$-expansions are classical (Rényi 1957); the explicit window characterization, boundary tests, and 12-digit floating-point failure demonstration (47/180 failures) are clean project-specific exposition and certification.

---

### 2.2 Claim E2: Upper Approximants via Reflection $t \mapsto A - t$

- **Locations:** `notes/phase79/Bases/README.md:45-52`; `notes/phase79/Bases/check_bases.py:312-314, 405-412, 483-492`; `notes/phase79/Bases/expected_output.txt:2-3, 15, 23`.
- **Reconstructed statement & quantifiers:** Fix $x > 1$ and an integer $A > x + 1$ (hence $A \ge 3$). Put $x' = A - x > 1$, $\beta' = A - \beta$, and $W^+_A(x) = (x, \min(x + 1, A - \sqrt{A - x}))$. Then $W^+_A(x)$ is nonempty, and for every $\beta \in W^+_A(x)$, $(x', \beta')$ satisfies $\beta' \in W^-(x')$ with $x' - \beta' = \beta - x$ and $L^+ = \lceil -\log(\beta - x)/\log(A - \beta) \rceil - 1$.
- **Verdict:** **Verified.**
- **Proof check:**
  - $A > x + 1 \iff x' = A - x > 1 \iff \sqrt{A - x} < A - x \iff x < A - \sqrt{A - x}$, so $W^+_A(x)$ is a nonempty open interval right-adjacent to $x$.
  - $\beta \in W^+_A(x) \iff x < \beta < x + 1 \land \beta < A - \sqrt{A - x} \iff \beta' < x' \land \beta' > x' - 1 \land \beta' > \sqrt{x'} \iff \beta' \in W^-(x')$. (Note $\beta' > \sqrt{x'} > 1 > 0$ automatically, so squaring in `README.md:50` is unnecessary though valid.)
  - Reflected exact-power boundary check (`README.md:52`): $\beta = 3 - \varphi$, $x = 3 - \varphi - \varphi^{-m}$, working base $\beta' = \varphi$. Here $x > 1 \iff \varphi^{-m} < 2 - \varphi = \varphi^{-2} \iff m \ge 3$; $x + 1 < 4 - \varphi < 3 = A$; $x' = \varphi + \varphi^{-m} < \varphi + 1 = \varphi^2$ for all $m \ge 1$. Verified for $m = 3 \dots 30$.
  - Window edge for $x = \sqrt{2}, A = 3$: $3 - \sqrt{3 - \sqrt{2}} = 1.740717\dots < \sqrt{2} + 1$, so $1.74$ passes and $1.7408$ fails. Exact.
- **First faulty implication:** None.
- **Smallest defensible correction / remaining obligations:** None.
- **Prior art vs new work:** Elementary affine reduction to Lemma 1; project-specific construction.

---

### 2.3 Claim E3: Naive Primitive Polynomial Height under Reflection

- **Locations:** `notes/phase79/Bases/README.md:54-66`; `notes/phase79/Bases/check_bases.py:418-493`; `notes/phase79/Bases/expected_output.txt:16-23`.
- **Reconstructed statement & quantifiers:** Let $A \ge 2$ ($A \in \mathbb{Z}$), $d \ge 1$, and let $\alpha$ be real algebraic of degree $n \le d$ with primitive minimal polynomial $P \in \mathbb{Z}[t]$. Then $Q(t) = P(A - t)$ is primitive and irreducible of degree $n$ with $Q(A - \alpha) = 0$, $H(A - \alpha) = H(Q)$, and
  $$K(d, A)^{-1} H(\alpha) \le H(A - \alpha) \le K(d, A) H(\alpha), \qquad K(d, A) = \max_{0 \le j \le d} \sum_{i=j}^d \binom{i}{j} A^{i-j} \le \frac{(A+1)^{d+1} - 1}{A}.$$
  Moreover, $K(d, A)$ is sharp over primitive integer polynomials (attained by $P(t) = 1 + t + \dots + t^d$).
- **Verdict:** **Verified.**
- **Proof & sharpness attack:**
  - *Ring involution:* $\phi_A(P)(t) = P(A - t)$ satisfies $\phi_A^2 = \mathrm{id}$ on $\mathbb{Z}[t]$. Therefore $\phi_A$ preserves irreducibility over $\mathbb{Z}$ (and $\mathbb{Q}$) and preserves content: $c \mid P \iff c \mid \phi_A(P)$, so $\operatorname{content}(Q) = \operatorname{content}(P) = 1$. The leading term of $Q$ is $(-1)^n a_n t^n \ne 0$, so $\deg Q = n$. (If the primitive minimal polynomial is canonically normalized to positive leading coefficient, $(-1)^n Q(t)$ has the same naive height $H(Q)$.)
  - *Two-sided bound & upper bound:* $|b_j| = \left|\sum_{i=j}^n a_i \binom{i}{j} A^{i-j}\right| \le H(P) \sum_{i=j}^d \binom{i}{j} A^{i-j} \le K(d, A) H(P)$, giving $H(Q) \le K(d, A) H(P)$, and by involution $H(P) \le K(d, A) H(Q)$. Since $A > 0$, $\binom{i}{j} A^{i-j} \le (A + 1)^i$, summing to $\sum_{i=0}^d (A+1)^i = ((A+1)^{d+1} - 1)/A$.
  - *Sharpness & content check on $P(t) = 1 + t + \dots + t^d$:* $P$ is primitive ($\gcd = 1$, $H(P) = 1$). Its reflection $Q(t) = P(A - t)$ has leading coefficient $b_d = (-1)^d \in \{\pm 1\}$, so **no gcd/content cancellation can ever occur**: $\operatorname{content}(Q) = 1$ identically for all $d \ge 1$ and $A \in \mathbb{Z}$. Every coefficient has $|b_j| = \sum_{i=j}^d \binom{i}{j} A^{i-j}$, so $H(Q) = K(d, A) = K(d, A) H(P)$ genuinely attains equality over primitive integer polynomials.
  - *Real-irreducible caveat verified:* $P(t) = 1 + t + \dots + t^d$ has no real roots for even $d$ and is divisible by $t + 1$ for odd $d \ge 3$. Indeed, for $d = 2$ and any real-rooted quadratic $a_2 t^2 + a_1 t + a_0$ with height $H$, $a_1^2 \ge 4 a_2 a_0$ prevents $a_0$ and $a_2$ from simultaneously reaching $H$ with the same sign, forcing $H(Q)/H(P) \le A^2 + A + 1/4 < A^2 + A + 1 = K(2, A)$ for all $A \ge 2$. The builder's disclaimer ("Real irreducible instances may have a smaller constant; none is claimed", `README.md:64`) is accurate and non-vacuous.
  - Exact reflected polynomials for $7/5$, $\varphi$, $\sqrt[3]{2}$, $\sqrt{2}$ at $A = 3$ and the 13,976-polynomial exhaustive box check are verified.
- **First faulty implication:** None.
- **Smallest defensible correction / remaining obligations:** None (optional minor polish: note that $(-1)^n Q(t)$ restores positive leading coefficient if that normalization is assumed).
- **Prior art vs new work:** Elementary height-comparison folklore; explicit sharp constant $K(d, A)$ and exhaustive check are project work.

---

### 2.4 Claim E4: Koksma Translation (Proposition 3 & Theorem 4)

- **Locations:** `notes/phase79/Bases/README.md:68-89`.
- **Reconstructed statement & quantifiers:** Fix $x > 1$, $d \ge 1$, integer $A > x + 1$. For real algebraic $\alpha \ne x$ of degree $\le d$ in $W^-(x) \cup W^+_A(x)$, set $b(\alpha) = \alpha$ (if $\alpha < x$) or $A - \alpha$ (if $\alpha > x$), $\sigma(\alpha) = L(\alpha)\log b(\alpha)/\log H(\alpha)$, $e(\alpha) = -\log|x - \alpha|/\log H(\alpha)$. Proposition 3 claims $-\log|x - \alpha| - \log b(\alpha) \le L \log b < -\log|x - \alpha|$ and $|\sigma(\alpha) - e(\alpha)| \le c_0/\log H(\alpha)$ with $c_0 = \log \max(x, A - x)$, and that replacing $H(\alpha)$ by $H(A - \alpha)$ does not change the limsup. Theorem 4 claims $S_d(x) := \limsup_{H(\alpha) \to \infty} \sigma(\alpha) = \limsup e(\alpha) = 1 + w_d^*(x) \in [1, \infty]$, independent of $A$, where $w_d^*(x)$ is defined in `README.md:82` as the supremum of $w$ such that $0 < |x - \alpha| < H(\alpha)^{-w-1}$ has infinitely many solutions in *real* algebraic $\alpha$ of degree $\le d$.
- **Verdict:** **Needs narrow repair** (two defects in Proposition 3; one definitional nuance in Theorem 4).
- **First faulty implication:**
  1. **Division by zero in Proposition 3 (`README.md:72-76`):** Proposition 3 does not exclude $H(\alpha) = 1$, where $\log H(\alpha) = 0$.
     - *Explicit counterexample:* Take $x = \sqrt{2}$, $A = 3$, $d = 2$, and $\alpha = \varphi = (1+\sqrt{5})/2 \approx 1.6180$. Then $\alpha \in W^+_3(\sqrt{2}) = (\sqrt{2}, 3 - \sqrt{3 - \sqrt{2}}) \approx (1.4142, 1.7407)$ has minimal polynomial $t^2 - t - 1$, so $H(\alpha) = 1$ and $\log H(\alpha) = 0$: $\sigma(\alpha)$, $e(\alpha)$, and $c_0/\log H(\alpha)$ are all undefined. (Likewise $\alpha = \rho \approx 1.3247$, root of $t^3 - t - 1$, lies in $W^-(\sqrt{2})$ for $d = 3$ with $H(\rho) = 1$.)
     - This defect does **not** invalidate Theorem 4, because the limsup takes $H(\alpha) \to \infty$ and only finitely many algebraic numbers of degree $\le d$ satisfy $H(\alpha) = 1$ (Northcott).
  2. **Garbled denominator comparison (`README.md:76`):** "changes $\sigma$ by a factor within $\log K$ of 1 in the logarithm (Lemma 2)" is syntactically/mathematically imprecise. Lemma 2 gives $|\log H(A - \alpha) - \log H(\alpha)| \le \log K(d, A)$, an *additive* error of at most $\log K$ in the denominator $\log H$. Hence, for $H(\alpha) > K(d, A)$ (so $\log H(A - \alpha) > 0$), the multiplicative ratio is
     $$\frac{\sigma_{\text{refl}}(\alpha)}{\sigma(\alpha)} = \frac{\log H(\alpha)}{\log H(A - \alpha)} \in \left[\frac{1}{1 + \frac{\log K}{\log H(\alpha)}}, \frac{1}{1 - \frac{\log K}{\log H(\alpha)}}\right] \longrightarrow 1 \qquad (H(\alpha) \to \infty).$$
  3. **Real vs. complex algebraic approximants (`README.md:82`):** Because greedy bases must be real, Theorem 4 strictly proves $S_d(x) = 1 + w_d^{*,\mathbb{R}}(x)$, where $w_d^{*,\mathbb{R}}(x)$ restricts $\alpha$ to **real** algebraic numbers of degree $\le d$. However, `README.md:82` cites Ooto (p. 1) and Poëls (1.2) as if standard Koksma $w_d^*(x)$ is always defined over real $\alpha$. In Koksma (1939), Bugeaud (2004, Def. 3.2), and Poëls (arXiv:2405.08341), $w_d^*(x)$ is commonly defined over all algebraic $\alpha \in \overline{\mathbb{Q}}$ of degree $\le d$.
     - For $d = 1$: every degree-1 algebraic number is rational (hence real), so $w_1^{*,\mathbb{R}} = w_1^*$.
     - For $d = 2$: any non-real quadratic $\alpha$ has $|\operatorname{Im}\alpha| = \sqrt{|\Delta|}/(2a) \ge \sqrt{3}/(2H(\alpha))$, giving $|x - \alpha| \gg H(\alpha)^{-1}$ ($w \le 0$), which never improves on real rationals ($w_1^*(x) \ge 0$), so $w_2^{*,\mathbb{R}} = w_2^*$.
     - For all real algebraic $x$ (of any degree $r$) and for almost all $x \in \mathbb{R}$, $w_d^{*,\mathbb{R}}(x) = w_d^*(x)$ because the matching lower bounds are realized by real algebraic numbers.
     - For general transcendental $x$ and $d \ge 3$, Mahler's root-separation bound $|\alpha - \bar{\alpha}| \gg_d H(\alpha)^{-(d-1)}$ only rules out non-real roots beating $w = d - 2$, which for $d \ge 9$ is larger than Poëls' $d/(2 - \log 2) \approx 0.765 d$. Thus importing Poëls' Theorem 1.1 into $S_d(x)$ for $d \ge 3$ requires checking at the primary source that Poëls constructs *real* algebraic approximants.
- **Verification of the rest of Theorem 4:**
  - The `-1` offset in Koksma's definition ($0 < |x - \alpha| < H(\alpha)^{-w-1}$) matches $\limsup e(\alpha) = 1 + w_d^{*,\mathbb{R}}(x)$ exactly.
  - Because $W^-(x) \cup \{x\} \cup W^+_A(x)$ is an open neighborhood of $x$, any $\alpha$ outside it has $|x - \alpha| \ge \delta_0 > 0$ and thus $e(\alpha) \le -\log\delta_0 / \log H(\alpha) \to 0 < 1 \le S_d(x)$, so restricting to the windows does not change the limsup and $S_d(x)$ is independent of $A$.
  - Exclusion of $\alpha = x$ (and finiteness of other conjugates of $x$) is handled cleanly; for rational $x$, $0 < |x - \alpha| < H(\alpha)^{-1+\varepsilon}$ has infinitely many solutions, giving $w_d^*(x) = 0$ and $S_d(x) = 1$.
- **Smallest defensible correction:**
  1. Add the hypothesis $H(\alpha) \ge 2$ to Proposition 3 (`README.md:72`).
  2. Replace the garbled factor wording in `README.md:76` with the explicit bound $|\log H(A - \alpha) - \log H(\alpha)| \le \log K(d, A)$, giving $\log H(\alpha)/\log H(A - \alpha) = 1 + O(\log K / \log H(\alpha)) \to 1$.
  3. Explicitly denote the real-approximant exponent $w_d^{*,\mathbb{R}}(x)$ (noting equality with classical $w_d^*(x)$ for $d \le 2$, real algebraic $x$, and a.e. $x$, and flagging the real-root check for Poëls Theorem 1.1 at $d \ge 3$).
- **Remaining obligations:** Apply the three repairs above; verify realness of Poëls' (2024) approximants in Wave 3.
- **Prior art vs new work:** Explicitly and properly classified as a **classical reformulation**.

---

### 2.5 Claim E5: Values of $S_d(x)$, Controls, and External Citations

- **Locations:** `notes/phase79/Bases/README.md:90-118`; `notes/phase79/Bases/check_bases.py:585-774`; `notes/phase79/Bases/expected_output.txt:24-83`.
- **Verdict:** **§3.3(a) Verified; Needs narrow repair for §3.3(b) exposition, three rounded-up `>=` bounds in §4/`check_bases.py`, and one overstated greedy check in `README.md:118`.**
- **Audit of §3.3(a) (Rational $x$, proved in note):**
  - *Lower bound:* For $x = a/b$ ($\gcd(a, b) = 1$), infinitely many $(p, q)$ satisfy $aq - bp = \pm 1$ (which automatically forces $\gcd(p, q) = 1$). Then $|x - p/q| = 1/(bq)$ and $H(p/q) \asymp_x q$, so $e(p/q) \to 1$.
  - *Upper bound:* For any algebraic $\alpha \ne x$ of degree $1 \le n \le d$ with primitive minimal polynomial $P$, $P(x) \ne 0$ (if $n = 1$, $\alpha \ne x$ is the unique root; if $n \ge 2$, $P$ is irreducible over $\mathbb{Q}$ and has no rational root). Hence $P(a/b) \in b^{-n}\mathbb{Z} \setminus \{0\}$ gives $|P(x)| \ge b^{-d}$. By MVT on $[x - 1, x + 1]$ (for $|x - \alpha| \le 1$), $|P(x)| = |P(x) - P(\alpha)| \le |x - \alpha| \cdot C(d, x) H(\alpha)$, yielding $|x - \alpha| \ge c(x, d)/H(\alpha)$ and $e(\alpha) \le 1 + O(1/\log H(\alpha))$. Completely sound.
- **Audit of §3.3(b) (Algebraic $x$ of degree $r$, External input):**
  - The identity $w_d^*(x) = \min(d, r - 1)$, hence $S_d(x) = \min(d + 1, r)$ (including $r = 1$ and $d \ge r$), is **mathematically true**.
  - **Expositional gaps in `README.md:94`:**
    1. In the Liouville upper-bound sketch ($w_d^*(x) \le r - 1$), $P(x) \ne 0$ requires $\alpha$ not to be a Galois conjugate of $x$ (automatic once $H(\alpha) > H(x)$).
    2. Line 94 describes Schmidt's Subspace Theorem (LNM 785, Ch. VI, Cor. 1E) as "the matching lower bound" while only citing Liouville ($w_d^* \le r - 1$) for the upper bound. In fact, when $d < r - 1$, Liouville only gives $r - 1 > d$; Schmidt's Subspace Theorem (Roth for $d = 1$) is required for the **upper** bound $w_d^*(x) \le w_d(x) \le d$ as well, and the **lower** bound $w_d^*(x) \ge d$ is deduced from Schmidt's upper bound $w_d(x) \le d$ combined with Wirsing's (1961) transference inequality $w_d^*(x) \ge w_d(x)/(w_d(x) - d + 1)$ (or from Schmidt LNM 785, Ch. VIII, §1, Theorem 1E, which directly treats approximation by algebraic numbers of bounded degree). Note that for $d \ge r$, the lower bound $w_d^*(x) \ge r - 1$ follows by monotonicity $w_d^*(x) \ge w_{r-1}^*(x) = r - 1$.
- **First faulty implications in §4 Controls & `check_bases.py`:**
  1. **Three false "certified" lower bounds from `ROUND_HALF_EVEN` in `d3`/`d4`:**
     - `expected_output.txt:63` (`README.md:114`): `(27,-11,-29) H=29 exponent>=3.360` (README: `3.36`). Exact value: `3.3595523022... < 3.360`. **False.**
     - `expected_output.txt:64` (`README.md:114`): `(13,-14,-3) H=14 exponent>=3.355` (README: `3.36`). Exact value: `3.3547105329... < 3.355`. **False.**
     - `expected_output.txt:82`: Liouville `n=4: -log r/log H >= 4.9906 (certified)`. Exact value: `4.9905754292... < 4.9906`. **False.**
     - (By contrast, `(8,5,-19)` `3.38336... >= 3.383` and Liouville `n=1,2,3` `1.92042..., 2.93352..., 3.97001...` happen to round down and remain valid.)
  2. **Overstated greedy-algorithm verification (`README.md:118`):** Claims "$L$ equals the greedy zero run where the greedy algorithm is run (all $\sqrt{2}$ and $\sqrt[3]{2}$ rows)". Inspecting `check_bases.py:608-643` shows that the §3 $\sqrt{2}$ Pell convergent table calls ONLY `run_rat` on rational enclosures `r_lo, r_hi` and **never calls `greedy()`** (the §1 $\sqrt{2}$ sweep calls `greedy()`, but only up to $q \le 28$, whereas the printed Pell convergents start at $q = 29$). The $\sqrt[3]{2}$ $d=1$ convergent rows DO call `greedy()` (`check_bases.py:666`), though the $d=2$ quadratic search rows (`check_bases.py:677-718`) do not.
  3. **Minor summary omission (`README.md:115`):** Summarizes $x = e$ scores as `1.4 ... 2.03`, omitting the first printed row `k=0 p/q=2/1 (below): L=0, H(alpha)=2, score=0.0000` (`expected_output.txt:67`).
- **Literature / External Citation Verification:**

| Citation in `README.md` | Verification Status | Notes |
| --- | --- | --- |
| Ooto, *J. Number Theory* **185** (2018) 349–378 / arXiv:1611.05719v4 | **Confirmed** | Function-field paper; classical real statement quoted in intro; builder's applicability caveat (`README.md:94`) is accurate. |
| Poëls, arXiv:2405.08341v1 (14 May 2024), Thm 1.1 & (1.2)–(1.4) | **Confirmed** | $\omega_n^*(\xi) \ge n/(2-\log 2)$ for $n \ge 2$ ($a \approx 0.765$); builder correctly caught Poëls' abstract typo ("infimum" vs supremum). **Obligation:** confirm whether Thm 1.1 yields *real* algebraic approximants for $d \ge 3$. |
| Schmidt, *Diophantine Approximation*, LNM 785 (1980), Ch. VI, Cor. 1E | **Confirmed with nuance** | Ch. VI Cor. 1E (p. 152) bounds linear forms ($w_d(x) \le d$); cited via Poëls, but deducing $w_d^*(x) = d$ also uses Wirsing's transference (or Schmidt Ch. VIII Thm 1E). |
| Wirsing (1961), *J. reine angew. Math.* **206**, 67–77 | **Confirmed** | Proves $w_d^*(x) \ge (d+1)/2$ (with real algebraic approximants) and $w_d^*(x) \ge w_d(x)/(w_d(x)-d+1)$. |
| Davenport–Schmidt (1967), *Acta Arith.* **13**, 169–176 | **Confirmed** | Proves $w_2^*(x) \ge 2$ effectively (with real quadratic approximants) for real $x$ neither rational nor quadratic. |
| Sprindžuk (1969), *Mahler's Problem in Metric Number Theory* (AMS) | **Confirmed** | $w_d(x) = w_d^*(x) = d$ a.e. (note upper bound $w_d^*(x) \le d$ a.e. is already elementary via Proposition 7). |
| Cohn (2006), *Amer. Math. Monthly* **113**, 57–62 | **Confirmed** | Short proof of Euler's continued fraction for $e$, giving $\mu(e) = 2$. |
| Bugeaud (2002), *C. R. Math. Acad. Sci. Paris* **335**, 117–120 (`README.md:176`) | **Confirmed** | *Nombres de Liouville et nombres normaux*: proves existence of both normal (even absolutely normal) and nowhere-normal Liouville numbers. Builder's memory citation is exact. |

- **Smallest defensible correction:**
  1. Add a downward-rounding helper (`ROUND_FLOOR`) in `check_bases.py` for all printed `>=` lower bounds (`3.383`, `3.359`, `3.354`; Liouville `n=4`: `4.9905`; unit distance to $\sqrt{2}$: `0.203`), and update `README.md:114, 130` and `expected_output.txt`.
  2. Revise `README.md:94` to state explicitly that for $d < r - 1$ Schmidt's Subspace Theorem provides $w_d^*(x) \le w_d(x) \le d$ and, combined with Wirsing's transference (or Schmidt Ch. VIII), yields $w_d^*(x) = d$; and add "$H(\alpha) > H(x)$ (not a conjugate of $x$)" in the Liouville sketch.
  3. Revise `README.md:118` to accurately specify that `greedy()` was run on all §1 sweeps and all §3 $\sqrt[3]{2}$ ($d = 1$) rows (while §3 $\sqrt{2}$ Pell rows use `run_rat` justified by Lemma 1).
- **Remaining obligations:** Implement the rounding fix and prose updates in Wave 3; verify realness of Poëls' approximants for $d \ge 3$.
- **Prior art vs new work:** §3.3(a) is an elementary self-contained proof; §3.3(b)–(c) are classical external theorems; §4 tables are finite measurements only.

---

### 2.6 Claim E6: Local Finiteness of Real Quadratic Units (Proposition 5)

- **Locations:** `notes/phase79/Bases/README.md:122-130`; `notes/phase79/Bases/check_bases.py:824-859`; `notes/phase79/Bases/expected_output.txt:91-95`.
- **Reconstructed statement & quantifiers:** For any $0 < \delta < M$, every real algebraic unit $\beta \in [\delta, M]$ of degree $\le 2$ is $\pm 1$ or a root of $t^2 - at + \varepsilon = 0$ with $\varepsilon = \pm 1$, $a \in \mathbb{Z}$, and $|a| \le M + 1/\delta$. Consequently, such units are finite in number, locally isolated away from $0$ and $\infty$, and cannot approach any finite target $x > 0$. The same holds for the unit group $\{\pm \varepsilon_0^k\}$ of any fixed real quadratic field.
- **Verdict:** **Proof verified; Needs narrow repair for one upward-rounded numerical bound (`>= 0.204`).**
- **Proof check:**
  - Any algebraic unit $\beta$ of degree 2 has both $\beta$ and $\beta^{-1}$ algebraic integers, so its monic minimal polynomial over $\mathbb{Z}$ is $t^2 - at + \varepsilon$ with $a \in \mathbb{Z}$ and $\varepsilon = \pm 1$. Dividing $\beta^2 - a\beta + \varepsilon = 0$ by $\beta \in [\delta, M]$ gives $a = \beta + \varepsilon/\beta$, so $|a| \le \beta + 1/\beta \le M + 1/\delta$ (in fact $\le \max(\delta + 1/\delta, M + 1/M)$, which for $[1/10, 10]$ is $10.1$, matching the checker's observed `max |a| = 10`).
  - Independent count check for $[1/10, 10]$: $\varepsilon = +1$ yields $a \in \{2, \dots, 10\}$ (9 values $\times$ 2 roots $= 18$, including the double root $1$ at $a = 2$); $\varepsilon = -1$ yields $a \in \{-9, \dots, 9\}$ (19 values $\times$ 1 positive root $= 19$). Total $18 + 19 = 37$ pairs, matching `expected_output.txt:91`.
  - Any unit outside $[1/10, 10]$ lies at distance $> 1.3$ from $\sqrt{2}, 3/2, e$, so the scan covers the true global nearest unit of degree $\le 2$.
- **First faulty implication:** `README.md:130` and `expected_output.txt:92` state that the distance from $\sqrt{2}$ to the nearest unit of degree $\le 2$ is `>= 0.204`.
- **Explicit counterexample:** The golden ratio $\varphi = (1 + \sqrt{5})/2$ is a real quadratic unit ($t^2 - t - 1 = 0$), and
  $$|\varphi - \sqrt{2}| = 0.2038204263767997\dots < 0.204.$$
  The error stems solely from `check_bases.py:852` formatting `best` with `d3()` (`ROUND_HALF_EVEN`) instead of `ROUND_FLOOR`. (The bounds `>= 0.118` for $3/2$, since $\varphi - 3/2 = 0.1180339\dots$, and `>= 0.100` for $e$, since $e - \varphi^2 = 0.1002478\dots$, happen to round down and are valid.)
- **Smallest defensible correction:** Replace `d3` with a `ROUND_FLOOR` formatter at `check_bases.py:852`, giving `>= 0.203` for $\sqrt{2}$ (and updating `README.md:130` and `expected_output.txt:92`).
- **Remaining obligations:** Apply the rounding fix in Wave 3.
- **Prior art vs new work:** Elementary algebraic number theory / Northcott property; framing as a concrete obstruction for target-independent base families is project work.

---

### 2.7 Claim E7: Rational Translates of $\sqrt{2}$ (Proposition 6)

- **Locations:** `notes/phase79/Bases/README.md:21, 132-145`; `notes/phase79/Bases/check_bases.py:860-955`; `notes/phase79/Bases/expected_output.txt:96, 102-117`.
- **Reconstructed statement & quantifiers:** Let $\omega = \sqrt{2}$ and $T = \{\alpha = p/q + \sqrt{2} : p \in \mathbb{Z}, q \ge 1, \gcd(p, q) = 1\}$. Proposition 6 claims: (a) $T$ is dense in $\mathbb{R}$, every $\alpha \in T$ has primitive irreducible minimal polynomial $q^2 t^2 - 2pq t + (p^2 - 2q^2)$ (content 1, discriminant $8q^4$), and $H(\alpha) = \max(q^2, 2|p|q, |p^2 - 2q^2|) \asymp_R q^2$ for $|p/q| \le R$; (b) $|x - \alpha| = |y - p/q|$ with $y = x - \sqrt{2}$; (c) $S^T(x) = \mu(x - \sqrt{2})/2$ if $x - \sqrt{2} \notin \mathbb{Q}$ and $1/2$ if $x - \sqrt{2} \in \mathbb{Q}$, with $S^T(x) \le S_2(x)$; (d) for almost every $x$, $S^T(x) = 1$ while $S_2(x) = 3$.
- **Verdict:** **Verified with minor caveats** (no mathematical error in Proposition 6; four minor scope/precision cleanups).
- **Content-cancellation attack (explicitly testing $2 \mid p$ and $2 \mid q$):**
  Let $P(t) = q^2 t^2 - 2pq t + (p^2 - 2q^2)$ with $\gcd(p, q) = 1$. Suppose a prime $\ell$ divides $\operatorname{content}(P)$. Then $\ell \mid q^2 \implies \ell \mid q$, and $\ell \mid (p^2 - 2q^2) \implies \ell \mid p^2 \implies \ell \mid p$, contradicting $\gcd(p, q) = 1$. Explicitly checking the prime $\ell = 2$:
  - If $2 \mid p$, then $q$ is odd, so $q^2$ is odd and $2 \nmid \operatorname{content}(P)$.
  - If $2 \mid q$, then $p$ is odd, so $p^2 - 2q^2 \equiv 1 \pmod 2$ is odd and $2 \nmid \operatorname{content}(P)$.
  - If $p, q$ are both odd, $q^2$ is odd.
  Thus **no content cancellation ever occurs** for $\omega = \sqrt{2}$: $\operatorname{content}(P) = 1$ identically, $\Delta = 4p^2q^2 - 4q^2(p^2 - 2q^2) = 8q^4$ is never a square (so $P$ is irreducible), and $q^2 \le H(\alpha) \le (R^2 + 2) q^2$ for $|p/q| \le R$ (since $2|p|q \le 2R q^2 \le (R^2 + 2)q^2$ and $|p^2 - 2q^2| \le (R^2 + 2)q^2$).
  - *Generalization check (other quadratic irrationals $\omega$):* For an arbitrary fixed quadratic irrational $\omega$ with primitive minimal polynomial $a t^2 + b t + c$ ($a > 0$), $P_\alpha(t) = a q^2 t^2 + (b q^2 - 2apq) t + (ap^2 - bpq + cq^2)$ can have nontrivial content when $\gcd(a, q) > 1$ (e.g., $\omega = \sqrt{2}/2$, $2t^2 - 1 = 0$, has factor $2$ whenever $2 \mid q$). However, checking $p$-adic valuations shows $\operatorname{content}(P_\alpha) \mid a^3$, bounded independently of $(p, q)$, so $H(p/q + \omega) \asymp_{\omega, R} q^2$ and $S^T(x) = \mu(x - \omega)/2$ remain true for every fixed quadratic irrational $\omega$.
- **Proof check of (b)–(d) and examples:**
  - (b)–(c) are airtight once $x > 1$ is stated (implicit from §3).
  - (d) holds because translation preserves Lebesgue measure, $\mu(y) = 2$ a.e. (Khintchine, or Proposition 7 + Dirichlet), and $S_2(x) = 3$ a.e. (Sprindžuk).
  - Transcendence and $S^T(x_B) = \infty$ for $x_B = \sqrt{2} + 10^{-60}\Lambda$ are sound (algebraic numbers form a field, and $x_B - \sqrt{2}$ is a rational multiple of a Liouville number).
  - Target $x = 1/3 + \sqrt{2}$: $S^T(x) = 1/2$ while $S_d(x) = 2$ for all $d \ge 1$; numerical exponents `0.5540, 0.5276, 0.5185` match exact $H$.
- **First faulty implication:** None in the mathematical proof; minor mismatches only:
  1. Missing explicit hypothesis $x > 1$ in Proposition 6 (`README.md:136`).
  2. Scope mismatch between §0 table (`README.md:21`, "a fixed quadratic irrational" $\omega$) and Proposition 6 (`README.md:134-136`, proved only for $\omega = \sqrt{2}$).
  3. Evidence label in `README.md:21` omits `External input` for part (d) ($S_2(x) = 3$ a.e. via Sprindžuk).
  4. Prose in `README.md:144` and `expected_output.txt:114` writes "$H \approx 2q^2$" for $p/q \approx 1/3$, whereas $H = |p^2 - 2q^2| = (17/9) q^2 + O(q) \approx 1.889 q^2$ (the checker computes the exact $H$, so the numerical exponents are unaffected).
- **Smallest defensible correction:** Add $x > 1$ to Proposition 6; either restrict `README.md:21` to $\omega = \sqrt{2}$ or add the three-line $\operatorname{content}(P_\alpha) \mid a^3$ bound for general quadratic $\omega$; note `External input` for part (d); replace `$H \approx 2q^2$` with `$H \approx (17/9)q^2$`.
- **Remaining obligations:** Apply the four minor cleanups in Wave 3.
- **Prior art vs new work:** Elementary Diophantine height calculation; conversion family and matched-error comparison against $e$ are project work.

---

### 2.8 Claim E10: Borel–Cantelli Counting Bound (Proposition 7)

- **Locations:** `notes/phase79/Bases/README.md:24, 146-153`; `notes/phase79/Bases/check_bases.py:873-884`; `notes/phase79/Bases/expected_output.txt:97-101`.
- **Reconstructed statement & quantifiers:** Let $F \subset \mathbb{R}$ with $N_F(T) = \#\{\alpha \in F \cap [a, b] : H(\alpha) \le T\} \le C T^\gamma$ for all $T \ge 1$, for some height function $H$ on $F$. Then for almost every $x \in [a, b]$ and every $E > \gamma$, only finitely many $\alpha \in F$ satisfy $|x - \alpha| < H(\alpha)^{-E}$; hence $S^F(x) \le \gamma$ almost everywhere (on $[a, b]$).
- **Verdict:** **Needs narrow repair** (two missing hypotheses in the abstract statement; minor proof omissions).
- **First faulty implication:** `README.md:148` bounds $N_F(T)$ ONLY on $F \cap [a, b]$ and puts no lower bound on $H$, yet concludes that for a.e. $x \in [a, b]$, "only finitely many $\alpha \in F$" (unrestricted to $[a, b]$) satisfy $|x - \alpha| < H(\alpha)^{-E}$.
- **Explicit counterexamples to the literal statement:**
  1. *Unbounded outside $[a, b]$:* Let $[a, b] = [1, 3]$, $F = \{3 + 1/n : n \in \mathbb{Z}_{\ge 1}\}$, and $H(\alpha) = 1$ for all $\alpha \in F$. Then $F \cap [1, 3] = \emptyset$, so $N_F(T) = 0 \le C T^\gamma$ holds for every $\gamma \ge 0$ and $C > 0$. Yet for every $x \in (2, 3)$ and every $E > \gamma$, **infinitely many** $\alpha \in F$ satisfy $|x - \alpha| < 1 = H(\alpha)^{-E}$.
  2. *Heights $< 1$ inside $[a, b]$:* If $F \cap [a, b]$ contains infinitely many elements with $H(\alpha) \in (0, 1)$, the dyadic blocks $2^k \le H(\alpha) < 2^{k+1}$ ($k \ge 0$) in the proof omit them (though $N_F(1) \le C$ actually prevents infinitely many elements with $H(\alpha) \le 1$ inside $F \cap [a, b]$, elements with $H(\alpha) \in (0, 1)$ still violate the monotonicity $H^{-E_1} \ge H^{-E_2}$ for $E_1 < E_2$ needed in the countable-intersection step, and could have $H(\alpha) = 0$).
  - Note: For the score $S^F(x) \le \gamma$ on $(a, b)$ (assuming $\gamma \ge 0$), the limsup $H(\alpha) \to \infty$ forces $|x - \alpha| < H(\alpha)^{-E} \to 0$, so for $x \in (a, b)$ all sufficiently large-$H$ solutions automatically lie in $(a, b) \subset [a, b]$, rescuing the final inequality $S^F(x) \le \gamma$ a.e. once $H : F \to [1, \infty)$ and $\gamma \ge 0$.
- **Proof check of countable intersection & $\gamma = 1$ for translates:**
  - The quantifier order "for a.e. $x \in [a, b]$, for every $E > \gamma$" requires taking the countable union of Borel–Cantelli null sets over $E_m = \gamma + 1/m \downarrow \gamma$ (valid because $H(\alpha) \ge 1 \implies H(\alpha)^{-E} \le H(\alpha)^{-E_m}$ for $E > E_m$). The proof in `README.md:150` omits this step.
  - For the translate family $T = \{p/q + \sqrt{2}\}$ on $[a, b]$ (`README.md:152`): $H(\alpha) \le T \implies q^2 \le T \implies 1 \le q \le \lfloor \sqrt{T} \rfloor$, and for each $q$ there are at most $(b - a)q + 1$ integers $p$ with $p/q + \sqrt{2} \in [a, b]$, giving $N_T(T) \le \sum_{q=1}^{\lfloor\sqrt{T}\rfloor} ((b - a)q + 1) \le C(a, b) T$, rigorously proving $\gamma = 1$. (And on $[1, 3]$, the heuristic density $\frac{3}{\pi^2}\int_{1-\sqrt{2}}^{3-\sqrt{2}} \frac{dt}{\max(1, 2|t|, |t^2-2|)} \approx 0.305$ matches the checker's exact counts `32, 307, 3051, 30557` with `count/T = 0.3056` at $T = 10^5$.)
- **Smallest defensible correction:** In `README.md:148-152`, add hypotheses $H : F \to [1, \infty)$ and $\gamma \ge 0$, change "only finitely many $\alpha \in F$" to "only finitely many $\alpha \in F \cap [a, b]$" (or assume $N_F(T) \le C T^\gamma$ on $[a - \varepsilon, b + \varepsilon]$), add one sentence taking the countable union of null sets over $E_m = \gamma + 1/m$, and include the two-line proof of $N_T(T) \le C(a, b) T$ for $\gamma = 1$.
- **Remaining obligations:** Apply these revisions in Wave 3.
- **Prior art vs new work:** Classical Borel–Cantelli counting argument (explicitly labeled "not new" in `README.md:152`).

---

### 2.9 Claim E8: Audit of GF-589 (`NormalityChecker/Phase78Multipliers.lean`) & Lemma R

- **Locations:** `notes/phase79/Bases/README.md:154-171`; `NormalityChecker/Phase78Multipliers.lean:44-184, 296-330`; `notes/phase79/Bases/check_bases.py:960-1028`; `notes/phase79/Bases/expected_output.txt:118-122`.
- **Verdict:** **Verified.**
- **Exact Lean line-reference verification (`NormalityChecker/Phase78Multipliers.lean`):**
  - `shift_add` (`lines 44-50`): `shift b x (n + i) = Int.fract ((b : ℝ) ^ i * shift b x n)` rewrites $(b:\mathbb{R})^i \cdot \mathrm{shift}\,b\,x\,n = b^{n+i} x - (((b:\mathbb{Z})^i \lfloor b^n x \rfloor : \mathbb{Z}) : \mathbb{R})$ and cancels via `Int.fract_sub_intCast`. Requires $b \in \mathbb{N}$. **Exact.**
  - `common_cut` (`line 63`): `hy1` (`line 84`: `(b : ℝ) ^ (n + 1) * x = (b : ℝ) * ((b : ℝ) ^ n * x)`), `hstep` (`line 76`: `(b : ℤ) * (q (n + 1) : ℤ) * a n = (q n : ℤ) * a (n + 1)`), and `hz`/`hz'` (`lines 125-133`: integer determinant of modulus $< 1$ vanishes). **Exact.**
  - *Additional Lean dependency notes for completeness:* (i) Inside `common_cut`, rationality of $b$ is also used at `heN` (`lines 170-176`) via `irrational_pow_mul` (`lines 52-56`) to guarantee $b^N x \notin \mathbb{Q}$ (for irrational $\beta = \sqrt{2}, x = \sqrt{2}$, $\beta^1 x = 2 \in \mathbb{Q}$); (ii) `shift_add` is consumed in `wordAt_subword` (`lines 296-330`, line 315) and `shift_two_succ` (`line 590`), not inside `common_cut`, and `wordAt_subword` additionally requires $b^L \in \mathbb{N}$ (`Nat.floor_add_natCast`, `Nat.add_mul_mod_self_left`).
- **Verification of failing identities and counterexamples:**
  - *Shift failure (`README.md:160`):* $\operatorname{fract}(\beta y) - \operatorname{fract}(\beta \operatorname{fract}(y)) \equiv \beta \lfloor y \rfloor \pmod 1$. For $\beta = \varphi, y = 3/2$: $\operatorname{fract}(\varphi \cdot \operatorname{fract}(3/2)) = \operatorname{fract}(\varphi/2) = \varphi/2$, while $3\varphi/2 \in (2, 3)$ gives $\operatorname{fract}(3\varphi/2) = 3\varphi/2 - 2$, so the difference is $2 - \varphi \ne 0$. **Exact.**
  - *Counterexample to `common_cut` (`README.md:162`):* $\beta = \varphi$, $x = \varphi \notin \mathbb{Q}$, $Q = 1$, $q = 1$. With $\psi = -1/\varphi$, $\varphi^{n+1} + \psi^{n+1} = L_{n+1} \in \mathbb{Z}$, so $|\beta^n x - L_{n+1}| = \varphi^{-(n+1)}$ and $(\beta + 1) Q |\beta^n x - L_{n+1}| = \varphi^2 \varphi^{-(n+1)} = \varphi^{1-n} < 1$ for every $n \ge 2$ (equality $1 = 1$ holds at $n = 0, a = 2$ and $n = 1, a = 3$). Thus for every start $N \ge 2$, no cut $n \ge N$ separates. **Exact.** (Moreover, if one tried to rescue `common_cut` by preserving `hb : 2 ≤ b`, taking $\beta = x = 1 + \sqrt{2} > 2$ gives $(\beta + 1)|\beta^{n+1} - a_{n+1}| = (\beta + 1)\beta^{-(n+1)} < 1$ for all $n \ge 1$, refuting $\beta \ge 2$ as well; and the general Pisot trace argument for $x \in \mathbb{Z}[\beta] \setminus \mathbb{Q}$ is sound.)
  - *Non-Pisot determinant failure (`README.md:164`):* $\beta = 3/2, Q = 2, D = (\beta + 1)Q = 5, y = 17/30$. $|2y - 1| = 2/15 < 1/5$ and $|1 \cdot (3/2) y - 1| = 3/20 < 1/5$, yet $(3/2) \cdot 1 \cdot 1 - 2 \cdot 1 = -1/2 \notin \mathbb{Z}$, nonzero with modulus $< 1$. **Exact.**
- **Verification of Lemma R (`README.md:166-168`):**
  - Let $\beta = u/v > 1$ ($u > v \ge 1$ coprime integers), $x \notin \mathbb{Q}$, $Q \ge 1$, $N \ge 0$, $D' = (u + v)Q$.
  - Assuming $|E_n| < 1/D'$ with $E_n = q_n \beta^n x - a_n$ for all $n \ge N$, set $\Delta_n = u q_{n+1} a_n - v q_n a_{n+1} \in \mathbb{Z}$.
  - Using $v y_{n+1} = u y_n$, $v q_n E_{n+1} - u q_{n+1} E_n = \Delta_n$, so $|\Delta_n| < (v Q + u Q)/((u + v)Q) = 1$, forcing $\Delta_n = 0$, hence $a_{n+1}/q_{n+1} = \beta a_n / q_n$.
  - Then $e_n = y_n - a_n/q_n = E_n/q_n$ satisfies $e_{N+j} = \beta^j e_N$, $|e_n| < 1/(D' q_n) < 1$, and $e_N \ne 0$ (since $x \notin \mathbb{Q}$ and $\beta \in \mathbb{Q}_{>0}$). Since $\beta > 1$, $\beta^j |e_N| \to \infty$, contradiction.
  - **Completely airtight.** Furthermore, just as in `common_cut_strict`, irrationality of $x$ upgrades the conclusion to strict inequality $|q \beta^n x - a| > 1/((u+v)Q)$.
  - The scope disclaimer (`README.md:170`) separating $\|q(u/v)^n x\|$ from greedy $\beta$-expansions / Rényi orbits is accurate and important.
- **First faulty implication:** None.
- **Smallest defensible correction / remaining obligations:** None required; Lemma R (and its strict version) is a strong candidate for clean Lean 4 formalization in Wave 3.
- **Prior art vs new work:** Pisot–Vijayaraghavan trace convergence is classical; the exact Lean audit of `Phase78Multipliers.lean`, the $\beta = 3/2$ determinant obstruction, and Lemma R are project work.

---

### 2.10 Claim E9 & Independent Hail Replay of `check_bases.py`

- **Locations:** `notes/phase79/Bases/README.md:172-177, 205-215`; `notes/phase79/Bases/check_bases.py:775-817`; `notes/phase79/Bases/expected_output.txt:84-89`.
- **Verdict:** **Hail replay verified byte-identically; core E9 claim verified; Needs two minor prose corrections in `README.md:174`.**
- **Independent Hail Replay Receipt:**
  - **Host & Toolchain:** Hail (`ssh -o BatchMode=yes hail`, `Linux Hail 7.0.0-43-generic #43-Ubuntu SMP PREEMPT_DYNAMIC x86_64`, `Python 3.14.4`). Never ran on WSL; `~/wave3b-timing` untouched; all `/tmp/` directories and scripts removed and verified absent after replay.
  - **Input verification (exact git blobs at `e25a83499559ea80b490f19b8299dd57e7411b40`):**
    - `check_bases.py`: `7f5d4f091aab2536784c96c5a4ae12356b15ccdae66f9ba2fbdfb7e2f48d6b4a` (41,279 bytes, 0 CR bytes).
    - `expected_output.txt`: `b11d004ec7f8a52fb06c91178d6bdf5f65ed7dcdc6f745d8f48711dad8291ebf` (10,794 bytes, 124 lines, 0 CR bytes).
    - *(Note: On Windows with `core.autocrlf=true`, working-tree copies check out as CRLF; hashing the git blobs directly reproduces the exact LF hashes reported in `README.md:215`.)*
  - **Commands & Results:**
    - `python3 -I -B check_bases.py > out_n.txt`: exit `0`, wall time `6.68s`, 124 lines, 10,794 bytes, SHA-256 `b11d004ec7f8a52fb06c91178d6bdf5f65ed7dcdc6f745d8f48711dad8291ebf`.
    - `python3 -I -B -O check_bases.py > out_o.txt`: exit `0`, wall time `6.75s`, 124 lines, 10,794 bytes, SHA-256 `b11d004ec7f8a52fb06c91178d6bdf5f65ed7dcdc6f745d8f48711dad8291ebf`.
    - `cmp -s out_n.txt out_o.txt`: **IDENTICAL**.
    - `cmp -s out_n.txt expected_output.txt`: **IDENTICAL**.
    - `cmp -s out_o.txt expected_output.txt`: **IDENTICAL**.
    - Confirmed by inspection that `check_bases.py` contains zero `assert` statements (all checks use `require(...)`), explaining byte-identity under `-O`.
- **Audit of E9 logic & code (`check_bases.py:775-817`):**
  - The certified rational intervals for $x_A = \sqrt{2}$, $x_C = \lfloor \sqrt{2} \cdot 10^{60} \rfloor / 10^{60}$, and $x_B = \sqrt{2} + 10^{-60}\Lambda$ (using $\Lambda \in [\lambda_4, \lambda_4 + 2 \cdot 10^{-120}]$, valid since $\sum_{k \ge 5} 10^{-k!} \in (10^{-120}, 2 \cdot 10^{-120})$) are sound.
  - All 15 Pell bases $p/q < \sqrt{2}$ with $5 \le q \le 10^{12}$ genuinely yield identical exact zero runs for $x_A$ ($S_d = 2$), $x_C$ ($S_d = 1$), and $x_B$ (transcendental, $S_2 = \infty$).
  - Bugeaud (2002), *C. R. Math. Acad. Sci. Paris* **335**, 117–120 is verified (see §2.5 table), confirming that $S_1 = \infty$ occurs for both normal and non-normal numbers.
- **First faulty implications (minor prose errors in `README.md:174`):**
  1. **Off-by-one slice in reported runs:** `README.md:174` writes "For the 15 Pell bases $7/5, 41/29, \dots$ below $\sqrt{2}$ with $q \le 10^{12}$ the exact zero runs are identical for all three (first six: 22, 32, 42, 52, 63, 73...)". In `check_bases.py:797`, the printed list is `[L for _, L in runs[1:7]]`, which **skips `runs[0]`** ($p/q = 7/5$, whose exact zero run is $L = 12$). The first six runs (starting from $7/5$) are `12, 22, 32, 42, 52, 63`; `22, 32, 42, 52, 63, 73` are the 2nd through 7th runs (starting from $41/29$).
  2. **"agree to 60 digits" overlooks a decimal carry:** Because $\sqrt{2} = 1.\dots 17667973799\dots$ has `9` in fractional position 60 (digits 58–61 are `6, 7, 9, 7`) and $\Lambda \approx 1.110001 > 1$, adding $10^{-60}\Lambda$ carries into fractional position 59 (`7` $\to$ `8`):
     - $x_A = 1.\dots 1766\mathbf{79}73799\dots$
     - $x_C = 1.\dots 1766\mathbf{79}00000\dots$
     - $x_B = 1.\dots 1766\mathbf{80}84799\dots$
     Hence $x_A, x_B, x_C$ agree to **58 fractional (59 significant) decimal digits** (and lie within $2 \times 10^{-60}$ of one another), not 60 decimal digits.
- **Smallest defensible correction:** Change `README.md:174` to state "lie within $2 \times 10^{-60}$ of one another (agreeing to 59 significant / 58 fractional digits)" and either print `runs[:6]` (`12, 22, 32, 42, 52, 63`) in `check_bases.py:797` or label `22, 32, 42, 52, 63, 73` as the runs for $41/29$ through $275807/195025$.
- **Remaining obligations:** Update `README.md:174` (and optionally `check_bases.py:797`) in Wave 3; update the Bugeaud (2002) remark in `README.md:176` from "not verified here" once verified in the primary record.
- **Prior art vs new work:** The finite-indiscernibility principle is elementary; Bugeaud (2002) is external; the certified 3-number Pell control is project work.

---

## 3. Consolidated Wave 3 Repair & Formalization Checklist

### Blocking / Substantive Repairs (before Wave 4 integration)
1. **Fix outward rounding for certified `>=` lower bounds (`check_bases.py:269-274, 717, 772, 852`):** Add a `ROUND_FLOOR` formatter (`d3_floor` / `d4_floor`) for all `>=` outputs so that all four currently false bounds become genuine certified lower bounds:
   - `sqrt2` nearest degree-$\le 2$ unit distance: `>= 0.203` (was `>= 0.204`)
   - `cbrt2` `(27, -11, -29)`: `exponent>=3.359` (was `3.360`)
   - `cbrt2` `(13, -14, -3)`: `exponent>=3.354` (was `3.355`; README `3.36`)
   - Liouville `n=4`: `-log r/log H >= 4.9905` (was `4.9906`)
   Regenerate `expected_output.txt` and update SHA-256 hashes on Hail.
2. **Lemma 1(3) (`README.md:34`):** Intersect $[\beta^{-m}, \beta^{-m+1})$ with $r < \beta^2 - \beta$.
3. **Proposition 3 (`README.md:72-76`):** Add $H(\alpha) \ge 2$ and fix the garbled Lemma 2 denominator-shift sentence.
4. **Proposition 7 (`README.md:148-152`):** Add $H : F \to [1, \infty)$ and $\gamma \ge 0$, restrict the finiteness conclusion to $\alpha \in F \cap [a, b]$ (or assume $N_F$ on $[a-\varepsilon, b+\varepsilon]$), mention the countable union over $E_m = \gamma + 1/m$, and add the two-line proof of $\gamma = 1$ for translates.

### Clarifications & Prose Fixes
5. **Theorem 4 & §3.3(b)–(c) (`README.md:82, 94-96`):** Distinguish $w_d^{*,\mathbb{R}}(x)$ from complex-approximant $w_d^*(x)$ (noting equality for $d \le 2$, real algebraic $x$, and a.e. $x$; check realness of Poëls Thm 1.1 roots at $d \ge 3$); correct the §3.3(b) description of Schmidt Ch. VI Cor. 1E (upper bound $w_d \le d$ + Wirsing transference / Schmidt Ch. VIII for lower bound) and note $\alpha$ non-conjugate ($H(\alpha) > H(x)$) in Liouville's inequality.
6. **§4 & §5.2 (`README.md:21, 115, 118, 136, 144`):** Restrict `README.md:118` greedy-run statement to §1 sweeps and §3 $\sqrt[3]{2}$ ($d=1$) rows (or call `greedy()` on §3 $\sqrt{2}$ rows); add $x > 1$ to Proposition 6; align §0 table scope ($\omega = \sqrt{2}$ vs general quadratic $\omega$ via $\operatorname{content} \mid a^3$) and add `External input` for Prop 6(d); fix `$H \approx 2q^2$` to `$H \approx (17/9)q^2$`; note the `k=0` (`score=0.0000`) row in the $e$ summary.
7. **§7 (`README.md:174, 176`):** Fix the off-by-one "first six" Pell runs (`runs[1:7]` vs `runs[:6]` starting at `12`) and the 59-significant-digit carry wording; record Bugeaud (2002) verification.

### Optional Lean 4 Formalization Candidates (per `docs/phase79-dispatch.md`)
- **Lemma R (`README.md:166-168`):** Direct, self-contained generalization of `Phase78Multipliers.common_cut` (and `common_cut_strict`) to rational bases $\beta = u/v > 1$ with threshold $1/((u+v)Q)$.
- **Lemma 1 & Lemma 2 (E1–E3) and Proposition 5 (E6):** Clean elementary lemmas that would upgrade evidence labels from *Paper proof* to *Kernel-verified* if prioritized in Wave 3.
