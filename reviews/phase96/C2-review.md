# Phase 96 Package C2 — Independent Adversarial Proof & Code Review

- **Target package:** `notes/phase96/NativeSources/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Base commit SHA:** `73a6957afafe864c55b1c9db5fe4a0311031f7af`
- **Review branch:** `t3/phase96-c2-adversarial-review`
- **Review type:** Fresh independent cross-family adversarial proof and code review (authoring family: Codex; reviewing family: Gemini)
- **Verdict:** **ACCEPT WITH MINOR NOTES**
- **Findings count:** **0 Blocker · 0 Major · 2 Minor**

> **Standing disclaimers.** Finite checks certify only their stated finite inputs. Cross-model review is not independent human peer review.

---

## 1. Executive Summary

Phase 96 Package C2 (`notes/phase96/NativeSources/`) delivers two strictly separated claims:

1. **Paper proof:** For any fixed finite family of reals given by primitive-recursive rational enclosures, one primitive-recursive permutation of the integer bases $b \ge 2$, with primitive-recursive inverse, achieves $J \le (m+1)(\lceil \log_2 N \rceil - 1) = O(\log N)$ (hence $(\log J)/N \to 0$) across all four first-failure tests (instantaneous/persistent, star/extreme) for every member of the family and every fixed tolerance $0 < \epsilon < 1$. The key technical advance over `GF-667` and `GF-693` is replacing the small-denominator choice $b = q+1$ (which concentrates around $\{x\}$ for extreme discrepancy) with $b = q$ (or $b = 2$ for $q = 1$) combined with a translated Fourier tent centered at $2r = w/2$. This yields an unguarded disjunction (box $\lor$ signed one-sided edge) certifying star discrepancy $D_N^\star(x; b) \ge 1 - 1/N - w$ uniformly for all $1 \le N \le d+1$ without deciding the sign of $e_0$, irrationality, or exact boundary equalities—covering rational inputs including $x = 0$.
2. **Five native sources and finite certificate:** Separate explicit recurrences, tail bounds, independent second enclosures, and storage/bit-cost budgets are provided for `BC-01` ($\sqrt{2}$), `BC-04` ($\varphi$), `BC-08` ($\pi$), `BC-09` ($\ln 2$), and `BC-16` ($e$), alongside a coarse-convergent residue filter and a proved quadratic-irrationality separation ($|x - a/q| \ge 1/(4q^2)$ forcing $q \ge H/4$ and ruling out $b \in \{q, q+1\}$ as absolute-error certificates at $d \ge 3$). At stage 3 ($N = 8$), the coarse filter reduces 20,475 candidate tests to 6,990 unique tests (17,100 vs. 30,585 coordinate evaluations), while every coarse fraction fails to preserve the full orbit ($b^7 |x - a/q| > 1$, missing the guarded box at steps 2, 2, 2, 2, 5).

Every mathematical proof, inequality, quantifier order, bit-cost envelope, scope boundary, and benchmark-neutrality constraint withstood independent adversarial falsification attempts. No stopped Pell or logarithm recurrence programme is reopened, no fixed-base normality or benchmark status change is inferred, and termination speed / finite candidate counts are cleanly separated from binary polynomial-time execution. Independent static AST inspection and isolated scratch replays of `verify.py` under both `python -I -B` and `python -I -B -O` reproduce `expected.txt` (`1,344` B, `0` CR bytes, SHA-256 `249d943f6ebcc843dc392c6cfbdc92df73d540e7e32aa2609862f24c940b72cc`) with empty `stderr` and cleanly reject deliberate corruptions. Two minor documentation/edge-case items are recorded in §4.

---

## 2. Adversarial Mathematical Verification

### 2.1 Disjunction Predicate, $y_0$ Handling, Strictness & All Four Tests (`README.md` L7–L42)

- **Disjunction predicate:** At stage $j \ge 2$, $d = 2^j - 1 \ge 3$, $w = 1/j \le 1/2$.
  - *Box* ($0 < \{b^i x\} < w$ for $1 \le i \le d$): all $N-1$ positive-time samples $y_1, \dots, y_{N-1}$ lie in $[0, w)$ for every $1 \le N \le d+1$. Regardless of $y_0 = \{x\}$, the empirical mass of $[0, w)$ is at least $(N-1)/N$, giving excess $\ge 1 - 1/N - w$ (and for $N = 1$, $1 - 1 - w = -w < 0 \le D_1^\star$ holds vacuously).
  - *Edge* ($b^{d-1}\|bx\| < w$): writing $bx = m + e_0$ with $|e_0| = \|bx\|$, for every $1 \le i \le d$ we have $|b^{i-1} e_0| \le b^{d-1}|e_0| < w \le 1/2$, so all $b^{i-1} e_0$ share a common sign and never wrap past $1/2$.
    - If $e_0 \ge 0$ (including $e_0 = 0$), $\{b^i x\} = b^{i-1} e_0 \in [0, w)$, giving excess on $[0, w)$ at least $1 - 1/N - w$.
    - If $e_0 < 0$, $\{b^i x\} = 1 + b^{i-1} e_0 \in (1 - w, 1)$, so none of $y_1, \dots, y_{N-1}$ falls in the valid initial test interval $[0, 1 - w)$; at most $y_0$ lies there, giving deficit $(1 - w) - \text{freq}([0, 1 - w)) \ge (1 - w) - 1/N = 1 - 1/N - w$.
  - **Falsification check on common-side necessity (L24):** Splitting positive-time points equally between $[0, w)$ and $(1-w, 1)$ keeps star discrepancy near $1/2$ while extreme discrepancy approaches $1$, confirming that keeping all $b^{i-1} e_0$ on one side of $0$ is strictly necessary for the star bound.
  - **All four tests and strict inequality:** Instantaneous star failure $D_N^\star(x; b) > \epsilon$ holds strictly whenever $1 - 1/N - 1/j > \epsilon$ (equality passes). Because $D_N \ge D_N^\star$ and persistent-range failure at $N$ requires instantaneous failure at some $M \ge N$ (satisfied at $M = N$), instantaneous star failure implies all four failures simultaneously.
- **Guarded dyadic search (L26–L42):** Blocks $2^{h-1} < b \le 2^h$ ($h \ge 1$) partition $\mathbb{Z}_{\ge 2}$. With $g = L(256j) = \lceil \log_2(256j) \rceil$, $\eta = 2^{-g} \le w/256$, and $P = hd + g$, rounding the lower endpoint of a width-$\le 2^{-(P+1)}$ enclosure down to the $2^{-(P+1)}$ grid yields $0 \le x - z < 2^{-P}$, hence $b^i |x - z| \le 2^{hd} 2^{-(hd+g)} = \eta$ for $1 \le i \le d$.
  - *Guarded edge* ($b^{d-1}\|bz\| + \eta < w$): by subadditivity $\|bx\| \le \|bz\| + b|x - z|$, $b^{d-1}\|bx\| \le b^{d-1}\|bz\| + b^d |x - z| \le b^{d-1}\|bz\| + \eta < w$, holding across integers without case-splitting.
  - *Guarded box* ($\eta < \{b^i z\} < w - \eta$): since $|b^i(x - z)| \le \eta$ and $w \le 1/2 < 1$, $\{b^i z\} + b^i(x - z) \in (0, w) \subset (0, 1)$ cannot wrap across $0$ or $1$, certifying $0 < \{b^i x\} < w$.

### 2.2 Uniform Stopping Bound, Translated Tent & Shared Permutation (`README.md` L44–L71)

- **Parameters and dichotomy (L46–L60):** With $d \ge 1$, $r = w/4 \le 1/8$, $K = \lceil 8d / r^{d+1} \rceil \ge 512$, $t_0 = r^d / 4 \le 1/32$, $t_{i+1} = t_i^2 / 4$, $T = t_{d-1}$, $L_0 = \lceil 1/T \rceil \ge 32$, $Q = d!\, K L_0^{d-1} \ge 512$, $\Delta = r / (2 Q^{d-1}) \le 1/16 < 1/2$, and $B = \max(Q, 1 + \lceil 1/(2\Delta T) \rceil)$:
  - *Small-denominator branch ($\exists 1 \le q \le Q$ with $\|qx\| < \Delta$):* Setting $b = q$ ($q \ge 2$) or $b = 2$ ($q = 1$) gives $2 \le b \le Q \le B$ (valid because $Q \ge 512 \ge 2$). For $q \ge 2$, $b^{d-1}\|bx\| < Q^{d-1}\Delta = r/2 < r$; for $q = 1$, $\|2x\| \le 2\|x\| < 2\Delta$ and $2^{d-1} \le Q^{d-1}$ give $b^{d-1}\|bx\| < 2 Q^{d-1}\Delta = r$. In the block containing $b$, $b^d |x - z| \le \eta$, so $b^{d-1}\|bz\| + \eta \le b^{d-1}\|bx\| + 2\eta < r + 2\eta \le w(1/4 + 1/128) < w$. This works verbatim for rationals, including $x = 0$ (where $q = 1 \implies b = 2$ immediately passes the guarded edge test).
  - *Large-denominator branch ($\|qx\| \ge \Delta$ for all $1 \le q \le Q$):* Since $\Delta < 1/2$, $M = \lceil 1/(2\Delta T) \rceil \ge \lceil 1/T \rceil = L_0$, so GF-667's van der Corput differencing applies over $b \in \{2, \dots, M+1\} \subseteq [2, B]$. After $k - 1$ shifts in $[1, L_0 - 1]$, the linear slope is $qx$ with $1 \le |q| = k!\,|m_k|\,s_1\cdots s_{k-1} \le Q$, giving leaf bound $1/(2M\|qx\|) \le 1/(2M\Delta) \le T \le t_{k-1}$ and induction step $A^2 \le 2/L_0 + 2 t_{i+1} \le 4 t_{i+1} = t_i^2$, hence $|M^{-1}\sum_{b=2}^{M+1} e(x\sum_{i=1}^d m_i b^i)| \le t_0$ for all nonzero rows of height $\le K$.
  - *Translated tent:* $g(u) = \max(0, 1 - \|u - 2r\|/r)$ is the $2r$-translate of $r^{-1} (\mathbf{1}_{[-r/2, r/2]} * \mathbf{1}_{[-r/2, r/2]})$, so $\widehat{g}(0) = r$, $\sum_{k\in\mathbb{Z}} |\widehat{g}(k)| = 1$, and $|\widehat{g}(k)| = \frac{\sin^2(\pi k r)}{\pi^2 r k^2} < \frac{1}{r k^2}$ for $k \ne 0$. By union bound over coordinates, the tail $\max_i |m_i| > K$ contributes at most $d \cdot 2\sum_{k>K} (rk^2)^{-1} < 2d/(rK) \le r^d/4 = t_0$, and retained nonzero rows contribute at most $(1 - r^d)t_0 < t_0$. Thus the mean of $\prod_{i=1}^d g(b^i x)$ is at least $r^d - 2t_0 = r^d/2 > 0$, forcing some $b \in [2, M+1] \subseteq [2, B]$ to satisfy $r < \{b^i x\} < 3r$ for all $1 \le i \le d$. Since $2\eta \le r/32 < r$ and $3r + \eta < 4r = w < 1$, $\{b^i z\} \in (r - \eta, 3r + \eta) \subset (\eta, w - \eta)$, passing the guarded box test.
  - *Scale verification (L62, L170):* Unrolling $t_i = 4(t_0/4)^{2^i}$ gives $\log(1/T) = \Theta_j(d 2^d)$, $\log Q = \Theta_j(d^2 2^d)$, $\log(1/\Delta) = \Theta_j(d^3 2^d)$, and $\log B = O_j(d^3 2^d)$. Independent exact/50-digit evaluation reproduces the cited ceilings verbatim: at $j = 2$ ($d = 3, g = 9$), $(h_*, P_*) = (292, 885)$; at $j = 3$ ($d = 7, g = 10$), $\log_2(4j Q^{d-1}/T) = 69106.64095\dots$, giving $(h_*, P_*) = (69107, 483759)$.
- **Permutation, inverse, primitive recursion & quantifier order (L66–L71):**
  - Stage $j \ge 2$ ($s = j - 1$) uses $m + 1$ slots ($6$ for $m = 5$): one request per member (substituted by least unused on repeat) plus one least-unused filler.
  - *Injectivity:* Every slot outputs a fresh integer $\ge 2$.
  - *Coverage & inverse bound:* By induction on $s \ge 1$, the filler at slot $(m+1)s$ forces all of $\{2, \dots, s+1\}$ to appear after $s$ stages, so every $b \ge 2$ appears at or before slot $(m+1)(b-1)$. Each least-unused search at slot $k$ is bounded by $k+1$ via pigeonhole.
  - *Primitive recursion:* $h_*(j) = L(B(j))$ is elementary (hence primitive recursive) in $j$ and independent of $x$. Bounded search up to $h_*(j)$ using the family's primitive-recursive enclosure names, bounded prefix simulation of length $k$, and bounded inverse search up to $(m+1)(b-1)$ are all primitive recursive.
  - *Quantifier order:* $\forall$ finite family $\{x_1, \dots, x_m\}$ (with primitive-recursive enclosure names), $\exists$ primitive-recursive permutation $\pi$ (with primitive-recursive inverse), $\forall x \in \{x_1, \dots, x_m\}$, $\forall \epsilon \in (0, 1)$, $\forall$ test in the four-test suite, $J \le (m+1)(\lceil \log_2 N \rceil - 1)$ once $N \ge 3$ and $1 - 1/N - 1/\lceil \log_2 N \rceil > \epsilon$. Properly disclaims any single order for unspecified inputs.

### 2.3 Coarse/Fine Residue Filter, Amplification & Quadratic Separation (`README.md` L72–L96)

- **Fine residue test (L74–L79):** With reduced $a/q$, $|x - a/q| \le \delta \le 2^{-P}$, and $R_i = b^i a \bmod q$, we have $b^i \delta \le b^d \delta \le 2^{hd} 2^{-(hd+g)} = \eta$ for $b \le H = 2^h$. Clearing denominators confirms both the guarded box ($\eta < R_i/q < w - \eta$) and guarded edge ($b^{d-1}\min(R_1, q - R_1)/q + \eta < w$) imply the true predicates and are certified by the same stopping proof.
- **Coarse residue filter (L80–L90):** Given $q \le H$ and $\delta \le 1/(qH)$, any $b \in (H/2, H]$ satisfying either true predicate admits an integer $m$ with $-1/(j(H/2)^{d-1}) < bx - m < 1/j$. Since $|q b(a/q - x)| \le q H \delta \le 1$, the integer $s = b a - q m \equiv b a \pmod q$ strictly satisfies $-1 - q/(j(H/2)^{d-1}) < s < 1 + q/j$, hence $-1 - \lfloor q/(j(H/2)^{d-1}) \rfloor \le s \le 1 + \lfloor q/j \rfloor$. Thus the residue enumeration cannot miss any guarded acceptance. Class visits are at most $3 + 2q/j$, and each arithmetic progression mod $q$ in $(H/2, H]$ has at most $\lfloor (H/2)/q \rfloor + 1 \le 1 + H/(2q)$ lifts, giving $A \le (3 + 2q/j) + (3 + 2q/j)(1 + H/(2q)) = O(1 + H/j + H/q)$ using $q \le H$. (See Minor `C2-m1` regarding $q = 1$ in prose vs. `verify.py`.)
- **Continued-fraction extraction & fallback (L92–L94):** Common floor steps preserve order-reversing monotonicity of $u \mapsto 1/(u - k)$, avoid division by zero via `low == k`, and yield reduced convergents ($|ad - bc| = 1$) valid for every point in the bracket. In the totality fallback for a missing coarse convergent, taking the last convergent $a/q$ of $x_{\rm lo}$ with $q \le H$ gives $|x_{\rm lo} - a/q| \le 1/(q(H+1))$ when the endpoint denominator exceeds $H$ (or $0$ otherwise), so adding bracket width $\le 2^{-t}$ stays $\le 1/(qH)$ provided $2^{-t} \le 1/(qH(H+1))$. Because $qH(H+1) \le 2^{3h+1}$ and stage $j \ge 2$ has $d = 2^j - 1 \ge 3$, $t = 2(hd+g)+8 \ge 6h+26 > 3h+1$ holds with large margin. (See Minor `C2-m2` for noting $d \ge 2$ explicitly.)
- **Proved quadratic-irrationality separation (L96):** Evaluating $u^2 - 2$ (for $\sqrt{2}$) or $u^2 - u - 1$ (for $\varphi$) at $a/q$ yields $|P(a/q)| \ge 1/q^2$; within distance $1$ of the root, the conjugate factor has modulus $< 2\sqrt{2} + 1 < 3.84 < 4$ (resp. $\sqrt{5} + 1 < 3.24 < 4$), giving $|x - a/q| > 1/(4q^2)$ everywhere. Hence $\delta \le 1/(qH) \implies q \ge H/4$ (bounding lifts by $O(1 + H/j)$), and for $b \ge q \ge 2$ and $d \ge 3$, $b^d |x - a/q| \ge q^{d-2}/4 \ge q/4 \ge 1/2 \ge w$, provably excluding $b = q$ or $q+1$ from certifying that horizon via the absolute error test (properly qualified as excluding a certificate, not actual hits).

### 2.4 Five Enclosure Pairs & Bit-Cost Accounting (`README.md` L98–L171)

All ten enclosures (five native + five genuinely independent formulas) were verified mathematically and cross-checked against an independent 250-digit reference at $t \in \{1, 2, 10, 50, 240\}$:

| Constant | Native recurrence & stopping bound ($n \le t+3$) | Independent enclosure (non-circular) | Audit verdict |
|---|---|---|---|
| `BC-01` $\sqrt{2}$ | $(a,b)\mapsto(a+2b,a+b)$ from $(1,1)$; norm $(-1)^{n+1}$, width $1/(bf)$, $bf \ge 2^{2n-1}$ | $\lfloor\sqrt{2\cdot 4^t}\rfloor/2^t + [0, 2^{-t}]$ via `isqrt` | Verified exact |
| `BC-04` $\varphi$ | $(a,b)\mapsto(a+b,a)$ from $(1,1)$; $u\mapsto 1+1/u$ order-reversing, width $1/(bf)$, $F_n F_{n+1} \ge 2^{n-1}$ | $(2^t + \lfloor\sqrt{5\cdot 4^t}\rfloor)/(2^{t+1}) + [0, 2^{-t-1}]$ via `isqrt` | Verified exact |
| `BC-08` $\pi$ | $16\arctan(1/5) - 4\arctan(1/239)$ (quadrant & $\tan = 1$ verified); signed alternating remainder width $|u_n| + |v_n| < 4\cdot 25^{-n}$ | $4(\arctan(1/2) + \arctan(1/3))$ even partial sums $n = 2\lfloor(t+5)/2\rfloor \ge t+4$, positive tail $< 4\cdot 4^{-n} < 2^{-t}$ | Verified exact |
| `BC-09` $\ln 2$ | $\int_0^{1/3} 2/(1-s^2)\,ds$; positive geometric tail $< (9/8)u_n \le (3/4)9^{-n}$ | $\sum_{k=1}^t 1/(k 2^k)$ with positive tail $< 1/((t+1)2^t)$ | Verified exact |
| `BC-16` $e$ | $(a,b)\mapsto(na+1,nb)$ from $(1,1)$; tail $< 2/((n+1)b)$, $(n+1)! \ge 2^n$ | Hermite/Padé integral $0 < Ae - B = \int_0^1 e^s \frac{s^n(1-s)^n}{n!}\,ds \le \frac{3}{4^n n!}$ ($n = t+1$); signs of $A, B$ and $A \ne 0$ verified; width $\le 3/(4^n n! |A|) < 2^{-t}$ | Verified exact |

- **Bit-cost table & uniform envelope (L138–L162):** Every denominator and integer-sum bound in the table fits strictly inside $D = (m!)^3 (2\cdot 3\cdot 5\cdot 239)^{2m}$ with $m = 2t + 13$ (including the largest term $(n+1)8^n(2n)!\,n!$ for the $e$ integral). The working precision $W = O(P\log(2P))$, block bit budget $O(((t+1)^2 + W + A + Ud)W^3 + A\log(2+A)W)$, and $k$-slot filler scan $O(k^3(l + \ell(k+1)))$ are all conservative and sound.
- **Honest separation of termination proof vs. binary polynomial-time order (L164–L171, L222–L226):** Cross-checked against `GF-667`, `GF-685` B1, `GF-686` §§6–7, and `GF-693` G2 (all cited numbers, including stage-3 open-box hits 4,764 and 1,075 and local precisions 189 and 1,784, match verbatim). Explicitly establishes that materializing even block $h = 1$ at stage $j$ costs $\Omega(2^j)$ bits at a slot of order $j$, ruling out binary polynomial time for the dyadic implementation, and cleanly separates arithmetic input cost from search/output cost.
- **No prohibited claims or revived programmes (L222–L226):** Zero fixed-base normality, simple normality, nonnormality, independence, or transcendence inferences; zero benchmark roster or status edits; zero resurrection of stopped Pell or logarithm recurrence programmes.

---

## 3. Independent Code Audit & Isolated Replay (`notes/phase96/NativeSources/verify.py`)

### 3.1 File Integrity & Static AST Audit

- `notes/phase96/NativeSources/README.md`: `25,355` B, `0` CR bytes, SHA-256 `f18a6cf4f3dad6e37101ef375aab23d31096c4675477f3b820a6cd2f5753a5a8`
- `notes/phase96/NativeSources/verify.py`: `11,896` B, `0` CR bytes, SHA-256 `af22524ad84586d72d902cf498278e340df0b888bd4d6095c26867d052af5d2a`
- `notes/phase96/NativeSources/expected.txt`: `1,344` B, `0` CR bytes, SHA-256 `249d943f6ebcc843dc392c6cfbdc92df73d540e7e32aa2609862f24c940b72cc`
- **AST audit of `verify.py`:**
  - `0` `float` constants, `0` `complex` constants, `0` `assert` statements (all checks use `require(...)` raising `ValueError`, active under `-O`), `0` `float`/`complex`/`eval`/`exec` calls.
  - Standard library only: `fractions.Fraction`, `math.comb`, `math.factorial`, `math.isqrt`, `sys`.
  - The sole `/` operators occur on line 99 (`low, high = 1/(high-k), 1/(low-k)` inside `convergents`), where `high` and `low` are `Fraction` instances and `k` is `int`, verified at runtime to yield exact `Fraction` objects exclusively.
  - Host/local path scan across `README.md`, `verify.py`, and `expected.txt`: `0` hits.
  - Outward rounding in `search()` (L229–L231) and `controls()` (L294) uses `floor` for lower bounds and `-floor(-...)` for upper bounds (all sound).

### 3.2 Isolated Scratch Replays & Corruption Controls

Replayed in fresh empty temporary directories using CPython `3.13.13` under both `python -I -B` and `python -I -B -O`:

| Replay / Mutation | `-I -B` exit / stdout / error | `-I -B -O` exit / stdout / error | Result |
|---|---|---|---|
| Clean `verify.py` (bare) | `0` / `1,344` B (`0` CR, empty `stderr`, exact SHA-256) | `0` / `1,344` B (`0` CR, empty `stderr`, exact SHA-256) | PASS |
| Clean `verify.py --check expected.txt` | `0` / `1,344` B (`0` CR, empty `stderr`, exact SHA-256) | `0` / `1,344` B (`0` CR, empty `stderr`, exact SHA-256) | PASS |
| Mutated `expected.txt` (1 byte flipped) | `1` / `0` B / `ValueError: transcript mismatch` | `1` / `0` B / `ValueError: transcript mismatch` | REJECTED |
| Corrupt `BC-01` native (`a+2b -> a+3b`) | `1` / `0` B / `ValueError: width` | `1` / `0` B / `ValueError: width` | REJECTED |
| Corrupt `BC-16` independent integral sign | `1` / `0` B / `ValueError: source mismatch` | `1` / `0` B / `ValueError: source mismatch` | REJECTED |
| Weaken fine precision (`1 << p` -> `1 << h`) | `1` / `0` B / `ValueError: different first guarded hits` | `1` / `0` B / `ValueError: different first guarded hits` | REJECTED |
| Substitute `coarse` for `fine` in search | `1` / `0` B / `ValueError: sieve loss` | `1` / `0` B / `ValueError: sieve loss` | REJECTED |
| Drop $s < 0$ from `shortlist` (`--check`) | `1` / `0` B / `ValueError: transcript mismatch` | `1` / `0` B / `ValueError: transcript mismatch` | REJECTED |
| Drop $s \le 0$ from `shortlist` (`range(1, ...)`) | `1` / `0` B / `ValueError: sieve loss` | `1` / `0` B / `ValueError: sieve loss` | REJECTED |
| Allow equality in `residue_test` (`<` -> `<=`) | `1` / `0` B / `ValueError: equality` | `1` / `0` B / `ValueError: equality` | REJECTED |
| Lower block cap (`range(1, 14)` -> `range(1, 13)`) | `1` / `0` B / `ValueError: UNRESOLVED block cap` | `1` / `0` B / `ValueError: UNRESOLVED block cap` | REJECTED |

Also verified all table entries and stage-3 aggregate sums in `README.md` against `expected.txt` (`scanned = 20,475`, `classes = 8,138`, `lifts = 7,004`, `listed = 6,990`, `dySteps = 30,585`, `cfSteps = 17,100`, coarse `min_err * b^7 > 1` on all five sources with misses at steps `2, 2, 2, 2, 5`, and all five outward star-discrepancy control rows).

---

## 4. Findings

**Counts:** `0` Blocker · `0` Major · `2` Minor.

### Minor `C2-m1`: Prose-vs-implementation mismatch on $q = 1$ in `shortlist`

- **Locators:** `notes/phase96/NativeSources/README.md` L90 (*"For $q=1$ take the sole class."*), L188 (*"8,138 class visits, 7,004 lifts"*); `notes/phase96/NativeSources/verify.py` L122–L134 (`shortlist`); `notes/phase96/NativeSources/expected.txt` L4–L6, L9–L11.
- **Issue:** `shortlist(z, h, d, j)` does not branch on `q == 1`. Using Python's `pow(p, -1, 1) == 0`, it executes the general loop `range(-left, right + 1)` with `left = right = 1` (since $q = 1, j \ge 2$), visiting **3** copies of the trivial class mod $1$ and generating $3(H/2)$ duplicate lifts before deduplicating. This executes in 4 blocks per stage: `BC-08` ($h = 1, 2$, `coarse = 3/1`), `BC-09` ($h = 1$, `coarse = 1/1`), and `BC-16` ($h = 1$, `coarse = 3/1`), inflating `classes` by $+8$ (`8,138` vs. `8,130` at stage 3) and `lifts` by $+10$ (`7,004` vs. `6,994` at stage 3; 10 of the 14 deduplicated lifts at stage 3 come solely from repeating $q = 1$). Correctness, unique candidate counts (`6,990`), coordinate counts (`17,100`), winning bases, and the upper bounds $3 + 2q/j$ and $(3 + 2q/j)(1 + H/(2q))$ are unaffected.
- **Resolution test:** Either (a) edit `README.md` L90 to note that the uniform loop $s \in [-1 - \lfloor q/(j(H/2)^{d-1}) \rfloor, 1 + \lfloor q/j \rfloor]$ is also run for $q = 1$ (with modular inverse $0 \bmod 1$) and deduplicated, leaving `verify.py` and `expected.txt` unchanged; or (b) add `if q == 1: return list(range(half + 1, 2 * half + 1)), 1, half` in `shortlist`, regenerate `expected.txt`, re-verify both `-I -B` and `-I -B -O` replays, and update the stage-3 prose totals in `README.md` L188 to `8,130` class visits and `6,994` lifts.

### Minor `C2-m2`: Unstated $d \ge 2$ scope condition in the coarse-fallback width bound (and conservative `UNRESOLVED box` on exact integer coordinates in `direct`)

- **Locators:** `notes/phase96/NativeSources/README.md` L46 (*"Here $d \ge 1$ can be arbitrary"*), L94 (*"The bracket width is less than $1/(qH(H+1))$, enough for $1/(qH)$ overall."* ); `notes/phase96/NativeSources/verify.py` L173–L181 (`direct`).
- **Issue:** (1) In the coarse-fraction fallback proof (L94), $2^{-t} < 1/(qH(H+1))$ follows from $qH(H+1) \le 2^{3h+1}$ and $t = 2(hd+g)+8 > 3h+1$, which holds unconditionally for all $h \ge 1$ whenever $d \ge 2$ (and in particular throughout stage $j \ge 2$, where $d = 2^j - 1 \ge 3$ gives $t \ge 6h+26 > 3h+1$), whereas carrying over $d = 1$ from L46 would fail once $h > 2g + 7$. (2) In `direct()`, if a degenerate point interval `(x, x)` has a non-edge rational with $b^i x \in \mathbb{Z}$ for some $i \ge 2$ (e.g., $x = 1/9, b = 3, d = 3, w = 1/2$ at $i = 2$), `a == c == m` does not satisfy `a >= m + w` and triggers `UNRESOLVED box` rather than returning `(None, None)`. On the five irrational constants and tested controls this never occurs, and raising `UNRESOLVED` is strictly conservative (never a false positive or false negative).
- **Resolution test:** Add a parenthetical in `README.md` L94 noting that $d = 2^j - 1 \ge 3$ gives $t = 2(hd+g)+8 \ge 6h+26 > 3h+1$ so $2^{-t} < 1/(qH(H+1))$, and optionally note in `direct()` (or add `if c <= m: return None, None`) if `direct()` is ever reused on general rational point intervals.

---

## 5. Verdict

**ACCEPT WITH MINOR NOTES** (`0` Blocker, `0` Major, `2` Minor).

Package C2's main paper theorem, five source-specific enclosure pairs, quadratic-irrationality certificate obstruction, bit-cost accounting, scope boundaries, and exact rational verification script are mathematically sound and independently reproduced. Resolving the two minor notes (`C2-m1` and `C2-m2`) is optional polishing and does not affect any mathematical conclusion or the integrity of the finite certificate.

*Finite checks certify only their stated finite inputs. Cross-model review is not independent human peer review.*
