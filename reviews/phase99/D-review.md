# Phase 99 Wave 3 Track D · Independent Adversarial & Verifier Review

**Verdict: ACCEPT WITH MINOR NOTES · 0 Blocker · 0 Major · 3 Minor**

- **Reviewed base commit:** `43ef0894da19993a8e23f4beef4260ef5b87ec2a` (`Classify short quadratic trace autocorrelations`)
- **Reviewed artifact set:** `notes/phase99/TraceClassification/{README.md,verify.py,expected.txt,.gitattributes}`
- **Reference inputs inspected:** `docs/phase99-dispatch.md` (§D and §C), `reviews/phase99/D0-blind.md`, `reviews/phase99/C0-blind.md`, `reviews/phase99/C1-blind.md`, `notes/phase98/MixedTraces/README.md`, `notes/phase88/Radices/SharedFibre.md`
- **Evidence & review disclaimer:** Finite certificates and replay transcripts verify only their explicitly stated finite integer and rational inputs and do not prove asymptotic claims. This is an informed independent adversarial cross-model review; cross-model review is not independent human peer review. No fixed-base normality conclusions or benchmark status changes follow.

## Component Verdicts

| Component | Verdict | Decisive check |
|---|---|---|
| `D1-Classification` | ACCEPT WITH MINOR NOTES | Complete necessity and sufficiency for 1-, 2-, and 3-term contiguous autocorrelations (both first-lag-vanishing norm `-2` and surviving-first-lag cubic norm `-1` branches) plus honest `1:2` unequal-gap caveat; two minor exposition notes (`M1`, `M2`). |
| `Sqrt7-Control` | ACCEPT | Rigorous mod-7 primitive descent and 7-adic unit-coordinate proof of `(7,-1)_7 = (7,-2)_7 = -1`; accurate Hasse–Minkowski rational conic vs. integral unit distinction, variable-`D` cost non-uniformity, and zero benchmark changes. |
| `D2-Stretch-and-D0Audit` | ACCEPT WITH MINOR NOTES | Reciprocal four-term even-moment positivity (`4j` nonzero, formal zeros `<= floor(3N/4)`), independent Pell-matrix/exact-squaring replay of orders `2,4,6,8,12` and `N in {5,8,13,16,20}`, and both `D0-blind.md` corrections (Sidon counterexample + repair; linear-factor saddle missing `delta_phi` terms) are 100% sound; one minor citation note (`M3`). |
| `D3-FixedBase-Scope` | ACCEPT | Accurate quantifier/hypothesis comparison with `notes/phase88/Radices/SharedFibre.md`, zero benchmark modifications (`git show --stat` confined to `notes/phase99/TraceClassification/*`), and all dispatch §D pauses preserved. |
| `Verifier` | ACCEPT | Isolated `-I -B` and `-I -B -O` replays match `expected.txt` byte-for-byte with empty stderr (SHA-256 `4c3167edab238f9852ea833674b1243cab9e4f5d5d6f6f6466f1fdb0cb84acf8`); `--self-test` rejects all 6 built-in controls; 8 independent scratch mutations fail closed; AST shows zero floats, zero asserts, zero true-division, stdlib-only; 0 CR bytes in working tree and Git blobs; zero private/host paths. |

---

## 1. D1 · 1-, 2-, and 3-Term Autocorrelation Classification

**Target checked:** `notes/phase99/TraceClassification/README.md:3,9-61` and `notes/phase99/TraceClassification/verify.py:66-106`.

1. **Invariances and edge-case normalization (`README.md:9`):**
   - For $A(Y) = g(Y)\bar g(Y^{-1})$ over a real quadratic field $K$ with nontrivial conjugation $\sigma(e) = \bar e$ and norm $\nu(e) = e\bar e$:
     - Scaling $g \mapsto eg$ ($e \in K^\times$) multiplies $A$ by $\nu(e) \in \mathbb{Q}^\times$ and $[Y^0]A^k$ by $\nu(e)^k$, preserving all moment vanishing and allowing integer denominators to be cleared ($d \in \mathbb{Z}_{>0}$, $\nu(d) = d^2 > 0$).
     - Translation $g(Y) \mapsto Y^t g(Y)$ leaves $A(Y)$ unchanged.
     - Dilation/reversal $g(Y) \mapsto g(Y^r)$ ($r \in \mathbb{Z} \setminus \{0\}$) maps $A(Y) \mapsto A(Y^r)$, preserving $[Y^0]A^k$ for all $k \ge 0$ (including $r = -1$, where $A(Y^{-1}) = \overline{A(Y)}$ has identical rational constant terms).
   - Swapping the two real embeddings of $K$ replaces $A(Y)$ with $\overline{A(Y)} = A(Y^{-1})$, leaving all algebraic criteria in §1 embedding-independent.
   - Edge cases $a=0$, $b=0$, or $c=0$ in $g = a + bY + cY^2$ reduce directly to the 1-term or 2-term cases and are explicitly separated by the hypothesis $abc \ne 0$ (`README.md:21`).

2. **One-term and two-term classifications (`README.md:11-19`):**
   - *One term ($g = aY^r$, $a \ne 0$):* $A(Y) = \nu(a) \ne 0$, so $[Y^0]A^k = \nu(a)^k \ne 0$ for every $k \ge 0$. In the two-scale lift $P(X,Y) = Xg(Y) + X^{-1}\bar g(Y^{-1})$, only odd trace times vanish, giving a formal ceiling of $1/2$.
   - *Two terms ($g = aY^{r_1} + bY^{r_2}$, $ab \ne 0$, $\Delta = r_1 - r_2 \ne 0$):* $A(Y) = \nu(a) + \nu(b) + a\bar b Y^\Delta + \bar a b Y^{-\Delta}$. Necessity: vanishing of $[Y^0]A$ already forces $\nu(a/b) = -1$. Sufficiency: when $\nu(a/b) = -1$, only lags $\pm\Delta$ survive, so every odd power has zero constant term. Both C0 witnesses $(5+\sqrt{34})/3$ (`reviews/phase99/C0-blind.md:22`) and $(3+\sqrt{34})/5$ (`docs/phase99-dispatch.md:108`) have field norm $-1$. (See Minor finding `M2` regarding the phrasing "though C0 lifts..." at `README.md:19`.)

3. **Three contiguous terms (`README.md:21-57`):**
   - For $g = a + bY + cY^2$ ($abc \ne 0$), $A_0 = \nu(a) + \nu(b) + \nu(c)$, $\gamma = b\bar a + c\bar b$, $\beta = c\bar a \ne 0$, with negative lags $\bar\gamma, \bar\beta$.
   - *First-lag-vanishing ansatz ($A_0 = \gamma = 0$):* Dividing $\bar\gamma = a\bar b + b\bar c = 0$ by $\nu(b) \ne 0$ forces $a/b = -\overline{c/b}$, hence equal outer norms $\nu(a) = \nu(c)$, and $A_0 = 0$ becomes $\nu(b/a) = -2$. Conversely, given $\nu(t) = -2$, setting $h = -t/\bar t$ gives $\nu(h) = 1$, $h\bar t = -t$, and $A(Y) = \nu(a)(hY^2 + \bar h Y^{-2})$ for $g = a(1 + tY + hY^2)$, killing all odd moments and giving time-four central term $+12\nu(a)^2$ ($+12$ for $a=1$; realized in $\mathbb{Q}(\sqrt{3})$ by $t = 1+\sqrt{3}$, $h = 2+\sqrt{3}$). Both necessity and sufficiency are airtight.
   - *Surviving-first-lag branch ($A_0 = 0$, $\gamma \ne 0$):*
     - $[Y^0]A^3 = 3(\gamma^2\bar\beta + \bar\gamma^2\beta) = 3\nu(\beta)\mathrm{Tr}(\gamma^2/\beta)$ vanishes iff $\mathrm{Tr}(\gamma^2/\beta) = 0$.
     - Sufficiency for all odd moments: substituting $Y = W/\gamma$ yields $A(W/\gamma) = W + \nu(\gamma)W^{-1} + (\beta/\gamma^2)W^2 + \nu(\gamma)^2\overline{(\beta/\gamma^2)}W^{-2}$. The $W^{\pm 1}$ coefficients are rational and the $W^{\pm 2}$ coefficients lie in $\mathbb{Q}\sqrt{D}$ (trace zero). In any odd power $2j+1$, a zero exponent sum requires an even count of $\pm 1$ steps and therefore an odd count of $\pm 2$ steps, placing $[W^0]A(W/\gamma)^{2j+1}$ in $\mathbb{Q}\sqrt{D}$; conjugate reciprocity of $A$ places $[Y^0]A^{2j+1} \in \mathbb{Q}$, forcing it to be $0$. Verified independently through odd order $15$ on $g = 1 + Y + (-4+3\sqrt{2})Y^2$ in $\mathbb{Q}(\sqrt{2})$.
     - Necessity of rational norm $-1$: setting $p = a/b$, $q = c/b$, $w = q/\bar p$, $n = \nu(w)$, $T = w + \bar w$ gives $\nu(p)(1+n) = -1$ ($n \ne -1$) and $\gamma^2/\beta = \nu(b)(w + 2 + w^{-1})$, whose trace vanishes iff $T = -4n/(n+1)$, hence $(w-\bar w)^2 = T^2 - 4n = -4n(n-1)^2/(n+1)^2$. When $n = 1$, $w = -1$ gives $\gamma = 0$. When $n \ne 1$, $r := \frac{(n+1)(w-\bar w)}{2(n-1)}$ is a nonzero trace-zero element of $K$ satisfying $r^2 = -n > 0$ and $\bar r = -r$, so $\nu(1+r) = 1 - r^2 = 1 + n$ and $\nu(p(1+r)) = -1$. (See Minor finding `M1` on making $\bar r = -r$ / $\sqrt{-n} \notin \mathbb{Q}$ explicit at `README.md:49`.)
     - Converse from rational norm $-1$: for $K = \mathbb{Q}(\sqrt{D})$ ($D > 1$ squarefree) and $\nu(\epsilon) = -1$, $p = \epsilon/(1+\sqrt{D})$ and $w = (2D - (D+1)\sqrt{D})/(1-D)$ satisfy $n = \nu(w) = -D \ne 1$, $T = 4D/(1-D) = -4n/(1+n)$, $\nu(p)(1+n) = -1$, and $abc \ne 0$, $\gamma \ne 0$.
     - Scope distinction (`README.md:57`): explicitly distinguishes odd-moment cancellation of $A$ from an all-power density law for the lifted trace.

4. **Unequal gaps (`README.md:59-61`):**
   - For $g = a + bY^r + cY^s$ ($0 < r < s$, $s \ne 2r$, $abc \ne 0$), the positive lags $r, s-r, s$ are pairwise distinct, so each has a single nonzero coefficient ($b\bar a$, $c\bar b$, $c\bar a$) and cannot vanish.
   - When $A_0 = 0$ and neither adjacent gap is twice the other ($s \ne 3r$ and $2s \ne 3r$), the only zero-sum triples are permutations of $(r, s-r, -s)$ and its negative, yielding $[Y^0]A^3 = 12\nu(abc) \ne 0$.
   - When $s = 3r$, permutations of $(r, r, -2r)$ and $(-r, -r, 2r)$ add $3\mathrm{Tr}((b\bar a)^2 \overline{c\bar b})$ (and symmetrically for $2s = 3r$ by reversal), matching `verify.py:95-99` (`-24`, `-12`, `-36`). The text honestly caveats that the equally spaced classification makes no all-moment assertion for $1:2$ gap ratios.

---

## 2. `Sqrt7` Control & Rational Conic vs. Unit Equation

**Target checked:** `notes/phase99/TraceClassification/README.md:63-71` and `notes/phase99/TraceClassification/verify.py:109-120`.

- **Projective conic equivalence (`README.md:65`):** For $m \in \{1, 2\}$ and nonsquare $D$, a nonzero rational solution to $X^2 - DY^2 + mZ^2 = 0$ cannot have $Z = 0$ (since $D$ is nonsquare), so dividing by $Z$ produces $(X/Z) + (Y/Z)\sqrt{D} \in \mathbb{Q}(\sqrt{D})$ of norm $-m$, and conversely. By Hasse–Minkowski, solubility is equivalent to $(D, -m)_v = 1$ at every place $v$ of $\mathbb{Q}$.
- **Mod-7 descent and 7-adic proof (`README.md:67`):** Squares modulo $7$ are $\{0, 1, 2, 4\}$. Both $-1 \equiv 6 \pmod 7$ and $-2 \equiv 5 \pmod 7$ are quadratic non-residues modulo $7$. Hence $X^2 \equiv -mZ^2 \pmod 7$ forces $7 \mid X$ and $7 \mid Z$, and substituting back into $X^2 + mZ^2 = 7Y^2$ forces $7 \mid Y$, contradicting primitivity (and identically for a $7$-adic triple scaled to a unit coordinate, certifying $(7,-1)_7 = (7,-2)_7 = -1$). Independent Hilbert symbol check confirms $(7,-1)_7 = (-1/7) = -1$ and $(7,-2)_7 = (-2/7) = (-1)(+1) = -1$.
- **Rational conic vs. integral unit and varying-$D$ costs (`README.md:69-71`):** Accurately separates rational norm $-1$ (conic with arbitrary denominators, e.g. $\mathbb{Q}(\sqrt{34})$ with no norm-$-1$ unit) from integral norm $-1$ (unit) and integral norm $-2$ (non-unit, e.g. $1+\sqrt{3}$), and accurately notes that fixed-field bounds hardwire conic and unit witnesses without giving uniform complexity in varying $D$, while variable-$D$ decision/computation procedures remain effective.
- **Benchmark preservation:** Zero changes to `docs/benchmarks/*` or any registry/status file.

---

## 3. D2 · Bounded Non-Paired Stretch & `D0-blind.md` Audit

**Target checked:** `notes/phase99/TraceClassification/README.md:73-139`, `notes/phase99/TraceClassification/verify.py:123-223`, and `reviews/phase99/D0-blind.md`.

### 3.1 Reciprocal four-term obstruction and orbit checks

- **Even-moment positivity (`README.md:75-80`):** For $g = a + bY + bY^2 + aY^3$ ($ab \ne 0$), $g(Y^{-1}) = Y^{-3}g(Y)$ implies $A(Y) = Y^{-3}g(Y)\bar g(Y) = A(Y^{-1})$. Together with conjugate reciprocity $A(Y) = \overline{A(Y^{-1})}$, this forces $A \in \mathbb{Q}[Y, Y^{-1}]$ with $A_{-k} = A_k$ and $Y^3$ coefficient $\nu(a) \ne 0$. Hence for every $j \ge 1$, $[Y^0]A^{2j} = \sum_k ([Y^k]A^j)^2 > 0$. In the two-scale trace lift $P(X,Y) = Xg(Y) + X^{-1}\bar g(Y^{-1})$, $[X^0Y^0]P^{4j} = \binom{4j}{2j}[Y^0]A^{2j} > 0$ for every $j \ge 1$ (and $1$ at $j=0$), capping formal zeros on $0 \le i < N$ at $\lfloor 3N/4 \rfloor$.
- **Central-zero positive-lag slice (`README.md:82-92`):** For $g = a(1 + tY + tY^2 + Y^3)$ with $\nu(t) = -1$ and $T = t + \bar t$, direct expansion confirms $A(Y)/\nu(a) = (T-1)(Y+Y^{-1}) + T(Y^2+Y^{-2}) + (Y^3+Y^{-3})$. When $T > 1$, every coefficient is strictly positive and zero sums of lengths $2$ ($1-1$) and $3$ ($1+1-2$) generate zero sums of every length $s \ge 2$, leaving only $s=1$ vanishing. For $a=1$, $t = 1+\sqrt{2}$ ($T=2$, positive lags $(1,2,1)$), the trace lift has formal zeros $\{2\} \cup \{1,3,\dots\}$ ($\lfloor N/2 \rfloor + 1$ for $N \ge 3$). The rank-2 non-paired distinction from `BA-381` and `D0-blind.md` (four opposite pairs in two variables with unequal conjugate magnitudes $|t| \ne |\bar t|$) is sound.
- **Substitution, error bound, cost, and independent orbit replay (`README.md:94-115`):**
  - Specializing $X=Z, Y=Z^N$ avoids low-order aliasing for $0 \le i < N$ since $|j| \le i < N$ forces $j + N\ell = 0 \implies j = \ell = 0$.
  - With $u = 3 + 2\sqrt{2}$ ($\nu(u)=1$, $u > 2$), $k = \ell(128N \cdot 16^N)$, and $z = u^k$, all four traces in $b = P(z, z^N)$ exceed $2$, so $b \in \mathbb{Z}_{\ge 8}$. In the fixed embedding, $\|P\|_1 = 4 + 4\sqrt{2} < 16$ and $|x - \bar x| = 2\sqrt{2} < 4$, yielding $|\delta_i| \le |x-\bar x|\|P\|_1^i/z < 4 \cdot 16^N / z < 1/(32N)$ for $1 \le i < N$ (see Minor finding `M3` on citing `GF-715 §E1` vs. `C0-blind.md §2` for the norm-$+1$ conjugate-coefficient subtraction). Output bit length is $O(N^2)$ and linear recurrence bit cost is $O(N^4)$.
  - Independent dense polynomial multiplication and Pell matrix-exponentiation + exact integer-squaring boundary tests (`2(32N b^i)^2 < (32N m + 1)^2` and `> (32N(m+1) - 1)^2`) reproduced all displayed moments of $A$ (`12, 428, 20460, 1104796, 3674146388`) and $P$ (`0, 72, 720, 29960, 18905040`) at orders `2,4,6,8,12`, and all five horizons `N = 5, 8, 13, 16, 20` (bit lengths `1221, 2734, 6409, 9471, 14272` and exact circular hit counts `3, 5, 7, 9, 11`, matching the formal zero sets).
  - Orbit-hit vs. formal-zero separation is explicitly maintained (`README.md:115`).

### 3.2 Audit of `reviews/phase99/D0-blind.md`

All entries in `README.md:117-139` were independently checked against `reviews/phase99/D0-blind.md`:

- **Sidon counterexample and repair (`README.md:131` vs. `D0-blind.md:234-236`) — 100% sound:**
  - Taking even frequency $\{10\}$ ($a_1 = 5$) and odd frequencies $\{1, 3\}$ ($b_1 = 3, b_2 = 4$) satisfies every literal hypothesis of `D0-blind.md` Theorem 4(1): both $\{10\}$ and $\{1, 3\}$ are $B_2$ (Sidon) sets (pairwise sums $\{20\}$ and $\{2, 4, 6\}$), there are no distinct even-frequency differences $m_j - m_{j'}$, no cross-sum $m_j + m_{j'} = n_l + n_{l'}$ ($20 \notin \{2,4,6\}$), and $[Z^0]P^2 = 2(5^2 - 3^2 - 4^2) = 0$.
  - Independent exact expansion gives $[Z^0]P^4 = -6636$, refuting D0's printed formula $-6(5^4 + 3^4 + 4^4) = -5772$ by exactly $-8 \cdot 3^3 \cdot 4 = -864$ from the signed resonance $1 + 1 + 1 - 3 = 0$.
  - Track D's repair — requiring that every signed zero sum of four frequencies (with repetitions allowed) is a union of two opposite pairs — simultaneously rules out $3$-against-$1$ resonances ($n_1 + n_1 + n_1 = n_2$), $4$-element $B_2$ signed resonances ($n_1 + n_2 + n_3 = n_4$), and cross-parity $m_j - m_{j'} = n_l + n_{l'}$ resonances also missed by D0's literal hypotheses, leaving only independent pairings and restoring $[Z^0]P^4 = 12(\sum a_j^2 - \sum b_l^2)^2 - 6(\sum a_j^4 + \sum b_l^4) = -6(\sum a_j^4 + \sum b_l^4) < 0$.
- **Linear-factor saddle correction (`README.md:133` vs. `D0-blind.md:256-264`) — 100% sound:**
  - Expanding $w(v) = A + i\delta_\phi - Q_\phi + O(3)$ and $z(\frac{\pi}{2}\mathbf{1} + u) = iB - \delta_\theta - iQ_\theta + O(3)$ gives $\mathrm{Re}(w\bar z) = -A\delta_\theta + B\delta_\phi + O(2)$, so $4(\mathrm{Re}(w\bar z))^2 = 4(-A\delta_\theta + B\delta_\phi)^2 + O(3)$ in $M_*^2 - |F|^2 = (A^2+B^2)^2 - (|w|^2+|z|^2)^2 + 4(\mathrm{Re}(w\bar z))^2$. `D0-blind.md:259` indeed dropped the $\delta_\phi$ cross and square terms.
  - Positive-definiteness survives: $a_0 \sum c_v v_v^2$ forces $v = \mathbf{0}$ (hence $\delta_\phi = 0$), $\sum_{u < u'} b_u b_{u'}(u_u - u_{u'})^2$ forces $u = \lambda\mathbf{1}$, and $4(-A\delta_\theta + B\delta_\phi)^2$ reduces on that line to $4 A^2 B^2 \lambda^2 > 0$ for $\lambda \ne 0$.
- **Remaining D0 audit observations (`README.md:121-129,135-137`) — verified:**
  - Theorem 3(2) even-subsequence density $1/b$ vs. full-index density $1/(2b)$ and constant-real-part coordinate-drop edge case are both accurate.
  - Theorem 5(1) exclusive-corner-maximizer caveat is accurate: an arbitrary direction $e^{i\alpha}$ can maximize on an edge of $[-2,2]^2$, whereas the mixed-parity maximizing direction $\psi_0 \in (\pi/4, \pi/2)$ lies strictly inside each contributing corner's supporting cone, securing strict second-order modulus loss in every coordinate.
  - The Gaussian determinant branch remark (`README.md:135`) accurately corrects `D0-blind.md:114`'s "positive real part" phrasing in dimension $d \ge 2$ to analytic continuation from real positive-definite matrices.

---

## 4. D3 · Fixed-Base Comparison (`SharedFibre.md`) & Paused Scope

**Target checked:** `notes/phase99/TraceClassification/README.md:141-146`, `notes/phase88/Radices/SharedFibre.md:3-30`, and `docs/phase99-dispatch.md:131`.

- The comparison with `notes/phase88/Radices/SharedFibre.md` accurately matches its hypotheses ($x \ne 0$ real with $\exp(\gamma x)$ Gaussian rational for fixed nonzero $\gamma \in \mathbb{Z}[i]$, plus rational-affine images), function $G(N) = (\log N)^{3/2}/\log\log N$, base range $2 \le b \le N/G(N)$ (covering every fixed base for large $N$), and bounded quantity $N(1 - D_N) \gg (\log N / \log b)G(N)$ (a lower bound on the gap from $1$, opposite in direction and quantifier order to a changing-base lower bound on $D_N(x; b_N)$).
- Zero benchmark status changes: `git show --stat 43ef0894da19993a8e23f4beef4260ef5b87ec2a` confirms only the four files under `notes/phase99/TraceClassification/` were added.
- All paused directions enumerated in `docs/phase99-dispatch.md:131` are explicitly preserved (`README.md:145`), and all relative markdown links and fragment anchors in `README.md` resolve cleanly.

---

## 5. Verifier Replay, AST Audit, Hygiene, and Scratch Mutation Controls

**Target checked:** `notes/phase99/TraceClassification/{verify.py,expected.txt,.gitattributes,README.md}`.

### 5.1 Replay and hash verification

| Command | Exit | Stderr bytes | Output bytes | SHA-256 | Match |
|---|---:|---:|---:|---|---|
| `python -I -B notes/phase99/TraceClassification/verify.py` | `0` | `0` | `871` | `4c3167edab238f9852ea833674b1243cab9e4f5d5d6f6f6466f1fdb0cb84acf8` | Exact byte-for-byte match with `expected.txt` |
| `python -I -B -O notes/phase99/TraceClassification/verify.py` | `0` | `0` | `871` | `4c3167edab238f9852ea833674b1243cab9e4f5d5d6f6f6466f1fdb0cb84acf8` | Exact byte-for-byte match with `expected.txt` |
| `python -I -B -O notes/phase99/TraceClassification/verify.py --self-test` | `0` | `0` | `903` | `085d5692c20cc99e4b34f866a77a636455458f526aa7db4e9fab90c4c8b68179` | Prefix equals `expected.txt`; final line `self-test: 6 mutations rejected` |

### 5.2 Static AST and repository hygiene checks

- **AST audit (`verify.py`):** 0 `float` literals, 0 `assert` statements, 0 true-division (`/`) operators, 0 network/filesystem/dynamic-eval calls. Imports are strictly stdlib exact arithmetic and CLI utilities: `argparse`, `fractions.Fraction`, `itertools.product`, `math.comb`, `math.isqrt`, `sys`.
- **Line endings (working tree & Git blobs at `HEAD`):** 0 CR bytes across `README.md`, `verify.py`, `expected.txt`, and `.gitattributes` (working copies byte-identical to Git blobs; `.gitattributes` pins `* text eol=lf`).
- **Path hygiene:** Zero local/host/private paths and zero file-URI links across all four files.
- **Exactness of `orbit_hits` (`verify.py:145-155`):** With `scale = 32 * N * 10**6` and exact integer `width = 10**6 = scale // (32 * N)`, irrationality of $\sqrt{2}$ ensures strict open-cell containment `cell / scale < {b^i sqrt(2)} < (cell + 1) / scale`, so `cell < width or cell >= scale - width` is an exact decision procedure for $\|b^i\sqrt{2}\| < 1/(32N)$ including $i = 0$.

### 5.3 Independent scratch mutation controls (disposable temp copies, `-I -B -O`)

All eight independent mutations executed in a temporary directory outside the repository failed closed with exit code `1` and empty `stdout`:

| Mutation | Target altered | Exit | Stdout bytes | Diagnostic stderr (truncated) |
|---|---|---:|---:|---|
| `mut_two_term_norm` | Expected ratio norm `-1` $\to$ `1` | `1` | `0` | `verification failed: norm of ratio: got Fraction(-1, 1), expected 1` |
| `mut_cubic_beta` | Cubic control `beta = (-4, 3)` $\to$ `(-4, 2)` | `1` | `0` | `verification failed: cubic-control lags: ...` |
| `mut_sqrt7_mod7` | Mod-7 conic list `(1, 2)` $\to$ `(1, 2, 3)` | `1` | `0` | `verification failed: mod-7 norm -3 conic: ...` |
| `mut_stretch_g` | Reciprocal $g$ coefficient `(1, 1)` $\to$ `(1, -1)` | `1` | `0` | `verification failed: reciprocal four-term lags: ...` |
| `mut_orbit_base_sign` | Unit `(3, 2)` $\to$ `(3, 1)` in `orbit_base` | `1` | `0` | `verification failed: stretch formal indices are actual hits: got [3], expected [1, 2, 3]` |
| `mut_sidon_val` | Sidon `CT4` expected `-6636` $\to$ `-5772` | `1` | `0` | `verification failed: D0 Sidon counterexample: got [0, -6636], expected [0, -5772]` |
| `mut_kappa8_val` | Degree-4 $\kappa_8$ sign `+16067600640` $\to$ `-16067600640` | `1` | `0` | `verification failed: D0 eighth cumulants: ...` |
| `mut_stretch_stride` | Stretch lift stride `13` $\to$ `5` (aliasing) | `1` | `0` | `verification failed: unaliased trace moments: ...` |

---

## 6. Findings Register

**Summary:** 0 Blocker · 0 Major · 3 Minor.

### M1 (Minor) · Implicit irrationality / trace-zero step in surviving-first-lag necessity proof
- **Locator:** `notes/phase99/TraceClassification/README.md:49`
- **Finding:** From $(w - \bar w)^2 = -4n(n-1)^2/(n+1)^2$ ($n \ne 1$), the proof writes "the square identity forces $n<0$ and gives $\sqrt{-n}\in K$. Now $\nu(1+\sqrt{-n})=1+n$, so $\nu(p(1+\sqrt{-n}))=-1$." The norm identity $\nu(1+\sqrt{-n}) = 1+n$ requires $\overline{\sqrt{-n}} = -\sqrt{-n}$ (i.e., $\sqrt{-n} \notin \mathbb{Q}$). This holds unconditionally because $r := \frac{(n+1)(w-\bar w)}{2(n-1)} \in K$ is a nonzero trace-zero element ($\bar r = -r$, $r^2 = -n$), so $-n$ cannot be a rational square, but the one-line justification is omitted.
- **Resolution test:** Add one clause defining $r = \frac{(n+1)(w-\bar w)}{2(n-1)}$ with $\bar r = -r$ and $r^2 = -n$, yielding $\nu(1+r) = 1 - r^2 = 1 + n$.
- **Downstream impact:** None on mathematical truth or any verifier/downstream claim; editorial clarity only.

### M2 (Minor) · Potentially misleading contrast word on C0 two-term time-four sign
- **Locator:** `notes/phase99/TraceClassification/README.md:19`
- **Finding:** The sentence "The opposite-norm condition is the same as in [C0](../../../reviews/phase99/C0-blind.md), though C0 lifts its two matched coefficients as two separate frequencies and gets a negative time-four central term" uses "though", which can read as contrasting C0 against the two-term autocorrelation lift $P(X,Y) = Xg(Y) + X^{-1}\bar g(Y^{-1})$. In fact, for $g = a + bY$ with $\nu(a) = -\nu(b)$, the autocorrelation lift $aX + \bar a X^{-1} + b(XY) + \bar b(XY)^{-1}$ is isomorphic to C0's two-frequency lift (under $U=X, V=XY$) and yields the same negative time-four central term $-12\nu(b)^2$ (`verify.py:77` already shows $[Y^0]A^2 = -1250 < 0$); the sign contrast is against the three-term norm-$-2$ lift ($+12\nu(a)^2$).
- **Resolution test:** Replace "though C0 lifts..." with "as in C0, which lifts..." (optionally noting that both give negative time-four central term $-12\nu(b)^2$, in contrast to $+12\nu(a)^2$ in the three-term norm-$-2$ case).
- **Downstream impact:** None on mathematical truth or any downstream theorem; reader clarity only.

### M3 (Minor) · Cross-reference to norm-$-1$ `GF-715 §E1` for a norm-$+1$ conjugate-coefficient trace residual
- **Locator:** `notes/phase99/TraceClassification/README.md:96`
- **Finding:** In the reciprocal four-term orbit bound, the text cites `[GF-715 §E1](../../phase98/MixedTraces/README.md#e1-integer-traces-and-signed-errors)` for subtracting integral traces to bound the residual by $4 \cdot 16^N / z < 1/(32N)$. In `GF-715 §E1`, the unit has norm $-1$ ($\bar z = -z^{-1}$) and the Laurent coefficients are rational integers with $c_{-t} = (-1)^t c_t$, whereas §3 uses the norm-$+1$ unit $u = 3 + 2\sqrt{2}$ ($\bar z = z^{-1}$) with conjugate algebraic-integer coefficients $c_{-t} = \bar c_t \in \mathbb{Z}[\sqrt{2}]$ (the exact formula in `docs/phase99-dispatch.md` §C and `reviews/phase99/C0-blind.md` §2). The residual inequality $4 \cdot 16^N / z < 1/(32N)$ itself is completely valid.
- **Resolution test:** Cite `reviews/phase99/C0-blind.md` §2 (or `docs/phase99-dispatch.md` §C) alongside `GF-715 §E1`, or display the norm-$+1$ conjugate-coefficient residual $(x-\bar x)\sum_{r>0} \bar d_r z^{-r}$.
- **Downstream impact:** None on the numerical bound or verifier checks; citation precision only.
