# Phase 54 R2-Ex-Q-Neon — Adversarial review of W2-Ex-Q-Conv

**Object of review.** [W2-Ex-Q-Conv note](w2-ex-q-conv-astra.md), [exact verifier](../../scripts/phase54_w2_ex_q_astra.py), and [portable manifest](manifests/q-jensen-shell-hail-spec.json) in the shared workspace on `C:\Users\chaos\MathematicsResearch`.

**Status of this review.** This is an independent cross-provider AI review (`gemini-4-neon` auditing a lane authored by `gpt-6.2-astra`). Cross-provider AI review is **not** independent human peer review, and it does not promote any evidence label or benchmark status. Only this file (`notes/phase54/r2-ex-q-review-neon.md`) was written; no other file was edited, and no `git commit`, `git push`, `lake build`, or Hail SSH command was executed.

## Verdict

**Accept with minor fixes.**

Zero **Critical** and zero **Major** findings. Every mathematical inequality, higher-order convolution normalization, shell indexing rule, Jensen/power enclosure, divisor-monotonicity transfer, uniform exponent cover, approximate-domination signed-$\rho$ argument, and Lean-port compatibility claim was re-derived from first principles and verified against the code, the manifest, [Candidate Q v1](../../papers/candidate-q-additive-bases-v1/paper.tex), [Phase 52 W2-Ex-Q](../phase52/w2-ex-q-sectors-degree-d-sol.md), and [ClassicalDigitObstructions.lean](../../NormalityChecker/ClassicalDigitObstructions.lean).

Independent checks confirm:
1. Exact byte-for-byte replay under both `python -I -B` and `python -I -B -O` (exit 0, empty stderr, 1,305 identical LF-only bytes matching all recorded SHA-256 digests), plus `--lean` output (6,585 bytes matching SHA-256).
2. Independent AST audit confirms zero floats, zero complex literals, zero `ast.Div`, zero `ast.Assert`, zero negative/non-literal exponents in `**`, and a strict stdlib-only import surface.
3. Independent pairwise-disjointness plus rectangular-volume partition checks confirm exact partitions across all 10 sector-covered families (including all $64^7 = 4{,}398{,}046{,}511{,}104$ cells of the 406-row quadratic cover).
4. Independent float64 re-implementation of Equations (1)–(2) on finer grids (2048–4096 samples/unit, sharing no code with the verifier) finds **zero** rounding-direction violations across every single row and cell of every family; every exact rational enclosure sits strictly above its float64 value by at least $+26.6$ millionths, and identifies the exact same worst row index in every family.
5. Exact bit-for-bit Lean `trigRound` / `meshTest` verification confirms **A7** (`1112129/1000000`) is genuinely drop-in compatible with `QuadraticRow`, `compactIndex`, `compact_cap_check`, `compact_sector_check`, and the `1/256` mesh in `NormalityChecker/ClassicalDigitObstructions.lean`, while **A16** and the **18-row `229/200`** certificate have every required Lean extension accurately itemized.

Only two **Minor** clarity/evidence-label tightenings and three **Nit** observations remain.

---

## 1. Findings

### Critical

None.

### Major

None.

### Minor

**MN-1. Local evidence labels in §4 omit "Finite certificate" for the concrete numerical transfers** ([w2-ex-q-conv-astra.md](w2-ex-q-conv-astra.md) lines 84 and 93).
- Line 84 opens with `**Paper proof with External input.**` and deduces $\liminf C_e(N;x)/\sqrt N \ge \sqrt{2\beta_2} > \sqrt{117/50}$. While the abstract inequality $\ge \sqrt{2\beta_2}$ is **Paper proof with External input (Ridout)**, the strict numerical lower bound $\sqrt{117/50}$ depends on the **Finite certificate** for $\beta_2 > 117/100$. Label this paragraph `**Paper proof with Finite certificate and External input.**`.
- Line 93 opens with `**Paper proof.**` and deduces the strict numerical upper bounds $50/117$, $100/693$, $25/702$, $5000/(5667\,h!)$, and $15/(17\,h!)$. Because these numerical thresholds depend on the certified $\beta_h$ bounds, label this paragraph `**Paper proof with Finite certificate.**` (matching `papers/candidate-q-additive-bases-v1/paper.tex` Theorems A(ii)/B and R1-Q-Opus MN-4).
- Line 14 already states globally that the new bounds have paper proofs using the finite certificates, so this is a local precision fix rather than a scope misrepresentation.

**MN-2. Two implicit steps in the prose proofs of §1 and §5 are valid in code and worth making explicit** ([w2-ex-q-conv-astra.md](w2-ex-q-conv-astra.md) lines 41 and 106–112).
- *Uniform residual shell domination (§1, line 41):* Using the global $a_H$ everywhere on $[0, h]$ for the residual term $\lambda a(t) + V(t)$ while keeping the finer average $\frac{1}{H}\sum_{j=1}^H a_j$ for $\sigma$ requires $a_j \le a_H$ for all $1 \le j \le H$ (since $\lambda > 0$). This holds automatically in `row_bound` line 274 because `a[j]` is the maximum of `dv` over the nested prefix `[0, (j+1)*step]` plus the same uniform error `de`. Adding one clause noting $a_1 \le \dots \le a_H$ closes the prose deduction.
- *Signed residual mass $\delta < 0$ in approximate domination (§5, lines 106–112):* Under the approximate-domination hypothesis `hDom` for signed $\rho = \mu*\mu - \sigma$, testing $f \equiv 1$ gives only $\delta = \rho(\mathbb R) \ge -\epsilon$, so $\delta$ can lie in $[-\epsilon, 0)$. Both steps in §5 still hold verbatim when $\delta < 0$: (i) in the Jensen test, $1 - \delta/d' > 0$ holds for all $\delta \le d < d' = d + \epsilon$, so $-(1-\delta/d')(s - \Re(\bar v z)) \le 0$; (ii) in the clamped residual test, replacing $b$ by $\max(0, b) \ge 0$ guarantees $\max(0, b)\delta \le \max(0, b)d'$ even when $\delta < 0$. Stating $\delta \in [-\epsilon, B-1]$ makes this edge case visibly airtight.

### Nit

- **NT-1.** Line 66 reports full-cover quadratic ablations for $H=1$ ("leaves two rows with nonnegative enclosures") and $H=8$ ("worst ceiling of $-624$ millionths"). Both statements are true and independently verified below ($H=1$ leaves rows 136 at `+191` and 161 at `+465`; $H=8$ has worst row 341 at `-624`), but the default verifier stdout replays only the single-row `row161` ($H=1,8,16$) and `row341` (tangent) diagnostics.
- **NT-2.** Line 62 cites row 268's pre-repair exact ceiling `+11` millionths alongside its repaired ceiling `-1,348` millionths. The repaired `-1,348` is in the manifest and verified; the superseded `+11` is historical discovery provenance not stored in the manifest.
- **NT-3.** Line 93 does not explicitly mention that $\tau = \limsup n_h(k)/k^h$ is finite (immediate from $n_h(k)+1 \le \binom{k+h-1}{h} \le k^h$, proved in the cited `paper.tex`).

---

## 2. Independent Re-derivations

### 2.1 Higher-order joint shell inequality ($h \ge 2$, $1 \le k \le h/2$) — Confirmed

Let $\mu$ be a finite positive Borel measure on $[0, 1]$ with $\mu^{*h} \ge \sigma$ and $\mu([0, 1])^h \le B = 1 + d$.

1. **Mass padding:** Since $\mu([0,1])^h \ge \sigma([0,1]) = 1 > 0$, multiplying $\mu$ by $c = B^{1/h}/\mu([0,1]) \ge 1$ yields a positive measure $\mu' = c\mu$ still supported on $[0, 1]$ with $(\mu')^{*h} = c^h \mu^{*h} \ge \sigma$ and exact mass $M = \mu'([0,1]) = B^{1/h}$. Writing $\nu = (\mu')^{*h} = \sigma + \rho$ gives $\rho \ge 0$ with exact total mass $\rho(\mathbb R) = B - 1 = d$. This padding step is essential when $q < 1$, because without it $\lambda = (1+\delta)^{q-1}$ would decrease with $\delta$ and could exceed $B^{q-1}$.
2. **Sum-difference support bound:** On $[0, 1]^h$ with $1 \le k \le h/2$, set $t = \sum_{i=1}^h x_i$ and $u = \sum_{i=1}^k x_i - \sum_{i=k+1}^{2k} x_i$. Clearly $|u| \le k$. Because $2k \le h$ and every $x_i \ge 0$, both $\sum_{i=1}^k x_i \le t$ and $\sum_{i=k+1}^{2k} x_i \le t$, giving $|u| \le t$. Replacing $x_i \mapsto 1 - x_i \in [0, 1]$ maps $(t, u) \mapsto (h - t, -u)$, giving $|u| \le h - t$. Thus $|u| \le \min(k, t, h - t)$ holds for **every** $h \ge 2$ and $1 \le k \le h/2$ (no $h = 2$ restriction).
3. **Pushforward and $\lambda$ factor:** Integrating $w(u) + a(t) \ge 0$ against $(\mu')^{\otimes h}$ integrates out the $h - 2k$ unused coordinates $x_{2k+1},\dots,x_h$ in the $w(u)$ term, contributing $M^{h-2k}$. Dividing by $M^{h-2k} > 0$ gives
   $$0 \le \int w\,d(\eta * \widetilde\eta) + \lambda \int a\,d\nu, \qquad \eta = (\mu')^{*k}, \quad \lambda = M^{2k-h} = B^{2k/h - 1} = B^{q-1} = \frac{(1+d)^q}{1+d}.$$
   Since $\widehat{\eta * \widetilde\eta}(f) = |\widehat{\mu'}(f)|^{2k} = (|\widehat{\mu'}(f)|^h)^{2k/h} = |\widehat\nu(f)|^q$ and $\eta * \widetilde\eta$ is even, $\int \cos(\pi f u)\,d(\eta * \widetilde\eta) = |\widehat\nu(f)|^q$.
4. **Shell indexing for $k = 1$, $h \ge 2$ (`periodic=False`):** Partition $[0, h]$ into $hH$ subintervals $I_m = [m/H, (m+1)/H]$ ($0 \le m < hH$). On $I_m$, $t \le (m+1)/H$, $h - t \le (hH - m)/H = ((hH - 1 - m) + 1)/H$, and $1 = ((H-1)+1)/H$, so $\min(1, t, h - t) \le (r(m) + 1)/H$ where $r(m) = \min(m, hH - 1 - m, H - 1)$. This matches `row_bound` line 286 (`min(j, extent*shells-1-j, shells-1)`) exactly. On $[0, 1]$ ($0 \le m < H$), since $h \ge 2$ implies $hH - 1 - m \ge H > m$, we have $r(m) = m$, so $\int_0^1 a(t)\,dt = \frac{1}{H}\sum_{j=0}^{H-1} a[j]$. At any shared endpoint $m/H$, both adjacent shells satisfy the support bound, and `rv[j*step:(j+1)*step+1]` includes both closed endpoints.
5. **Periodic shell inequality for $h \ge 16$, $k = \lfloor h/16 \rfloor$ (`periodic=True`):** Writing $h = 16k + r$ with $k \ge 1$ and $0 \le r \le 15$ gives $16k \le h \le 16k + 15 < 32k$, hence $q = 2k/h \in [1/16, 1/8]$ and $1 \le k \le h/2$. The verifier enforces $F \equiv 0 \pmod 4$, so every physical frequency $F/4$ is a positive integer; hence $-w(u)$ is even and $2$-periodic, giving $\sup_{\mathbb R}(-w) = \sup_{[0,1]}(-w) \le a[H-1]$. Setting $a(t) = a[m]$ on $[m/H, (m+1)/H)$ for $0 \le m < H$ (valid since $|u| \le t$) and $a(t) = a[H-1]$ on $[1, h]$ (valid globally by periodicity even when $|u| > 1$) preserves $w(u) + a(t) \ge 0$ everywhere on $[0, 1]^h$, keeps the exact $\sigma$-average $\frac{1}{H}\sum a[j]$, and satisfies $a(t) \le a[H-1]$ everywhere (by nested prefixes, MN-2). Since $V(t)$ also uses only integer physical frequencies (`kind in (0, 2)`), $V$ is $2$-periodic and $\sup_{[0, h]} V = \sup_{[0, 2]} V$.
6. **Pointwise Jensen + concave power tangent (Eq. (2)):** For $z = \widehat\sigma(f)$ ($s = |z| > 0$) and $\rho \ge 0$ of mass $d$, writing $z + \widehat\rho(f) = \int (z + d e^{i\pi (F/4) t})\,\frac{d\rho}{d}$ gives $r = |\widehat\nu(f)| \le s + \int g_f\,d\rho$ by the triangle inequality. For $0 < q \le 1$, concavity of $x \mapsto x^q$ on $[0, \infty)$ yields $r^q \le s^q + q s^{q-1}(r - s)$ for all $r \ge 0$. Because $q s^{q-1} > 0$, substituting the Jensen bound gives $r^q \le s^q + q s^{q-1}\int g_f\,d\rho$. Since $g_f(t)$ changes sign, the verifier encloses $q s^{q-1} = q s^q / s$ bilaterally in $[q\,\text{lo}^q/\text{hi},\, q\,\text{hi}^q/\text{lo}]$ (conservative and valid), takes the nonnegative midpoint $z/S$, and adds $\text{err\_coeff} \cdot 1$ (using $|g_f(t)| \le 1$) plus the complex-chord convexity interpolation bound $\frac{10 F^2}{128 M^2}$ (valid even where $z + d e^{i\omega t} = 0$, since $|e^{i\omega t} - e_{\text{lin}}(t)| \le \frac{\omega^2 h^2}{8} < \frac{10 F^2}{128 M^2}$ by Peano's kernel and $|\cdot|$ is convex).
7. **Uniform exponent monotonicity over $[q_{\text{lo}}, q_{\text{hi}}] \subseteq [1/16, 1/8]$:** Only `kind == 0` (even cap) and `kind == 2` (lower projection) are permitted (`line 408`). For $0 < d < 1$, $d^q \le d^{q_{\text{lo}}}$. For `kind == 2`, `line 250` checks $\text{right} = \text{hi} + d \le 1$, so for all $r \in [\text{left}, \text{right}] \subseteq [0, 1]$, $r^q \ge r^{q_{\text{hi}}}$; concavity of $r^{q_{\text{hi}}}$ and $a \le \text{left}^{q_{\text{hi}}}$, $b \le \text{right}^{q_{\text{hi}}}$ imply $r^{q_{\text{hi}}} \ge a + \text{slope}\cdot(r - \text{left})$ with $\text{slope} \ge 0$ checked. For $\lambda = (1+d)^q/(1+d)$, monotonicity in $q$ gives $\lambda \in [\text{gl}, \text{gh}]$ and `upper_product` selects $\text{gh}$ for nonnegative and $\text{gl}$ for negative arguments.
8. **Divisor monotonicity ($\beta_4 \ge \beta_2 > 117/100$ and composite $5 \le h \le 15$):** If $h = r\ell$ and $\mu \in \mathcal M_h$, decompose $\mu^{*r} = \eta + \zeta$ where $\eta = \mu^{*r}|_{[0,1]}$ and $\zeta = \mu^{*r}|_{(1, r]}$. In $(\eta + \zeta)^{*\ell} = \eta^{*\ell} + \sum_{j=1}^\ell \binom{\ell}{j} \eta^{*(\ell-j)} * \zeta^{*j}$, every $j \ge 1$ term is supported strictly in $(1, h]$ because all summands are nonnegative and at least one exceeds $1$. Hence $\eta^{*\ell} = \mu^{*h} \ge \sigma$ on $[0, 1]$, so $\eta \in \mathcal M_\ell$ and $\beta_\ell \le \eta([0,1])^\ell \le (\mu^{*r}([0,r]))^\ell = \mu([0,1])^h$, giving $\beta_{r\ell} \ge \beta_\ell$. Thus:
   - $\beta_4 \ge \beta_2 > 117/100$ (strictly stronger than the direct $h=4$ power-$1/2$ certificate $287/250 = 1.148$).
   - Among $5 \le h \le 15$, even degrees $6, 8, 10, 12, 14$ satisfy $\beta_h \ge \beta_2 > 117/100$, multiples of $3$ ($9, 15$) satisfy $\beta_h \ge \beta_3 > 231/200$, and the remaining primes $5, 7, 11, 13$ are each directly certified above $57/50 = 1.14$. Together with $h \ge 16$ at $5667/5000 = 1.1334$, every individual $h \ge 5$ strictly exceeds $5667/5000$ (by compactness and attainment of $\beta_h$), and $\inf_{h \ge 5} \beta_h \ge 5667/5000 = 17/15 + 1/15000 > 17/15$.

### 2.2 Arithmetic primitives, transfers, and numerical bounds — Confirmed

- **Machin $\pi$ and Taylor cosine:** Checked $\text{PI} < 16\arctan(1/5) - 4\arctan(1/239) < \text{PI\_HI}$, $\text{PI\_HI}^2 < 10$, and $(8/5)^{24}/24! < 10^{-12}$. Folding reduces to $\alpha \in [0, \pi/2]$ with quantization error $< 1.0005 \cdot 10^{-12}$. In the integer floor recurrence $e_0 = 0$, $e_1 \le 1$, and for $k \ge 2$ the multiplier is $\le (8/5)^2/12 < 1/4$, giving $e_k < 4/3$ and $\sum_{k=1}^{11} e_k < 14.34$; total error $< 18\cdot 10^{-12} \ll \text{TRIG} = 100\cdot 10^{-12}$. Spot-checking 2,000 arguments confirmed max error $4.65\cdot 10^{-12}$.
- **`powers(x, q)` and `jensen`:** Both the dyadic repeated-`isqrt` + outward-rounded binary-exponentiation path and the general integer-powering bisection path preserve outward bracketing (with initial `hi = (2 + x//1)*P > x^q * P` valid for all $0 < q \le 1$). In `jensen`, $m = \lfloor R \rfloor \implies R < m+1 \le (\text{isqrt}(m)+1)^2$, so `1 + isqrt(max(0, rad//1))` strictly exceeds $\sqrt{\text{rad}}$.
- **Transfers (§4):**
  - Binary digits of $\sqrt 2, \varphi$ (with Ridout as **External input**): $\sqrt{2\beta_2} > \sqrt{2 \cdot 117/100} = \sqrt{117/50} \approx 1.529706$. Verified.
  - Unrestricted nonnegative additive $h$-bases: atoms of weight $(h!N)^{-1/h}$ at $(a + \frac{1}{2h})/N$ for $a \in A \cap [0, n]$, $N = n+1$, match `papers/candidate-q-additive-bases-v1/paper.tex` §5. Exact fractions verified: $\frac{1}{2\cdot 117/100} = \frac{50}{117}$, $\frac{1}{6\cdot 231/200} = \frac{100}{693}$, $\frac{1}{24\cdot 117/100} = \frac{25}{702}$, and $\frac{1}{h!\cdot 5667/5000} = \frac{5000}{5667\,h!} < \frac{15}{17\,h!}$.

### 2.3 Compact Lean certificates (`A7`, `A16`, `extended` 18-row) — Confirmed

Checked directly against `NormalityChecker/ClassicalDigitObstructions.lean` (`trigSmall`, `trigMesh`, `meshTest`, `quadratureWaveApprox`, `QuadraticRow`, `compactIndex`, `compactColumn_le_bound`, `atomic_approx_dominating_111`, `atomic_midpoint_dominating_111`):

1. **`lean_cos` vs Lean `trigMesh`:** Identical bit-for-bit across all $i \in \mathbb Z$ (Lean `Int.ediv` matches Python `//` for positive denominators; `trigSmall` depends only on $j^2$, so `trigSmall (j - 1024) = trigSmall |j - 1024|`).
2. **`lean_envelope` vs Lean `meshTest`:** $A = \lceil \text{highest}/P + \text{error} \rceil$ implies $\text{highest} \le (A - \text{error}) P$, and since `highest` is an integer, $\text{highest} \le \lfloor (A - \text{error}) P \rfloor = \text{trigRound}(A - \text{meshError})$. Independently verified on all 7 rows of **A7** and all 16 rows of **A16** across all $258 + 514 + 514 = 1{,}286$ mesh indices per row (`diff`, `res`, `negRes`).
3. **A7 (`1112129/1000000`, 7 rows, 125 terms, max 19/row):** Drop-in compatible with `QuadraticRow`, `compactIndex` ordering `[(0,), (2,), (3,), (1,0), (1,1), (1,2), (1,3)]`, cap frequencies $\subseteq \{8, 16, 24, 32, 40, 48\}$, sector frequencies $\subseteq \{8, 16\}$, $U, C \le 10^6$, $\sup(-V) \le 1.5\cdot 10^6$, `waveLipschitz` $\le 10^9$, auxiliary error inequality $2C + U + 1500000 \le 4(A+C+U)$, and `1/256` mesh. Fails at $B + 10^{-6}$ (min slack $-3413/10000$), confirming optimality on the millionth grid for its stored fields and 100-unit reserve.
4. **A16 (`1118609/1000000`, 16 rows, 286 terms, max 19/row):** Exact partition of $4^4 = 256$ quadrant prefixes through $F \in \{8, 16, 24, 32\}$, cap frequencies $\subseteq \{8,\dots,48\}$, same `1/256` mesh and error coefficient 4. Fails at $B + 10^{-6}$ (min slack $-17839/20000$). Item 2 of "Lean changes required by MJ-1" accurately states the needed depth-4 quadrant selector and sector-membership/integral-zero proofs.
5. **Extended 18-row (`229/200`, `1/512` mesh, $H=1$, 501 terms, max 33/row):** Contains 18 distinct boxes on 3 modes (including 3 wrapped boxes such as `[[4,8]]` and half-widths `4, 8`), 134 Jensen terms (`kind=6`), 25 even lower projections (`kind=8`, $F \in \{56, 64, 72, 80\}$), 11 half-planes (`kind=5`), and caps up to $F = 80$. The approximate-domination signed-$\rho$ argument for `G(t)` and the clamped residual test `max(0,b) - a[0] - V(clamp(t))` is completely sound (including Lipschitz constant $|g_f(t) - g_f(u)| \le (\pi F/4)|t-u| < F|t-u|$ where $d'$ cancels, sup norm $\le 2(1+d')/d'$, and signed $\delta \in [-\epsilon, d]$). Items 3–5 of "Lean changes required by MJ-1" accurately inventory every required Lean extension and rightly note that no **Kernel-verified** label applies until formalized and checked by Lean + `leanchecker`.

---

## 3. Verification Replay Receipt

Host: Windows 11 AMD64, Python 3.13.13. All runs executed from the repository root (`C:\Users\chaos\MathematicsResearch`).

### 3.1 Official verifier replay & hashes

| Command | Exit | Wall time | Stdout bytes | LF / CR | Stderr bytes | Match |
|---|---:|---:|---:|---:|---:|---|
| `python -I -B scripts/phase54_w2_ex_q_astra.py` | 0 | 26.88 s | 1,305 | 14 / 0 | 0 | Exact |
| `python -I -B -O scripts/phase54_w2_ex_q_astra.py` | 0 | 26.89 s | 1,305 | 14 / 0 | 0 | Byte-identical |
| `python -I -B scripts/phase54_w2_ex_q_astra.py --lean` | 0 | 0.35 s | 6,585 | 25 / 0 | 0 | Exact |

Verified SHA-256 digests (all exact matches with §6 of `w2-ex-q-conv-astra.md`):
- Verifier (`scripts/phase54_w2_ex_q_astra.py`): `d7648ac5598dfaef82cb72d28167a75b45aceb244c049b8e47f236560751ed35`
- Manifest (`notes/phase54/manifests/q-jensen-shell-hail-spec.json`): `4d2321d8225e9caa1de2f16379d9c0dd1365c557328c522a3d174e737ae90ff6`
- Normal & `-O` stdout: `a90243cc119769752fe704a0f29427fa2e333307bdc45e1a57b39b010660a3ea`
- Empty stderr: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- `--lean` stdout: `c4d8ecfa8aba797c4feb75eed5b113cee54b338ad161dfe8ed88589be601fa0d`
- Reference scripts (LF-normalized): `phase54_w1_q_sol.py` = `8426bb69a2fb483481a89ba6c534ce6fb09b73c01744a5a074265e279a274c9c`; `phase52_w2_ex_q_sol.py` = `678a3909a421fbeaf5421481ff74744437e0e241d7cfff1dffa43eb74002a45b`.

### 3.2 Independent AST audit

Independent `ast.walk` on `scripts/phase54_w2_ex_q_astra.py` confirmed:
- Zero `ast.Div`, zero `ast.Assert`, zero `float`/`complex` constants, zero non-literal or negative `**` exponents, zero forbidden names (`float`, `complex`, `eval`, `exec`, `compile`, `round`, `__debug__`).
- Imports strictly limited to `ast`, `json`, `sys`, `fractions.Fraction`, `functools.cache`, `hashlib.sha256`, `math.{factorial, isqrt}`, `pathlib.Path`.
- `pow` invoked solely inside `ipow`, which enforces `type(exponent) is int and exponent >= 0`.

### 3.3 Independent cover & float64 cross-check (no shared code with verifier)

Pairwise disjointness + rectangular volume sums passed with `overlaps = 0` and exact `64^depth` volume on all 10 sector-covered families (`quadratic`, `fixed h=3,4,5,7,11,13`, `extended`, `lean7`, `lean16`). Independent float64 re-evaluation of Equations (1)–(2) (4096 samples/unit for quadratic/extended, 2048 for higher orders and uniform across endpoints + midpoint of each cell):

| Family | Rows / cells | Depth | Exact worst ($\times 10^{-6}$, idx) | Float64 worst ($\times 10^{-6}$, idx) | $\min(\text{exact} - \text{float})$ | Violations |
|---|---:|---:|---:|---:|---:|---:|
| `quadratic` ($B=117/100$, $H=16$) | 406 | 7 | `-631.5` (341) | `-995.6` (341) | `+32.81` u | 0 |
| `fixed h=3` ($B=231/200$) | 64 | 4 | `-2883.6` (38) | `-2978.6` (38) | `+26.62` u | 0 |
| `fixed h=4` ($B=287/250$) | 15 | 2 | `-5885.6` (6) | `-5973.0` (6) | `+37.41` u | 0 |
| `fixed h=5` ($B=57/50$) | 8 | 1 | `-33992.1` (2) | `-34043.6` (2) | `+36.99` u | 0 |
| `fixed h=7` ($B=57/50$) | 8 | 1 | `-50346.4` (2) | `-50387.4` (2) | `+29.93` u | 0 |
| `fixed h=11` ($B=57/50$) | 8 | 1 | `-5270.2` (2) | `-5305.0` (2) | `+32.34` u | 0 |
| `fixed h=13` ($B=57/50$) | 8 | 1 | `-6573.4` (2) | `-6607.7` (2) | `+33.87` u | 0 |
| `uniform h>=16` ($B=5667/5000$) | 512 | 0 | `-88.6` ($j=1023$) | `-234.3` | `+145.63` u | 0 |
| `extended` ($B=229/200$, exact) | 18 | 3 | `-599.0` (2) | `-1278.7` (2) | `+228.89` u | 0 |
| `extended` ($B=229/200$, approx $\epsilon=10^{-6}$) | 18 | 3 | `-596.1` (2) | `-1275.8` (2) | `+228.89` u | 0 |

Additional manifest checks passed:
- Top-12 worst quadratic leaves in `handoff.w2_at_d_17_100.worst_first_micro_index_sector` match recomputed rankings identically.
- Full-cover quadratic ablations: $H=1$ yields exactly 2 nonnegative rows (`(136, +191)` and `(161, +465)`); $H=8$ yields 0 nonnegative rows with worst ceiling `-624` at row 341.
- `handoff.next_experiment` is complete, portable, clearly labeled `proposed, unexecuted`, and has explicit `trial_d`, `H`, meshes, `max_LPs_per_stage`, `resume_key`, and `pass` criteria.

---

## 4. Evidence-Label Audit

| Claim | Label in note | Reviewer assessment |
|---|---|---|
| $\beta_2 > 117/100$, $\beta_3 > 231/200$, $\beta_4 > 117/100$, $\inf_{h \ge 5}\beta_h \ge 5667/5000 > 17/15$ | Paper proof + Finite certificate | Correct |
| Kernel-verified benchmark remains $111/100$; no Lean-supported paper proof claim for new bounds | Kernel-verified / explicit disclaimer | Correct |
| $\liminf C_e(N;x)/\sqrt N \ge \sqrt{2\beta_2} > \sqrt{117/50}$ ($x \in \{\sqrt 2, \varphi\}$) | Paper proof with External input (Ridout) | Add "with Finite certificate" for $\sqrt{117/50}$ (MN-1) |
| $\limsup n_h(k)/k^h \le 1/(h!\beta_h)$ and $50/117, 100/693, 25/702, 5000/(5667\,h!)$ | Paper proof | Add "with Finite certificate" for numerical thresholds (MN-1) |
| A7 (`1112129/1000000`), A16 (`1118609/1000000`), extended 18-row (`229/200`) atomic implication | Finite certificate + Conditional paper proof | Correct; MJ-1 Lean changes accurately documented |
| Next Hail search targets (`7/40`, `9/50`) and optimality of Abel | Open | Correct |

No benchmark status changes are authorized by this lane or this review.
