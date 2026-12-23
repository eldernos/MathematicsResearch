# Phase 79 · Wave 3 Independent Recheck · Repaired Package E (Algebraic bases and near misses)

- **Reviewed commit SHA:** `a6ac06a493f58198809cf0ce2364a1696c6edd03`
- **Previous review audited against:** `reviews/phase79/E-review.md` (reviewed Wave 1 commit `e25a83499559ea80b490f19b8299dd57e7411b40`)
- **Repaired files rechecked:**
  - `notes/phase79/Bases/README.md` (221 lines)
  - `notes/phase79/Bases/check_bases.py` (git blob SHA-256 `684d99ddec61c9b0c482040e4d37a0379659d7bb3ad71f854d9e3053792d0e37`, 1,078 lines, 43,030 bytes, LF, 0 CR bytes)
  - `notes/phase79/Bases/expected_output.txt` (git blob SHA-256 `a573c28f9721b75fa68a3ce153360ff05d1e0c7fd6eef7bc36a7a04560e1f790`, 125 lines, 10,997 bytes, LF, 0 CR bytes)
- **Recheck verdict:** **PASS — Zero critical, major, or blocking findings remain.** Every blocking repair and prose/exposition fix listed in `reviews/phase79/E-review.md` (§1 and §3) is resolved, the newly added $d = 2$ real-approximant proof and $\gamma = 1$ translate-count proof are mathematically sound, and independent Hail replay confirms byte-identical output under both `python3 -I -B` and `python3 -I -B -O`.
- **Reviewer scope note:** *Cross-model review is not independent human peer review.*

---

## 1. Item-by-Item Resolution Table (`reviews/phase79/E-review.md` → `a6ac06a4`)

| # | Wave 2 Finding (`E-review.md`) | Repaired Location | Verification Result |
| --- | --- | --- | --- |
| 1 | Upward rounding (`ROUND_HALF_EVEN`) on four certified `>=` lower bounds | `check_bases.py:277-295, 754, 809, 889`; `expected_output.txt:63-65, 80-83, 93-95`; `README.md:118, 134` | **Resolved.** All printed `>=` lower bounds now use `floor_d3`, `floor_d4`, or exact integer `floor_fr3`; every bound is genuinely $\le$ the exact value. |
| 2 | Lemma 1(3) missing window cap $r < \beta^2 - \beta$ + control | `README.md:34, 37, 43, 188`; `check_bases.py:419-427`; `expected_output.txt:14` | **Resolved.** Interval capped at $[\beta^{-m}, \min(\beta^{-m+1}, \beta^2 - \beta))$; new exact control $\beta = \sqrt{2}, m = 2, r = 3/5$ verified (`100.`, $L = 12 \ne 1$). |
| 3a | Proposition 3 missing $H(\alpha) \ge 2$ (division by zero at $H = 1$) | `README.md:72, 76` | **Resolved.** $H(\alpha) \ge 2$ added explicitly; Northcott discard of $H = 1$ (e.g., $\varphi, \rho$) noted. |
| 3b | Garbled Lemma 2 denominator-shift wording in Proposition 3 | `README.md:76` (and positive-leading-coeff note at `README.md:62`) | **Resolved.** Explicit bound $|\log H(A - \alpha) - \log H(\alpha)| \le \log K(d, A)$ and ratio enclosure $[1/(1+\frac{\log K}{\log H}), 1/(1-\frac{\log K}{\log H})] \to 1$ for $H(\alpha) > K(d, A)$, with $\sigma \ge 0$. |
| 3c | Theorem 4 real-vs-complex approximants ($w_d^{*,\mathbb{R}}$ vs $w_d^*$) & $d = 2$ equality proof | `README.md:18, 82-86, 94, 100, 104, 199` | **Resolved.** Explicitly distinguishes $w_d^{*,\mathbb{R}}(x) \le w_d^*(x)$, proves equality for $d \le 2$, and keeps $d \ge 3$ realness explicitly flagged as Open. |
| 4 | Proposition 7 missing $H : F \to [1, \infty)$, $\gamma \ge 0$, $\alpha \in F \cap [a, b]$, countable union $E_m$, and $\gamma = 1$ proof | `README.md:152-156, 194` | **Resolved.** All hypotheses added, finiteness restricted to $F \cap [a, b]$ with counterexample noted, countable union over $E_m = \gamma + 1/m$ included, and two-line $\gamma = 1$ count verified. |
| 5a | §3.3(b) Schmidt Ch. VI Cor. 1E role & Liouville non-conjugate condition | `README.md:94-98` | **Resolved.** Liouville explicitly assumes $H(\alpha) > H(x)$; Schmidt Ch. VI Cor. 1E attributed to upper bound $w_d^* \le w_d \le d$; lower bound attributed to Dirichlet + Wirsing transference (or Schmidt Ch. VIII §1 Thm 1E) + monotonicity. |
| 5b | §4 `greedy()` claim on $\sqrt{2}$ Pell rows & $e$ `k=0` row summary | `check_bases.py:664-670`; `README.md:119, 122` | **Resolved.** `greedy()` in exact $\mathbb{Q}(\sqrt{2})$ arithmetic is now actually run on every in-window §3 $\sqrt{2}$ Pell row (both sides); `README.md:122` matches the code exactly; `README.md:119` notes the `k=0` (`L=0, score=0.0000`) row. |
| 5c | §7 `runs[1:7]` off-by-one, 60-digit carry, Bugeaud (2002) status | `check_bases.py:834`; `expected_output.txt:86`; `README.md:180, 182` | **Resolved.** Now slices `runs[:6]` (`[12, 22, 32, 42, 52, 63]`); states 58 fractional / 59 significant digits with carry explanation; updates Bugeaud (2002) citation note. |
| 5d | E7 cleanups ($x > 1$, $\omega = \sqrt{2}$ scope, Prop 6(d) label, $H \approx (17/9)q^2$) | `README.md:21, 138, 140, 142, 148`; `check_bases.py:985`; `expected_output.txt:115` | **Resolved.** All four cleanups applied consistently across README, checker, and expected output. |
| 5e | Updated LF SHA-256 hashes, line count, and minor comment (`check_bases.py:344`) | `README.md:5, 221`; `check_bases.py:344` | **Resolved.** Line count (125) and both LF blob SHA-256 hashes match exactly; line 344 comment corrected to `40-digit Decimal`. |

---

## 2. Detailed Verification Notes

### 2.1 Certified Lower Bounds (`floor_d3`, `floor_d4`, `floor_fr3`)
Every occurrence of `>=` in `notes/phase79/Bases/expected_output.txt` and `notes/phase79/Bases/check_bases.py` was audited:
- **Helper soundness (`check_bases.py:277-295`):**
  - `floor_d4` and `floor_d3` subtract `Decimal("1e-30")` before `quantize(..., rounding=ROUND_FLOOR)`. At 40-digit `Decimal` precision, `Decimal.ln()` error is $< 10^{-38} \ll 10^{-30}$, so the pre-floor value is strictly below the exact quantity and `ROUND_FLOOR` never rounds up.
  - `floor_fr3(fr)` computes `(fr.numerator * 1000) // fr.denominator` in exact integer arithmetic on a certified positive `Fraction` lower bound (`require(best > Fr(1, 10))`).
- **Every printed numerical `>=` bound in `expected_output.txt`:**
  - `cbrt2` quadratic search (`expected_output.txt:63-65`, `floor_d3(e_lo)` with `r_hi >= |x - alpha|`):
    - `(8,5,-19) H=19`: printed `>=3.383`, exact `3.38336...` ($\checkmark$).
    - `(27,-11,-29) H=29`: printed `>=3.359` (was `3.360`), exact `3.3595523...` ($\checkmark$).
    - `(13,-14,-3) H=14`: printed `>=3.354` (was `3.355`), exact `3.3547105...` ($\checkmark$).
  - Liouville `n=1..4` (`expected_output.txt:80-83`, `floor_d4(e)` with `r_hi >= r`):
    - `n=1`: `>= 1.9204` (exact `1.92042...`, $\checkmark$).
    - `n=2`: `>= 2.9335` (exact `2.93352...`, $\checkmark$).
    - `n=3`: `>= 3.9700` (exact `3.97001...`, $\checkmark$).
    - `n=4`: `>= 4.9905` (was `4.9906`, exact `4.9905754...`, $\checkmark$).
  - Nearest degree-$\le 2$ unit distances (`expected_output.txt:93-95`, `floor_fr3(best)`):
    - `x=sqrt2`: `>= 0.203` (was `0.204`, exact $\varphi - \sqrt{2} = 0.2038204\dots$, $\checkmark$).
    - `x=3/2`: `>= 0.118` (exact $\varphi - 3/2 = 0.1180339\dots$, $\checkmark$).
    - `x=e`: `>= 0.100` (exact $e - \varphi^2 = 0.1002478\dots$, $\checkmark$).
  - Matched-error upper bound (`check_bases.py:983`, `error <= 10^-k`): uses `ROUND_FLOOR` on $-\log_{10}(\varepsilon)$, so $k \le -\log_{10}(\varepsilon) \implies \varepsilon \le 10^{-k}$ ($\checkmark$).

### 2.2 Lemma 1(3) Window Cap & Checker Control
- `README.md:34` caps the upper interval at $[\beta^{-m}, \min(\beta^{-m+1}, \beta^2 - \beta))$. Since $\beta \ge \varphi \iff \beta^2 - \beta \ge 1$ and $\beta^{-m+1} \le 1$ for all $m \ge 1$, the parenthetical "(all of $[\beta^{-m}, \beta^{-m+1})$ when $\beta^{-m+1} \le \beta^2 - \beta$, in particular whenever $\beta \ge \varphi$)" is exact, and $r < 1$ holds throughout. On the lower interval $[\beta^{-m-1}, \beta^{-m})$, $r < \beta^{-m} < \min(1, \beta^2 - \beta)$ whenever $\beta^{-m}$ lies in the window.
- `check_bases.py:419-427` verifies in exact $\mathbb{Q}(\sqrt{2})$ arithmetic that for $\beta = \sqrt{2}$ and $r = 3/5$, $\beta^{-2} \le r < \beta^{-1}$, $x = \beta + r > \beta^2$, and `greedy(x, beta, 20)` produces integer digits `[1, 0, 0]` and fractional zero run `12` ($\ne m - 1 = 1$). *(Harmless cosmetic nit: line 420 binds an unused local `r = E(K1, Fr(3, 5))` immediately before `rr = E(K2, Fr(3, 5))`; zero effect on correctness or output.)*

### 2.3 Proposition 3 & Theorem 4 ($d = 2$ Non-Real Quadratic Proof)
- **Proposition 3 (`README.md:72-76`):** With $H(\alpha) \ge 2$, $\log H(\alpha) > 0$. By Lemma 2, $|\log H(A - \alpha) - \log H(\alpha)| \le \log K(d, A)$; for $H(\alpha) > K(d, A)$, $\log H(A - \alpha) > 0$ and
  $$\frac{1}{1 + \frac{\log K}{\log H(\alpha)}} \le \frac{\log H(\alpha)}{\log H(A - \alpha)} \le \frac{1}{1 - \frac{\log K}{\log H(\alpha)}},$$
  tending to $1$ as $H(\alpha) \to \infty$. Since $\sigma(\alpha) \ge 0$, the limsup is unchanged (including when $\infty$). Sound.
- **Theorem 4, $d = 2$ equality proof (`README.md:86`):** Let $\alpha \in \mathbb{C} \setminus \mathbb{R}$ be quadratic with primitive minimal polynomial $a t^2 + b t + c \in \mathbb{Z}[t]$ ($a > 0$, positive leading coefficient normalization). Since $\alpha \notin \mathbb{R}$, $D := 4ac - b^2$ is a positive integer with $D \equiv -b^2 \equiv 0 \text{ or } 3 \pmod 4$, hence $D \ge 3$ (ruling out $1$ and $2$). With $a \le H(\alpha)$, every real $x$ satisfies
  $$|x - \alpha| \ge |\operatorname{Im}\alpha| = \frac{\sqrt{4ac - b^2}}{2a} \ge \frac{\sqrt{3}}{2 H(\alpha)}.$$
  Thus any non-real quadratic $\alpha$ satisfying $|x - \alpha| < H(\alpha)^{-(1 + w)}$ with $w > 0$ has $H(\alpha)^w < 2/\sqrt{3}$, leaving at most finitely many solutions by Northcott. Since real rationals already achieve $w_1^*(x) \ge 0$, non-real quadratics never raise the supremum above $w_2^{*,\mathbb{R}}(x)$, proving $w_2^{*,\mathbb{R}}(x) = w_2^*(x)$ and $S_2(x) = 1 + w_2^*(x)$ for every real $x > 1$. Sound.

### 2.4 Proposition 7 & Two-Line $\gamma = 1$ Proof
- `README.md:152-154` includes all required hypotheses ($a < b$, $\gamma \ge 0$, $H : F \to [1, \infty)$), restricts the finiteness claim to $\alpha \in F \cap [a, b]$, covers all heights $\ge 1$ via dyadic blocks $[2^k, 2^{k+1})$ ($k \ge 0$), takes the countable union $Z = \bigcup_{m \ge 1} Z_m$ for $E_m = \gamma + 1/m$, and correctly deduces $S^F(x) \le \gamma$ for $x \in (a, b) \setminus Z$ because $E > \gamma \ge 0$ forces $H(\alpha)^{-E} < \min(x - a, b - x)$ for large $H(\alpha)$, pulling $\alpha$ inside $[a, b]$.
- **Two-line $\gamma = 1$ proof (`README.md:156`):** Putting $M = \lfloor \sqrt{T} \rfloor \ge 1$ for $T \ge 1$,
  $$N_T(T) \le \sum_{q=1}^{M} \bigl((b - a)q + 1\bigr) = (b - a)\frac{M(M+1)}{2} + M \le (b - a)M^2 + M^2 = (b - a + 1)M^2 \le (b - a + 1)T,$$
  since $M(M+1)/2 \le M^2$ and $M \le M^2 \le T$ for every integer $M \ge 1$. The constant $C = b - a + 1$ holds for all $T \ge 1$ and $a < b$. Sound.

---

## 3. Independent Hail Replay Receipt

- **Host & Toolchain:** Hail (`ssh -o BatchMode=yes hail`, `Linux Hail 7.0.0-43-generic #43-Ubuntu SMP PREEMPT_DYNAMIC Fri Oct 23 13:25:25 UTC 2026 x86_64 GNU/Linux`, `Python 3.14.4`). Never ran on WSL; `~/wave3b-timing` untouched; temporary directory `/tmp/p79e-recheck-*` removed and confirmed absent (`CLEAN_OK`).
- **Exact LF git blobs exported at `a6ac06a493f58198809cf0ce2364a1696c6edd03` (`git -c core.autocrlf=false archive`):**
  - `check_bases.py`: 1,078 lines, 43,030 bytes, 0 CR bytes, SHA-256 `684d99ddec61c9b0c482040e4d37a0379659d7bb3ad71f854d9e3053792d0e37` (matches `README.md:221`).
  - `expected_output.txt`: 125 lines, 10,997 bytes, 0 CR bytes, SHA-256 `a573c28f9721b75fa68a3ce153360ff05d1e0c7fd6eef7bc36a7a04560e1f790` (matches `README.md:5, 221`).
- **Execution & Byte-Identity Checks:**
  - `python3 -I -B check_bases.py > out_n.txt`: exit `0`, 125 lines, 10,997 bytes, SHA-256 `a573c28f9721b75fa68a3ce153360ff05d1e0c7fd6eef7bc36a7a04560e1f790`.
  - `python3 -I -B -O check_bases.py > out_o.txt`: exit `0`, 125 lines, 10,997 bytes, SHA-256 `a573c28f9721b75fa68a3ce153360ff05d1e0c7fd6eef7bc36a7a04560e1f790`.
  - `cmp -s out_n.txt out_o.txt`: **IDENTICAL** (`check_bases.py` contains zero `assert` statements).
  - `cmp -s out_n.txt expected_output.txt`: **IDENTICAL**.
  - `cmp -s out_o.txt expected_output.txt`: **IDENTICAL**.
