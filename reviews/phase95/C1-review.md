# Phase 95 Package C1 — Independent Adversarial Proof & Code Review

- **Target package:** `notes/phase95/Hidden/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Base commit SHA:** `b9f4480b5f2129f2549e6cfe99e0530cdf9c67e5`
- **Review branch:** `t3/phase95-c1-hidden-review`
- **Review type:** Fresh independent cross-family adversarial proof and code review (authoring family: Codex; reviewing family: Gemini)
- **Verdict:** **ACCEPT WITH MINOR NOTES**
- **Findings count:** **0 Blocker · 0 Major · 2 Minor**
- **Typicality 1.0 editorial verdict:** **GF-676 is unaffected** (no mathematical, analytic, or algorithmic flaw found in `notes/phase94/Typicality/README.md` or `Selection.md`). The **proposed manuscript-ready corollary insertion for Typicality 1.0 is APPROVED** as an optional corollary immediately following the finite-union box theorem (with one optional minor phrasing polish noted below).

> **Evidence & review disclaimer.** Finite computations and replay scripts certify only their stated finite algebraic and combinatorial inputs; they do not certify infinite limits, effective onsets, or existence of the selected transcendental real. Cross-model automated review is not independent human peer review.

---

## 1. Executive Summary

Package C1 (`notes/phase95/Hidden/`) derives a clean finite classification corollary from Phase 94's finite-union box theorem (`GF-676`): for any finite set $V \subset \mathbb{Z}\setminus\{0\}$ and any downward-closed family $\mathcal{K} \subseteq \mathcal{P}(V)$ containing $\varnothing$ and all singletons, every nonempty open rational interval contains a single computable transcendental $x$ such that every nonempty tuple $z_S = (x^k)_{k \in S}$ attains all four exact box discrepancy rates $I(\epsilon)$ when $S \in \mathcal{K}$, and fails joint normality in base three (hence cannot satisfy the full rate law) when $S \notin \mathcal{K}$. Conversely, among inputs attaining the full scalar law on every singleton $x^k$ ($k \in V$), the passing families are precisely these downward-closed families.

Every mathematical step in C1 and every analytic/algorithmic step in `GF-676` survived adversarial falsification attempts. The standalone integer verifier `notes/phase95/Hidden/verify.py` uses zero floats, complex numbers, divisions, or `assert` statements; replays byte-identically to `expected.txt` (`440` B, SHA-256 `53b7aec8f7bc1f8be89e408923bfbc2f4bd15053e8b7d62187f034a4ae3f4eb2`) with empty `stderr` under both `python -I -B` and `python -I -B -O`; matches an independent exact combinatorial and rational-RREF audit across all `127` labeled families for $|V| \le 4$ (`1, 1, 2, 9, 114`); and cleanly rejects all tested corruptions and invalid inputs.

---

## 2. Adversarial Mathematical Verification of Package C1

### 2.1 Non-affineness of $f_T(t) = \sum_{k \in T} t^k$ (`notes/phase95/Hidden/README.md`, lines 41–42)
- **Check:** Since $\varnothing \in \mathcal{K}$ and $\{k\} \in \mathcal{K}$ for every $k \in V$, every inclusion-minimal excluded subset $T \in \mathcal{A} = \min_\subseteq(\mathcal{P}(V) \setminus \mathcal{K})$ satisfies $|T| \ge 2$ and $T \subseteq V \subseteq \mathbb{Z}\setminus\{0\}$.
- **Falsification attempt (negative exponents, $1 \in T$, shifting to polynomials):** Suppose $\sum_{k \in T} t^k = a + bt$ in $\mathbb{Q}(t)$ for $a, b \in \mathbb{Q}$. Set $M = \max(0, -\min(T \cup \{0\}))$ and multiply through by $t^M \in \mathbb{Q}[t] \setminus \{0\}$ to obtain $\sum_{k \in T} t^{k+M} = a t^M + b t^{M+1}$ in $\mathbb{Q}[t]$. Since $0 \notin T$, the $t^M$ coefficient forces $a = 0$. Since $|T| \ge 2$ and exponents in $T$ are distinct, at most one element of $T$ can equal $1$, so there exists $k^* \in T \setminus \{0, 1\}$. Then $k^* + M \notin \{M, M+1\}$ has coefficient $1$ on the left and $0$ on the right—contradiction.
- **Empty antichain ($\mathcal{K} = \mathcal{P}(V)$, including $V = \varnothing$ and all-negative $V$):** Setting $m = 1 + \max(\{1\} \cup V)$ guarantees $m \ge 2$ (hence $t^m$ is non-affine) and $m > k$ for all $k \in V$ (hence $m \notin V$). When $V = \varnothing$, $m = 2$ and $f(t) = t^2$ is valid and non-affine.
- **Status:** Verified; no gaps.

### 2.2 Pole avoidance and domain compatibility with `GF-676` (`README.md`, lines 62–64)
- **Check:** For every $f_T(t) = \sum_{k \in T} t^k$ (and $t^m$ when $\mathcal{A} = \varnothing$), the only possible finite pole is $t = 0$. Because each listed $f$ is non-affine, both $f'$ and $f''$ are nonzero rational functions over $\mathbb{Q}$, so the union of $\{0\}$ with all zeros of $f'$ and $f''$ across the finite list is a finite set of real algebraic numbers.
- **Effective subinterval selection:** Inside any nonempty rational open interval (including intervals containing $0$, such as $(-1, 1)$), rational subdivision with interval arithmetic effectively locates a nonempty rational open subinterval whose closure lies inside the target interval and avoids $0$ and all zeros of $f_T', f_T''$.
- **Exact match with `GF-676` §8:** `notes/phase94/Typicality/Selection.md` §8 accepts any nonempty finite list $f_1, \ldots, f_s$ ($s \ge 1$) of non-affine rational functions over $\mathbb{Q}$ and any nonempty rational open interval, and selects a compact rational subinterval $J$ where each $f_i$ is pole-free with $|f_i'|, |f_i''|$ bounded away from zero. Shrinking the input interval upfront to avoid $0$ is strictly compatible with §8 and guarantees $0 \notin J$ even when $V$ contains negative exponents while all listed $f_T$ have positive exponents (e.g., $V = \{-1, 1, 2, 3\}$, $f_T(t) = t + t^2 + t^3$ where $f_T'(0) = 1 \ne 0, f_T''(0) = 2 \ne 0$). Moreover, §8 localizes per finite tuple $\mathbf{R}$ on pole-free subintervals $J' \subset \mathrm{int}(J)$, and transcendence of $x$ excludes every algebraic pole independently.
- **Status:** Verified; no gaps.

### 2.3 Laurent-coefficient uniqueness equivalence and `H` interface (`README.md`, lines 43–60)
- **Check:** Let $T \subseteq \mathbb{Z}\setminus\{0\}$ be finite and nonempty, and $S \subseteq \mathbb{Z}\setminus\{0\}$ be finite. Clearing negative powers via $t^M$ reduces $\sum_{k \in S} q_k t^k = a + c \sum_{k \in T} t^k$ in $\mathbb{Q}(t)$ to termwise equality in $\mathbb{Z}$-indexed coordinates (with $q_k = 0$ for $k \notin S$):
  1. At exponent $0$: $0 \notin S \cup T \implies a = 0$.
  2. If $c = 0$: then $q_k = 0$ for all $k \in S$, contradicting "not all zero". Hence $c \ne 0$.
  3. At each $k \in T$: $q_k = c \ne 0$, forcing $k \in S$. Thus $T \subseteq S$.
  4. Conversely, if $T \subseteq S$, setting $q_k = 1_T(k)$, $a = 0$, $c = 1$ gives a nonzero witness (since $T \ne \varnothing$).
  5. At $S = \varnothing$: no nonzero $(q_k)_{k \in \varnothing}$ exists, and $T \subseteq \varnothing$ is false since $T \ne \varnothing$; equivalence holds.
- **Eligibility equivalence:** In `GF-676`, a nonempty tuple $(t^k)_{k \in S}$ is ineligible iff some nonzero integer vector $(h_k)_{k \in S}$ and some listed map $f$ satisfy $\sum_{k \in S} h_k t^k \in E_f = \mathbb{Q} + \mathbb{Q} f$. Clearing denominators makes integer and rational combinations equivalent. Testing each $E_f$ individually (union, not joint linear span) makes $(t^k)_{k \in S}$ ineligible iff $\exists T \in \mathcal{A}$ with $T \subseteq S$, iff $S \notin \mathcal{K}$ (for $\mathcal{A} \ne \varnothing$). When $\mathcal{A} = \varnothing$, $T = \{m\}$ with $m \notin V$ satisfies $\{m\} \not\subseteq S$ for every $S \subseteq V$, so all nonempty $S \subseteq V$ are eligible.
- **All-allowed vs. overlapping exclusions control:** On $V = \{-2, -1, 1, 2, 3\}$ with $\mathcal{A} = \{\{-2, 1\}, \{-2, -1, 2\}, \{-1, 1, 3\}\}$, the allowed set $S = \{-1, 1, 2\}$ contains no $T \in \mathcal{A}$, yet $f_{\{-2,-1,2\}} - f_{\{-2,1\}} = t^{-1} - t + t^2$ lies in $\mathrm{span}_{\mathbb{Q}}(t^k : k \in S)$ (independently confirmed: joint-span column matrix has rank $6 < 7$). This cleanly demonstrates why `GF-676`'s union criterion is indispensable and cannot be replaced by the joint span.
- **Interface for H (`README.md`, lines 51–57):** Requiring $a, c \in \mathbb{Z}$ and nonzero finitely supported $w : \mathbb{Z} \to \mathbb{Z}$ with $\mathrm{supp}(w) \subseteq S$ and $w = a e_0 + c v_T$ is exact: evaluating at $0$ gives $a = 0$, evaluating at any $k \in T$ gives $c = w(k) \in \mathbb{Z}$, and clearing a common denominator recovers the integer witness from any rational witness.
- **Status:** Verified; no gaps.

### 2.4 Failure projection, converse downward closure, and degenerate cases (`README.md`, lines 35–37, 66–82)
- **Lower bound on $I(\epsilon)$:** For $0 < p, u < 1$, $D(p\|p) = \partial_u D(p\|p) = 0$ and $\partial_u^2 D(u\|p) = \frac{1}{u(1-u)} \ge 4$, so Taylor's theorem gives $D(p+\epsilon\|p) \ge 2\epsilon^2$, hence $I(\epsilon) \ge 2\epsilon^2 > 0$. Consequently the full box rate law forces $\mathcal{R}(N, \epsilon) \to \infty$ for every fixed $\epsilon \in (0, 1)$, hence eventual passage of every fixed base $b \ge 2$ at every tolerance, hence joint normality in every base.
- **Failure of excluded $S$ in base 3:** For $S \notin \mathcal{K}$, pick $T \in \mathcal{A}$ with $T \subseteq S$. Because $x$ is transcendental, neither $x^k$ ($k \in S$) nor $f_T(x)$ is rational, eliminating radix-endpoint ambiguity. The continuous torus homomorphism $\pi_T((u_k)_{k \in S}) = \sum_{k \in T} u_k \pmod 1$ maps $\{3^i z_S\}$ to $\{3^i f_T(x)\}$ and pushes Haar measure on $(\mathbb{R}/\mathbb{Z})^{|S|}$ to Haar measure on $\mathbb{R}/\mathbb{Z}$ (Fubini + translation invariance on one summand $k_0 \in T$). Joint normality of $z_S$ in base 3 would push forward via continuous periodic tests to base-3 normality of $f_T(x)$, contradicting `GF-676`.
- **Converse downward closure:** For any real $x$ attaining the full scalar law on every $x^k$ ($k \in V$), and any nonempty $U \subseteq S \subseteq V$ with $j \in U$, extending any axis-parallel box $B_U$ (or anchored box $B_U$) by $[0,1)^{|S \setminus U|}$ preserves volume, preserves anchoring at $0$, and preserves membership of $\{b^i z_S\}$. Thus $D_N(z_{\{j\}}, b) \le D_N(z_U, b) \le D_N(z_S, b)$ (and identically for $D_N^\star$), giving $\mathcal{R}_S \le \mathcal{R}_U \le \mathcal{R}_{\{j\}}$ for both instantaneous and persistent ranges. Squeezing $\frac{1}{N}\log\mathcal{R}_U$ between the lower limit of $\mathcal{R}_S$ and the upper limit of $\mathcal{R}_{\{j\}}$ forces $\lim_{N\to\infty} \frac{1}{N}\log\mathcal{R}_U(N, \epsilon) = I(\epsilon)$. The scalar upper bound on singletons is genuinely required to rule out $\limsup \frac{1}{N}\log\mathcal{R}_U > I(\epsilon)$.
- **Empty tuple, duplicates, and exponent $0$:** Empty tuple is explicitly a convention with no dimension-0 rate claim; repeated exponents give a zero difference projection (missing $[0,1/2)\times[1/2,1)$ in every base); exponent $0$ gives $x^0 = 1$, hence $\{b^i x^0\} = 0$ identically (missing $[1/2,1)$ in every base).
- **Status:** Verified; no gaps.

---

## 3. Independent Audit of `GF-676` (`notes/phase94/Typicality/`)

To verify that no hidden flaw exists in `GF-676` itself, every step of `notes/phase94/Typicality/README.md` and `notes/phase94/Typicality/Selection.md` (§§1–8) was independently audited:

1. **Grid approximation & Fejér smoothing (`Selection.md` §§1–2):** Enlarging boxes or shrinking and complementing on the $1/g$ grid incurs volume error at most $2D/g$; removing $s = \lfloor \delta N \rfloor$ initial samples loses at most $s/N \le \delta$ empirical mass. For the closed $a$-neighborhood $G^{(a)}$ in the $\ell_\infty$ torus metric, added volume is at most $2Da \le 4Da$ for both grid boxes and their complements; the $D$-fold order-$M$ Fejér kernel misses at most $D/(4Ma^2) < \gamma/2$ mass outside the $a$-ball, yielding $0 \le 1_G \le U_G \le 2$ and $\int U_G \le p + \gamma$. In $L_N$, the lowest-digit argument rules out zero-frequency rows for $b_0 > K + 1$, while the highest-digit decomposition $\xi = b^j(h_j + v)$ with $\|v\|_\infty \le K/(b_0 - 1) \le \kappa$ matches local decay hypothesis (1) and yields (2).
2. **Small bases & square-length interpolation (`Selection.md` §3):** Off-diagonal terms $(b^l - b^i)h$ satisfy $t = b^l - b^i \ge 2^{l-1}$, $v = 0$, yielding $\int |S_n|^2\,d\nu \le B_0/n$ and $\int Z_j\,d\nu \le C_0/j^2$. Since $d < \epsilon - 2D/g$, non-admissible grid sets ($p = 0, 1$, or $p + d \ge 1$) cannot witness excess $> \epsilon - 2D/g$, and interpolation across $j^2 \le N < (j+1)^2$ shifts empirical mass by at most $2(2j+1)/j^2$.
3. **One-coordinate upper test (`Selection.md` §4):** Every point $x \notin [0, p)$ on $\mathbb{R}/\mathbb{Z}$ has circle distance at least $u$ from $[u, p-u]$ (including wrap-around past $0$ since $1 - x + u > u$), so $\psi \le \zeta$ off $[0, p)$. The Fourier $\ell_1$-norm of $W$ on $\mathbb{T}^m$ is bounded by $(2K_+ + 1)^m = C_+^m$ directly from $0 \le W \le 1$. In near-pair counting, $H \ge 2(2K_+ + 1)$ gives $\frac{K_+}{H-1} + \frac{1}{H} \le \frac{2K_+ + 1}{H} = \lambda \le 1/2$, ruling out equal leading signs, bounding $|\log(U/V)| \le 4\lambda$, confining $c \in [H, 2H)$ to width $\le 16H\lambda$ for fixed $(b, i, j, u_1, u_2)$, and giving at most $QN^2$ near partners per $b$ (diagonal included). Near-pair integrals are bounded by $2\mu + E$, yielding (4).
4. **Tail bounds & rounding (`Selection.md` §5):** For every real $x \ge 1$, $\lfloor x \rfloor \ge x/2$ holds unconditionally (including $1 \le x < 2$ where $\lfloor x \rfloor = 1 \ge x/2$), and $2\lceil R^N \rceil < 4 R^N$, so the rounding errors in normalized logarithms are at most $(\log 2)/N$ below and $(\log 4)/N$ above; with $L > 4/\eta$ and $N \ge L^2$, total error from $I(\epsilon)$ is strictly below $\eta$.
5. **Effective selection & several maps (`Selection.md` §§6–8):**
   - Stationary-phase / integration-by-parts estimates for $w_j - w_{j-1}$ hold uniformly across perturbed directions $S = (h+v)\cdot\mathbf{R}$ ($\|v\|_\infty \le \kappa$) and for the initial requirement $(x, 1)$ on $J$: boundary terms are retained, $\mathrm{Var}(1/\phi') \le 1/h$ by monotonicity of $\phi'$, giving $C_j L^{-2}$ from harmonics and $C_j L^{10}/|t|$ from differentiating $p_L(L^8 f)$ ($L^2 \cdot L^8 = L^{10}$). Splitting at $|t| = L^{16}$ yields $C_j/L$ on both regimes after multiplying by $\max(1, |t|)^{1/16}$.
   - Total potential integral $\int \Phi\,d\lambda \le \frac{1}{4} + \frac{1}{4} \cdot \frac{\pi^2}{6} < \frac{3}{4} < 1$, with tail bound $3\cdot 2^{-I_0-2} + 1/(4J_0)$ verified.
   - Algebraic-avoidance tents $V_i$ of height $4$ exclude both rational endpoints of $J$ and all algebraic defect points, guaranteeing $x^*$ lies in the interior of the plateau ($\chi(x^*) = 1 > 1/2$) of some enumerated $J'$, where any unweighted test $\ge 1$ would force $F_{il}(x^*) > 2^{i+4} > 2^{i+3}$, contradiction.
   - Support rows have integral $0$ against $\lambda$, and repetition across all $l \ge 1$ with $\Phi(x^*) \le 2$ forces $\mathrm{dist}(L^8 f(x^*), \mathbb{Z} + [1/(4L), 3/(4L)]) = 0$, giving $d_j$ consecutive ternary zeros at places $8d_j + 1 \ldots 9d_j$ of $\{f(x^*)\}$ regardless of the sign of $f(x^*)$.
   - For nonconstant rational affine images, `GF-665` C1 transfers base-3 nonnormality in both directions without falsely claiming an omitted digit.

**Result:** No hidden flaw found in `GF-676`.

---

## 4. Independent Replay & Code Audit of `notes/phase95/Hidden/verify.py`

### 4.1 Static & AST Audit
Audited `notes/phase95/Hidden/verify.py` (`5,286` bytes, `0` CR bytes, SHA-256 `15cfb477f140e899401a47ba676a9ff0fc07409ad6484e0d7b43b1dfa777bbd0`) via Python `ast`:
- **`assert` statements:** `0` (all runtime checks use `check(...)` raising `ValueError`, active under `-O`).
- **`float` / `complex` literals:** `0`.
- **True-division (`/`) operators:** `0`.
- **Imports:** `itertools.combinations`, `pathlib.Path`, `sys` (standard library only, deterministic, no network/randomness).
- **Exact rank logic:** `integer_rank` performs division-free Gaussian elimination over $\mathbb{Z}$ via $a \cdot r_i - b \cdot r_{\text{rank}}$ with $a \ne 0$, preserving $\mathbb{Q}$-rank exactly. In `dependent(face, support)`, columns $0$ (`1`) and $1$ (`f_T`) are always linearly independent because $T$ is nonempty and $0 \notin T$; thus `integer_rank(rows) < len(face) + 2` is strictly equivalent to existence of a nonzero rational linear combination of $(t^j)_{j \in S}$ in $\mathbb{Q} + \mathbb{Q} f_T$.

### 4.2 Isolated Scratch Replays & Corruption Controls
Replayed in fresh isolated scratch directories outside the repository (Python `3.13.13`) containing only copies of `verify.py` and `expected.txt`:

| Test | Command / Mutation | Exit | `stdout` bytes | `stderr` | SHA-256 / Result |
| --- | --- | ---: | ---: | --- | --- |
| Reference file | `notes/phase95/Hidden/expected.txt` (`0` CR bytes) | — | 440 | — | `53b7aec8f7bc1f8be89e408923bfbc2f4bd15053e8b7d62187f034a4ae3f4eb2` |
| Isolated replay 1 | `python -I -B verify.py --check expected.txt` | `0` | 440 | empty (`0` B) | `53b7aec8f7bc1f8be89e408923bfbc2f4bd15053e8b7d62187f034a4ae3f4eb2` (byte-identical) |
| Isolated replay 2 | `python -I -B -O verify.py --check expected.txt` | `0` | 440 | empty (`0` B) | `53b7aec8f7bc1f8be89e408923bfbc2f4bd15053e8b7d62187f034a4ae3f4eb2` (byte-identical) |
| Corrupt 1 (mismatch) | `python -I -B verify.py --check verify.py` | `1` | 0 | `transcript mismatch` | Rejected as required |
| Corrupt 2 (1-byte flip) | Flip byte 0 of `expected.txt` (`n` -> `m`) | `1` | 0 | `transcript mismatch` | Rejected |
| Corrupt 3 (bad CLI) | `python -I -B verify.py --bad` | `1` | 0 | `usage: verify.py [--check expected.txt]` | Rejected |
| Corrupt 4 (count tamper) | Change `114` -> `113` in `verify.py` | `1` | 0 | `ValueError: wrong family count at n=4` | Rejected |
| Corrupt 5 (affine map) | Fallback empty-$\mathcal{A}$ map changed to `{1}` | `1` | 0 | `ValueError: affine exclusion` | Rejected |
| Corrupt 6 (predicate bug) | Change `t <= s` to `t < s` in `audit` | `1` | 0 | `ValueError: rank disagreement for S=frozenset({1, -2}), T=frozenset({1, -2})` | Rejected |

### 4.3 Independent Combinatorial & Rational-RREF Cross-Check
An independent Python script (separate backtracking enumeration of antichains of subsets of size $\ge 2$, plus exact `fractions.Fraction` RREF) confirmed:
- Labeled downward-closed families containing $\varnothing$ and all singletons for $n = 0, 1, 2, 3, 4$: **`1, 1, 2, 9, 114`** (total **`127`**), satisfying the Dedekind-number identity $M(n) = 1 + \sum_{k=0}^n \binom{n}{k} c(n-k)$:
  - $n=0$: $1 + 1 = 2 = M(0)$
  - $n=1$: $1 + 1 + 1 = 3 = M(1)$
  - $n=2$: $1 + 2 + 2 + 1 = 6 = M(2)$
  - $n=3$: $1 + 9 + 6 + 3 + 1 = 20 = M(3)$
  - $n=4$: $1 + 114 + 36 + 12 + 4 + 1 = 168 = M(4)$
- Total rank evaluations per $n$ ($\sum_{\mathcal{A}} \max(1, |\mathcal{A}|) \cdot 2^n$): **`1, 2, 8, 112, 5120`**, matching `expected.txt` verbatim.
- On the 5-exponent overlap example $V = \{-2, -1, 1, 2, 3\}$, independent `Fraction` RREF verified `allowed = 20`, `excluded = 12` (also matching inclusion-exclusion: $8 + 4 + 4 - (2 + 2 + 1) + 1 = 12$), `ranks = 96`, and verified that $S = \{-1, 1, 2\}$ is eligible under the union criterion while linearly dependent in the joint span (rank $6 < 7$).

---

## 5. Findings Ledger

- **Blockers:** `0`
- **Majors:** `0`
- **Minors:** `2`

| ID | Severity | Location | Finding | Recommended Resolution (Optional) |
| --- | --- | --- | --- | --- |
| C1-m1 | Minor | `notes/phase95/Hidden/README.md` (lines 96–101) | In the proposed Typicality 1.0 Corollary proof, the empty-exclusion case ("If there are no exclusions, prescribe a monomial of degree at least two outside $V$") is placed after the Laurent-coefficient equivalence sentence for $T$, and the converse necessity (under the full scalar law on every power in $V$) is omitted from the Corollary statement. Both are mathematically sound as written. | Optionally introduce the empty-exclusion fallback $T = \{m\}$ ($m \ge 2, m \notin V$) immediately before the Laurent-coefficient comparison so one equivalence sentence visibly covers both cases, and optionally add a brief sentence noting the converse necessity. |
| C1-m2 | Minor | `notes/phase95/Hidden/README.md` (line 3); `notes/phase95/Hidden/verify.py` (lines 26, 123–129) | The lead sentence in `README.md` says "even up to nonzero rational scaling and rational translation" whereas $E_f = \mathbb{Q} + \mathbb{Q}f$ also includes zero scaling (handled explicitly in the proof at lines 43–49). In `verify.py`, the `"unknown exponent"` guard at line 26 is sound but not exercised among the six negative controls in `transcript()`. | Optionally drop the word "nonzero" in the lead prose for exact alignment with $E_f$, and optionally add an `"unknown exponent"` negative control if `verify.py` is ever revised. |

---

## 6. Typicality 1.0 Editorial Verdict

1. **Impact on `GF-676`:** **None.** The finite-union box theorem and effective selection proof in `notes/phase94/Typicality/README.md` and `notes/phase94/Typicality/Selection.md` are unaffected and require no correction.
2. **Proposed manuscript insertion (`notes/phase95/Hidden/README.md`, lines 96–101):** **APPROVED** for optional inclusion in Typicality 1.0 immediately after the finite-union box theorem.
   - **Scope & overlap:** Strictly a direct corollary of the finite-union box theorem; does not duplicate `GF-666` (which addressed qualitative joint normality for $t^2 - t$) or claim standalone theorem status beyond `GF-676`.
   - **Dependencies & accuracy:** Depends solely on the immediately preceding finite-union box theorem, Laurent-coefficient uniqueness, and the integer-sum projection argument; all hypotheses (distinct nonzero exponents, downward closure containing $\varnothing$ and singletons, subinterval avoiding $0$, non-affine fallback when $\mathcal{A} = \varnothing$) are accurately matched.
   - **Editorial guidance:** Typicality 1.0 may be released with or without this insertion; if inserted, the optional ordering polish in `C1-m1` may be applied without altering the proof.
