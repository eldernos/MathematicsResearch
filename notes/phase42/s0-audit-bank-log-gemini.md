# Phase 42 Stage 0 — Independent Mathematical Proof Reconstruction #1 & #2 (`S0-Audit-Bank-Log-Gemini`)

- **Assignment:** Phase 42 Stage 0 §4, Independent Proof Reconstruction #1 (`GF-245`) and #2 (`GF-249`, `GF-250`, `BA-122`), also feeding the Manuscript 2 (**Candidate H**) readiness dossier.
- **Reviewer:** Gemini 4 Neon (antigravity review sub-agent).
- **Audited baseline commit:** `eb33c1803a9f890a88fc9037f0f5de27de94f154` on `research/phase-42-arithmetic-optimization`.
- **Audit worktree branch:** `t3/phase42-bank-log-gemini-audit`.
- **Scope of edits:** `notes/phase42/s0-audit-bank-log-gemini.md` and `scripts/phase42_audit_bank_log_gemini.py` only. No Phase 41 note, registry file, atlas file, benchmark file, or Lean file was modified.
- **Independent zero-float verifier:** [`scripts/phase42_audit_bank_log_gemini.py`](../../scripts/phase42_audit_bank_log_gemini.py) (`python -B scripts/phase42_audit_bank_log_gemini.py`, 11,130 AST nodes audited, 0 float/complex literals, 0 true divisions, 0 `math`/`float` imports or calls, 10/10 negative AST traps caught).

> **Epistemic Disclaimer.** Cross-provider AI review is **not independent human peer review**. Nothing in this report upgrades an evidence label, changes a benchmark status in `BC-01`…`BC-50` or `BF-01`…`BF-27`, or substitutes for human specialist refereeing of the bank lemma or external inputs. All finite replays in the companion script are finite certificates / finite checks only and establish no asymptotic theorem on their own.

---

## 0. Executive Summary and Verdicts

| # | Target | Primary Sources Audited | Mathematical Proof Verdict | Registry / Atlas Transcription Verdict |
|---|---|---|---|---|
| **1** | **Quantitative Subpower Subset-Sum Bank Lemma & Global Partition (`GF-245`)** | [`w1-partitions-astra.md`](../phase41/w1-partitions-astra.md) (§§1–3, §5–6), [`w3-cross-track-exploitation-astra.md`](../phase41/w3-cross-track-exploitation-astra.md) (§3), [`phase41_partitions_astra.py`](../../scripts/phase41_partitions_astra.py), [`phase41_cross_track_exploitation_astra.py`](../../scripts/phase41_cross_track_exploitation_astra.py) | **`sound with explicit minor repairs`** — every mathematical step of both the Wave I (`60`) and Wave III (`2 log 2`) proofs, both residue banks, the global partition, all four extensions (`BC-10`, `BC-24`, `BC-25`, dyadic logs), and the `2N log₂ N` native lower bound is **unconditionally sound** | **Minor metadata repair needed:** `GF-245` `inputs` in `docs/registry/GF.toml` spuriously lists `"Weil-type"` estimates; the bank lemma and global partition upper bound are **100% elementary** (zero Weil bounds, zero PNT; PNT enters only the lower bound and unfinished-denominator asymptotic) |
| **2** | **Twelve-Node `ln 2` Prime-Band Cancellation, Fixed-Node Reduced-Depth Optimality, Combined Rate & Fixed-`S` Barrier (`GF-249`, `GF-250`, `BA-122`)** | [`w1-log-frontiers-rays-astra.md`](../phase41/w1-log-frontiers-rays-astra.md) (G1–G5), [`NormalityChecker/ArithmeticSynthesis.lean`](../../NormalityChecker/ArithmeticSynthesis.lean) (`twelve_node_*`, `shallow_longest_tie_nonzero`), [`phase41_log_frontiers_rays_astra.py`](../../scripts/phase41_log_frontiers_rays_astra.py), [`w1-joint-log-rays-astra.md`](../phase40/w1-joint-log-rays-astra.md) (§1), [`w1-joint-log-rays-sonnet.md`](../phase40/w1-joint-log-rays-sonnet.md) (E40-3) | **`sound`** (for the Lean kernel theorems `GF-249` and the written proofs G1–G5 / `GF-250`, including both real clearing-depth and rational reduced-depth lexicographic optimality and both theorems of G5) | **`gap found` in `BA-122` (`docs/atlas/barriers.toml`)** + minor text nits in `GF-250`: **`BA-122` drops G5's load-bearing vanishing-shifted-depth hypothesis** (`max k_i M_i <= (1+o(1))P` / `delta_m -> 0`) and misidentifies the 12-node identity as "non-fixed-S" / "growing prime set" (in fact its prime support is the fixed 10-prime set `{3, 5, 11, 13, 17, 23, 29, 31, 41, 47}`, and even `S = {3, 5}` attains odd rate `1/3 < 1/2` at positive shifted depth `delta > 0.29`). Concrete drop-in repair provided in §2.6 |

**Overall verdicts:**
- **Reconstruction #1 (`GF-245`):** **`sound with explicit minor repairs`** (0 mathematical gaps; 1 registry-input inaccuracy + 5 minor expositional/effectivity refinements for Candidate H).
- **Reconstruction #2 (`GF-249`, `GF-250`, `BA-122`):** **`gap found` in `BA-122` atlas transcription (`sound` on all underlying Lean and written proofs `GF-249`, `GF-250`, G1–G5; substantive dropped hypothesis in `BA-122` + 3 minor text nits in `GF-250`, all with concrete drop-in repairs)**.

---

## 1. Independent Reconstruction #1: Subpower Subset-Sum Bank Lemma & Global Partition (`GF-245`)

We reconstruct every single step from first principles and verify all constants, quantifier orders, edge cases (including small multiplicative order $B = \pm 1$), and extensions.

### 1.1 Fourier inversion and missing-target concentration

**Setup.** Let $p$ be an odd prime, $B \in \mathbb{F}_p^\times$, and let $\mathcal{M} \subset [H, 2H)$ be either:
- **Bank 1 (all integers):** $\mathcal{M}_1 = \{m \in \mathbb{Z} : H \le m < 2H\}$ with indexed entries $a_m = B^m / m \in \mathbb{F}_p^\times$; or
- **Bank 2 (odd integers):** $\mathcal{M}_2 = \{m \in \mathbb{Z} : H \le m < 2H,\ m \text{ odd}\}$ with indexed entries $a_m = B^{(m-1)/2} / m \in \mathbb{F}_p^\times$.

In all regimes ($H = \lceil p^\alpha \rceil$ with $0 < \alpha < 1$, $H = \lceil \exp(60 L/l) \rceil$, or $H = \lceil \exp(C L/l) \rceil$ with $C > 2\log 2$, where $L = \log p$ and $l = \log L$), we have $2H < p$ for all sufficiently large $p$. Thus $1 \le m < p$, so $p \nmid m$ and every entry $a_m$ lies in $\mathbb{F}_p^\times$. Repeated residue values at distinct indices $m \ne m'$ are kept as separate summands.

**Proof reconstruction.** Suppose some target $s \in \mathbb{F}_p$ is not representable as $\sum_{m \in \mathcal{M}} \varepsilon_m a_m$ with $\varepsilon_m \in \{0, 1\}$. Give $(\varepsilon_m)_{m \in \mathcal{M}}$ independent $\mathrm{Uniform}(\{0, 1\})$ bits and set $S = \sum_{m \in \mathcal{M}} \varepsilon_m a_m \in \mathbb{F}_p$. Writing $e_p(u) = e^{2\pi i u/p}$, finite Fourier inversion on $\mathbb{F}_p$ yields
$$
0 = \mathbb{P}(S = s) = \frac{1}{p}\sum_{t \in \mathbb{F}_p} e_p(-ts)\,\mathbb{E}[e_p(tS)]
  = \frac{1}{p}\left(1 + \sum_{t \in \mathbb{F}_p^\times} e_p(-ts) \prod_{m \in \mathcal{M}} \frac{1 + e_p(t a_m)}{2}\right).
$$
Since $\left|\frac{1 + e^{2\pi i \theta}}{2}\right| = |\cos(\pi \theta)|$, which depends only on $\theta \bmod 1$, the triangle inequality gives
$$
1 \le \sum_{t \in \mathbb{F}_p^\times} \prod_{m \in \mathcal{M}} \left|\cos\left(\frac{\pi y_m(t)}{p}\right)\right|,
$$
where $y_m(t) \in [-(p-1)/2, (p-1)/2] \setminus \{0\}$ is the unique centered integer representative of $t a_m \pmod p$ (nonzero since $t, a_m \in \mathbb{F}_p^\times$). By averaging over the $p - 1$ nonzero frequencies, there exists $t \in \mathbb{F}_p^\times$ such that
$$
\prod_{m \in \mathcal{M}} \left|\cos\left(\frac{\pi y_m}{p}\right)\right| \ge \frac{1}{p - 1},
$$
writing $y_m = y_m(t)$ for this single fixed frequency $t$.

Now for $u = |y_m|/p \in (0, 1/2)$, concavity of $\sin(\pi u)$ on $[0, 1/2]$ with endpoints $0$ and $1$ gives $\sin(\pi u) \ge 2u$, hence
$$
\cos^2(\pi u) = 1 - \sin^2(\pi u) \le 1 - 4u^2 \le e^{-4u^2}
\implies |\cos(\pi u)| = \cos(\pi u) \le e^{-2u^2}.
$$
(Note: the sharper bound $\cos(\pi u) \le e^{-\pi^2 u^2/2}$ also holds, since $\tan\theta \ge \theta$, improving the constant $1/2$ to $2/\pi^2$; this does not affect the asymptotic $2\log 2$ exponent.) Taking logarithms gives
$$
\sum_{m \in \mathcal{M}} \left(\frac{y_m}{p}\right)^2 \le \frac{1}{2}\log(p - 1) < \frac{L}{2}.
$$
Let $\beta \in (0, 1/2)$ be the concentration exponent ($\beta = 1/3$ in Wave I; $\beta = \alpha \in (\frac{\log 2}{C}, \frac{1}{2})$ in Wave III), and call $m \in \mathcal{M}$ **good** if $|y_m| \le p H^{-\beta}$. By Markov's inequality, the bad set $\mathcal{B} = \mathcal{M} \setminus \mathcal{G}$ satisfies
$$
|\mathcal{B}| < \frac{1}{2} H^{2\beta} L.
$$

**Audit check:** Uniformity in $B \in \mathbb{F}_p^\times$ holds because no bound uses any property of $B$ beyond $B \ne 0 \pmod p$ (the single bad frequency $t$ may depend on $B$ and $s$, which is harmless because all subsequent estimates are uniform in $t \in \mathbb{F}_p^\times$). Independently tested in `scripts/phase42_audit_bank_log_gemini.py` (`[GF-245.1]` on 101 grid points; `[GF-245.2]` across 279 missing-target cases on primes $11 \le p \le 41$ for both banks). **Verdict: sound.**

---

### 1.2 Short geometric progressions and surviving $k$ count

- **Wave I (§1 fixed $\alpha$, §2 $60 L/l$):** Choose $J = 4(d + r + 1)$ and consider integers $k \in [H/J, 5H/(4J)]$. For every $0 \le i \le d + r$:
  $$
  H = J \cdot \frac{H}{J} \le (J + i) k \le (J + d + r)\frac{5H}{4J} < \frac{5}{4}\cdot\frac{5}{4}H = \frac{25}{16}H < 2H.
  $$
  For each fixed $i$, $k \mapsto (J + i)k$ is injective, so at most $|\mathcal{B}| < \frac{1}{2} H^{2/3} L$ values of $k$ fail goodness at index $i$. Excluding at most $\frac{1}{2}(d+r+1) H^{2/3} L$ values out of at least $\frac{H}{4J} - 1$ candidates leaves at least $\frac{H}{8J}$ surviving $k$:
  - Fixed $\alpha$ (§1): $d, r, J$ constant, $(d+r+1)J H^{-1/3} L = O_\alpha(p^{-\alpha/3}\log p) \to 0$.
  - Quantitative $60 L/l$ (§2): $r = \lceil l \rceil$, $d = \lceil l^2 \rceil$, $J = 4(d+r+1) = \Theta(l^2)$, $H = \lceil \exp(60 L/l) \rceil$; bad fraction is $O(l^4 e^l \exp(-20 L/l)) \to 0$.

- **Wave III (§3 $C > 2\log 2$, both banks):** Fix any $C > 2\log 2$, pick $\alpha \in (\frac{\log 2}{C}, \frac{1}{2})$ (nonempty since $\frac{\log 2}{C} < \frac{1}{2}$), pick $K$ with $K \alpha C > 1$ (remark: since $\alpha C > \log 2 > 1/2$, **$K = 2$ works uniformly for every $C > 2\log 2$**, giving $2\alpha C > 2\log 2 > 1$), set $r = \lceil K l \rceil$, $d = \lceil l^3 \rceil$, and take the unique odd integer $J = 8(d + r + 1) + 1 \in [8(d+r+1), 8(d+r+1)+2]$. Consider **odd** $k \in [H/J, 5H/(4J)]$ and indices $m_i = (J + 2i)k$ for $0 \le i \le d + r$.
  - **Parity and range:** $J + 2i$ and $k$ are both odd, so $m_i$ is odd (valid for both Bank 1 and Bank 2!), and
    $$
    H \le Jk \le (J + 2i)k \le (J + 2(d+r))\frac{5H}{4J} < \left(1 + \frac{1}{4}\right)\frac{5H}{4} = \frac{25}{16}H < 2H.
    $$
  - **Surviving count:** $[H/J, 5H/(4J)]$ has length $H/(4J)$ and therefore contains at least $\lfloor H/(8J) \rfloor \ge \frac{H}{8J} - 1$ odd integers $k$. Each of the $d + r + 1$ shifts excludes at most $|\mathcal{B}| < \frac{1}{2} H^{2\alpha} L$ values of $k$. Since $1 - 2\alpha > 0$,
    $$
    \frac{(d+r+1) H^{2\alpha} L}{H/(8J)} = O(l^6 e^l H^{-(1-2\alpha)}) = O\big(\exp(l + 6\log l - (1-2\alpha)C L/l)\big) \to 0.
    $$
    Hence at least $\frac{H}{16J}$ odd integers $k$ survive, with $\log(\text{surviving } k) \ge \log(H/J) - \log 16 = (C - o(1)) L/l$.

**Audit check:** Every inequality is verified. *Minor expositional polish:* W3 §3 line 91 compares the upper bound against $\log(H/J)$; explicitly writing $\log(H/(16J)) = \log(H/J) - \log 16 = (C - o(1)) L/l$ removes any ambiguity about the constant factor $1/16$. **Verdict: sound.**

---

### 1.3 Centered progressions $z_i$, Hankel minors, $p^{r-1}$ divisibility, and annihilator $Q$

Fix a surviving $k$. Define for $0 \le i \le d + r$:
- Wave I: $z_i := (J + i) y_{(J + i)k} \equiv \frac{t}{k} B^{Jk} \cdot (B^k)^i \pmod p$, setting $R := B^k \in \mathbb{F}_p^\times$.
- Wave III Bank 1: $z_i := (J + 2i) y_{(J + 2i)k} \equiv \frac{t}{k} B^{Jk} \cdot (B^{2k})^i \pmod p$, setting $R := B^{2k} \in \mathbb{F}_p^\times$.
- Wave III Bank 2: since $J, k$ are odd, $\frac{(J+2i)k - 1}{2} = \frac{Jk - 1}{2} + ik \in \mathbb{Z}_{\ge 0}$, so
  $$
  z_i := (J + 2i) y_{(J + 2i)k} \equiv \frac{t}{k} B^{(Jk - 1)/2} \cdot (B^k)^i \pmod p,
  $$
  setting $R := B^k \in \mathbb{F}_p^\times$.

In all three cases:
1. $z_i \not\equiv 0 \pmod p$ (since $t, B \in \mathbb{F}_p^\times$ and $1 \le k < 2H < p$), hence $z_i \in \mathbb{Z} \setminus \{0\}$.
2. $|z_i| \le \frac{5}{4} J p H^{-\beta} < 2 J p H^{-\beta}$ uniformly for $0 \le i \le d + r$.
3. Form the $(d + 1) \times r$ integer Hankel matrix $M_{i, j} = z_{i + j}$ ($0 \le i \le d$, $0 \le j \le r - 1$; max index $d + r - 1 < d + r$; $d + 1 \ge r$ holds in all three regimes for large $p$).
4. For any $r \times r$ minor $A = (z_{i_s + j})_{1 \le s \le r,\ 0 \le j < r}$, choose integer lifts $\tilde{R}_j \equiv R^j \pmod p$ ($1 \le j < r$) and replace $\mathrm{Col}_j \leftarrow \mathrm{Col}_j - \tilde{R}_j \mathrm{Col}_0$. This unimodular column operation over $\mathbb{Z}$ preserves $\det A$, and every entry in columns $1, \dots, r - 1$ becomes $z_{i_s + j} - \tilde{R}_j z_{i_s} \equiv c_0 R^{i_s + j} - R^j c_0 R^{i_s} = 0 \pmod p$. Factoring $p$ from each of the $r - 1$ columns shows $p^{r-1} \mid \det A$ in $\mathbb{Z}$.
5. By the Leibniz bound (or Hadamard's inequality), $|\det A| \le r!\,(2J p H^{-\beta})^r$, so
   $$
   \log\frac{|\det A|}{p^{r-1}} \le L - \beta r \log H + r\log(2Jr).
   $$
   Checking the sign in all three regimes:
   - Wave I §1 ($\beta = 1/3$, $H \ge p^\alpha$, fixed $r > 3/\alpha$): $(1 - r\alpha/3) L + O_{d,r}(1) \to -\infty$.
   - Wave I §2 ($\beta = 1/3$, $r = \lceil l \rceil$, $H \ge \exp(60 L/l)$): $L - 20 L + O(l\log l) = -19 L + O(l\log l) \to -\infty$.
   - Wave III §3 ($\beta = \alpha$, $r = \lceil K l \rceil$, $H \ge \exp(C L/l)$, $K\alpha C > 1$): $(1 - K\alpha C) L + O_K(l\log l) \to -\infty$.
6. Hence $|\det A| < p^{r-1}$ for all large $p$, forcing $\det A = 0$ over $\mathbb{Z}$ for every $r \times r$ minor of $M$. Thus $\mathrm{rank}_{\mathbb{Q}}(M) < r$, yielding a nonzero polynomial $Q(x) = \sum_{j=0}^{q} Q_j x^j \in \mathbb{Q}[x]$ with $q = \deg Q \le r - 1$ and $\sum_{j=0}^q Q_j z_{i+j} = 0$ for all $0 \le i \le d$. Moreover $q \ge 1$, since $q = 0$ would imply $Q_0 z_0 = 0$, contradicting $z_0 \ne 0$.

**Audit check:** Tested on 720 explicit integer Hankel minors across $p \in \{101, 257, 1009, 10007\}$, $B \in \{1, p-1, 2, 3, 5\}$, $r \in \{2, 3, 4\}$, both banks (`[GF-245.4]`). **Verdict: sound.**

---

### 1.4 Pigeonholing $P$, Lagrange factor-height bound, lifting, and Bézout divisibility $f \mid Q$

1. **Pigeonholing $P$.** Among the $(\lceil p^{1/d} \rceil + 1)^{d+1} > p^{1 + 1/d} > p$ integer polynomials of degree $\le d$ with coefficients in $\{0, 1, \dots, \lceil p^{1/d} \rceil\}$, two distinct polynomials evaluate to the same residue at $R \pmod p$. Their difference $P \in \mathbb{Z}[x] \setminus \{0\}$ has $\deg P \le d$, $\|P\|_\infty \le \lceil p^{1/d} \rceil$, and $P(R) \equiv 0 \pmod p$. For $d \ge 2$ and $p \ge 3$, $\lceil p^{1/d} \rceil \le \lceil \sqrt{p} \rceil < p$, so $p \nmid \mathrm{content}(P)$ and $\deg P \ge 1$ (a nonzero constant in $[-\lceil p^{1/d}\rceil, \lceil p^{1/d}\rceil]$ cannot vanish mod $p$).
2. **Irreducible factor $f$.** Factoring $P$ in $\mathbb{Z}[x]$ into content times primitive irreducible factors, since $\mathbb{F}_p$ is a field and $p \nmid \mathrm{content}(P)$, some primitive irreducible factor $f \in \mathbb{Z}[x]$ ($1 \le m = \deg f \le d$) satisfies $f(R) \equiv 0 \pmod p$ and $p \nmid \mathrm{content}(f)$ (so the reduction $\bar{f} \in \mathbb{F}_p[x]$ is nonzero, even if $p$ divides the leading coefficient of $f$). By Gauss's Lemma, $f$ is irreducible over $\mathbb{Q}$.
3. **Elementary Lagrange factor-height bound.** Because $\deg P \le d$, $P$ has at most $d$ roots in $\{0, 1, \dots, 2d\}$, leaving at least $d + 1$ integer points $a_0 < \dots < a_d$ in $\{0, \dots, 2d\}$ where $P(a_j) \ne 0$. Writing $P = fg$ in $\mathbb{Z}[x]$, $P(a_j) \ne 0 \implies |g(a_j)| \ge 1 \implies |f(a_j)| \le |P(a_j)| \le (d+1)(2d)^d \lceil p^{1/d} \rceil$. Interpolating $f$ (of degree $\le d$) at $a_0, \dots, a_d$:
   $$
   f(x) = \sum_{j=0}^d f(a_j) \frac{\prod_{s \ne j} (x - a_s)}{\prod_{s \ne j} (a_j - a_s)}.
   $$
   Each denominator is a nonzero integer (modulus $\ge 1$), and each numerator polynomial $\prod_{s \ne j}(x - a_s)$ has $\ell_1$ coefficient sum at most $\prod_{s \ne j}(1 + a_s) \le (2d + 1)^d$. Hence
   $$
   \|f\|_\infty \le \|f\|_1 \le F := (d+1)^2 (2d)^d (2d+1)^d \lceil p^{1/d} \rceil,
   \qquad \log F = \frac{L}{d} + O(d \log(d+1)).
   $$
   Note that this completely elementary proof avoids Mahler measure / Gelfond's inequality while remaining sharp enough for both Wave I and Wave III.
4. **Exact lifting of $f$ to a recurrence on $z$.** For every shift $0 \le i \le d + r - m$ (which covers all $0 \le i \le r$ since $m \le d$),
   $$
   \sum_{j=0}^m f_j z_{i+j} \equiv c_0 R^i f(R) \equiv 0 \pmod p,
   $$
   while
   $$
   \left|\sum_{j=0}^m f_j z_{i+j}\right| \le (d+1) F \cdot 2J p H^{-\beta}.
   $$
   Check $(d+1) \cdot 2J \cdot F \cdot H^{-\beta} < 1$:
   - Wave I §1: $O_{d,r}(p^{1/d - \alpha/3}) \to 0$ since $d > 6(r+1)/\alpha > 3/\alpha$.
   - Wave I §2: $\log(\cdot) \le L/l^2 + O(l^2\log l) - 20 L/l \to -\infty$.
   - Wave III §3: $\log(\cdot) \le L/l^3 + O(l^3\log l) - \alpha C L/l \to -\infty$.
   Hence $\sum_{j=0}^m f_j z_{i+j} = 0$ in $\mathbb{Z}$ for all $0 \le i \le d + r - m$.
5. **Bézout step ($f \mid Q$ in $\mathbb{Q}[x]$).** If $f \nmid Q$, irreducibility of $f$ over $\mathbb{Q}$ gives $\gcd(f, Q) = 1$. Since $m \ge 1$ and $q \ge 1$, there exist $U, V \in \mathbb{Q}[x]$ with $U f + V Q = 1$, $\deg U \le q - 1 \le r - 2$, and $\deg V \le m - 1 \le d - 1$ (reducing $U$ modulo $Q$ forces $U \ne 0$ and $\deg(VQ) = \deg(Uf) \le q + m - 1 \implies \deg V \le m - 1$). Applying the linear functional $\Lambda(x^n) = z_n$ on $\mathbb{Q}[x]_{\le d+r}$:
   - Every monomial in $U(x) f(x)$ has degree $\le (q - 1) + m \le d + r - 2 < d + r$, and every shift index $u$ of $f$ satisfies $0 \le u \le q - 1 \le r - 2 < d + r - m$, so $\Lambda(x^u f(x)) = 0$.
   - Every monomial in $V(x) Q(x)$ has degree $\le (m - 1) + q \le d + r - 2 < d + r$, and every shift index $v$ of $Q$ satisfies $0 \le v \le m - 1 \le d - 1 < d$, so $\Lambda(x^v Q(x)) = 0$.
   Hence $z_0 = \Lambda(1) = \Lambda(Uf + VQ) = 0$, contradiction! Therefore $f \mid Q$, so $1 \le \deg f \le \deg Q \le r - 1$.

**Audit check:** Notice a slack of 2 indices ($d + r - 2$ vs $d + r$). *Minor wording polish:* W3 §3 line 89 writes "using at most $r - 1$ shifts of this factor and at most $d - 1$ shifts of the annihilator"; when $m = d$, $v$ takes up to $d$ values ($0, 1, \dots, d - 1$), i.e., **shift indices at most $r - 2$ and $d - 1$** (equivalently at most $r - 1$ and $d$ shifted equations, all inside $[0, d]$). Tested explicitly in `[GF-245.5]`. **Verdict: sound.**

---

### 1.5 Ratio count, $v = J k y_{Jk}$ congruence, divisor bounds, and both coefficients (`60` and `2 log 2`)

1. **Ratio count $N_R$.** Every surviving ratio $R$ is a root in $\mathbb{F}_p$ of the nonzero reduction $\bar{f}$ of an integral polynomial $f$ of degree $\le r - 1$ and $\|f\|_\infty \le F$ (independent of $k, R, B$). Counting the $r$ coefficients in $[-F, F]$ and at most $r - 1$ roots per nonzero $\bar{f}$ gives $N_R \le (r - 1)(2F + 1)^r$:
   - Wave I §1: $N_R = O_{d,r}(p^{r/d})$.
   - Wave I §2 ($r = \lceil l \rceil, d = \lceil l^2 \rceil$): $\log N_R \le \lceil l \rceil \frac{L}{\lceil l^2 \rceil} + O(l^3 \log l) = (1 + o(1)) L/l$.
   - Wave III §3 ($r = \lceil K l \rceil, d = \lceil l^3 \rceil$): $\log N_R \le \lceil K l \rceil \frac{L}{\lceil l^3 \rceil} + O(K l^4 \log l) = O(K L/l^2) = o(L/l)$.
   *(Key structural insight: raising $d$ from $l^2$ to $l^3$ eliminates the $+1 \cdot L/l$ ratio-count term cleanly while keeping $d\log d = O(l^3\log l) = o(L/l)$!)*

2. **Residue class and magnitude of $v = J k y_{Jk} = k z_0$.** Since $k$ survives, $v \in \mathbb{Z} \setminus \{0\}$, $k \mid v$, and $|v| = Jk |y_{Jk}| \le \frac{5}{4} p H^{1-\beta}$. Crucially, $t \in \mathbb{F}_p^\times$ is **common to all $k$**, and:
   - Wave I ($R = B^k$): $v \equiv t B^{Jk} = t R^J \pmod p$ (1 residue class per $R$).
   - Wave III Bank 1 ($R = B^{2k}$): $v \equiv t B^{Jk} \pmod p \implies (v/t)^2 \equiv B^{2Jk} = R^J \pmod p$ ($\le 2$ residue classes per $R$).
   - Wave III Bank 2 ($R = B^k$, $J, k$ odd): $v \equiv t B^{(Jk-1)/2} \pmod p \implies B(v/t)^2 \equiv B^{Jk} = R^J \pmod p$ ($\le 2$ residue classes per $R$).
   Wait — this handles small multiplicative order (even $B = \pm 1$, where $R = 1$ for every $k$) seamlessly, because $k \mid v$ still recovers $k$ as a divisor of the bounded integers $v$ in at most $2$ residue classes mod $p$!
   Each residue class mod $p$ contains at most $2(1 + \frac{5}{4} H^{1-\beta})$ nonzero integers in $[-\frac{5}{4} p H^{1-\beta}, \frac{5}{4} p H^{1-\beta}]$, giving $N_v \le 4(1 + \frac{5}{4} H^{1-\beta}) N_R$ candidate integers $v$.

3. **Elementary divisor-counting bounds (ZERO PNT required!).** Write $n = |v| = \prod_q q^{e_q}$. For any threshold $T > 1$:
   - Primes $q \le T$: trivially $\pi(T) \le T$, and $2^{e_q} \le n \implies e_q \le \log n / \log 2$, so $\sum_{q \le T} \log(e_q + 1) \le T \log(1 + \log n / \log 2)$.
   - Primes $q > T$: $\sum_{q > T} e_q \le \frac{\log n}{\log T}$, and $e_q + 1 \le 2^{e_q} \implies \sum_{q > T} \log(e_q + 1) \le (\log 2) \frac{\log n}{\log T}$.
   Now compare the two regimes:
   - **Wave I §2 (`60`):** Uses $n \le p^2$ ($\log n \le 2L$) and $T = \sqrt{L}$ ($\log T = l/2$), giving $\log \tau(n) \le \sqrt{L}\log(1 + 2L/\log 2) + (4\log 2) L/l = (4\log 2 + o(1)) L/l$. Total log count of surviving $k$ is at most $(1 + 40 + 4\log 2 + o(1)) L/l \approx 43.77 L/l < (60 - o(1)) L/l$, contradiction!
   - **Wave III §3 (`2 log 2`):** Uses the tighter actual bound $\log n \le L + (1-\alpha) C L/l + O(1) = L + O(L/l)$ AND raises the prime split to $T = L/l^3$ ($\log T = l - 3\log l$), giving
     $$
     \log \tau(n) \le \frac{L}{l^3}\log\left(1 + \frac{2L}{\log 2}\right) + (\log 2)\frac{L + O(L/l)}{l - 3\log l} = (\log 2 + o(1)) \frac{L}{l},
     $$
     matching Wigert's optimal constant $\log 2$ completely elementarily! Total log count of surviving odd $k$ is at most
     $$
     \big[(1 - \alpha) C + \log 2 + o(1)\big] \frac{L}{l} < (C - o(1)) \frac{L}{l} \le \log\left(\frac{H}{16J}\right),
     $$
     which holds iff $\alpha C > \log 2$. Since $\alpha$ may be chosen arbitrarily close to $1/2$ from below, **every fixed $C > 2\log 2$ works** for all $p \ge p_0(C)$.

4. **Passage to one universal bank width $h(p)$ and global deadline.** Define $h(p)$ intrinsically as the least $1 \le h \le (p-1)/2$ that covers $\mathbb{F}_p$ uniformly in $B \in \mathbb{F}_p^\times$ (sentinel $h(p) = p$ if none exists). For every fixed $C > 2\log 2$, minimality yields $h(p) \le \lceil \exp(C L/l) \rceil$ for all $p \ge p_0(C)$; taking $\limsup_{p \to \infty}$ and then $\inf_{C > 2\log 2}$ gives $\limsup_{p \to \infty} \frac{\log h(p)}{L/l} \le 2\log 2$. Because $x \mapsto \frac{\log x}{\log\log x}$ is strictly increasing for $x > e^e \approx 15.154$, $H(X) = \max(\{1\} \cup \{h(p) : p \le X\})$ satisfies $H(X) \le \exp((2\log 2 + o(1))\log X / \log\log X)$ as well!

**Audit check:** Every inequality verified in `[GF-245.3]`, `[GF-245.4]`, `[GF-245.6]`. Notably, our exhaustive computation through $p = 151$ (`[GF-245.3]`) finds the exact small sentinel sets: Bank 1 sentinels = $\{3, 5, 7, 11, 13\}$ (none for $17 \le p \le 151$, max non-sentinel width $12$); Bank 2 (odd) sentinels = $\{3, 5, 7, 11, 13, 17, 19, 23, 29\}$ (none for $31 \le p \le 151$, max non-sentinel width $21$). **Verdict: sound.**

---

### 1.6 Disjoint bank assembly, prime-power descent, exceptional primes, extensions, and lower bound

We audited every structural invariant of the global partition in W1-A §2, §5 and W3 §3:
1. **Bank disjointness and prime-power descent (W1-A §2):**
   - For $q = p^e \le X$ and $h(p) < p$, $qh(p) \le X H(X) = T_X$, so $L = q 2^a$ with $L h(p)$ first $> T_X$ satisfies $a \ge 1$ and $T_X < L h(p) \le 2 T_X$, placing all $m = L k$ ($h(p) \le k < 2h(p) \le p - 1$) inside $(T_X, 4 T_X]$.
   - For sentinel $h(p) = p$, W1-A §2 uses odd $1 \le k < p$ ($\frac{p-1}{2}$ rays) with first lift $m_k \in (T_X, 2T_X]$ and $2m_k \in (2T_X, 4T_X]$, giving $p - 1$ distinct unit residues in $(T_X, 4T_X]$ (strictly enlarging proper subset-sum sets step by step).
   - Across banks $(p, e) \ne (p', e')$: $p$ is uniquely the largest odd prime factor of every element $m$ in bank $(p, e)$ (since $k < p$), and $v_p(m) = e$. All other odd prime powers dividing $m$ divide $k < p \le X$, hence are strictly smaller primes within allowed depth $\lfloor \log_\ell X \rfloor$. Descending in decreasing $p$ and decreasing $e$ preserves all higher primes and reduces $v_p(\mathrm{den}\, S)$ from $\le e$ to $\le e - 1$, ending with a dyadic sum.
2. **Stage disjointness and exact marker spacing (W1-A §2, §5):**
   - $T_{8X} = 8X H(8X) \ge 8 T_X$, so stage windows $(T_X, 8 T_X]$ are pairwise disjoint and $> X$.
   - *Subtle verification (W1-A §2 line 77):* The claim "earlier markers, spaced by factors of at least eight, occupy at most one [of the three powers of two in $(X/8, X]$]" would fail if one only used $m_Y \in (4T_Y, 8T_Y]$ (which gives $m_{8Y}/m_Y > 4$). It **holds unconditionally** because $m_Y = m(4T_Y) := 2^{\lfloor \log_2(4T_Y)\rfloor + 1}$ satisfies the exact scaling identity $m(8u) = 8 m(u)$ and monotonicity, hence $m_{8Y} = m(4T_{8Y}) \ge m(8 \cdot 4T_Y) = 8 m(4T_Y) = 8 m_Y$! Verified for $1 \le u < 2000$ in `[GF-245.7]`. Thus every stage $X = 8^r$ ($r \ge 1$) has at least two unused powers of two in $(X/8, X]$, ensuring nonempty seeds, exact last binary position $E_X = m_X + \log_2 m_X$, monotone first positions $F_{8X} \ge F_X$, and deadline $M_N \le m_X \le 8 X H(X) \le 64 N H(8N)$ (and incoming prefix carry $C_t = O(\log t / \log\log t) = o(\log t)$).
3. **General radix / Wave III sentinel banks and extensions (W3 §3):**
   - For general radix prime $\ell \mid b$ (e.g. $\ell = 3$ for radix 6 or radix 3), W3 §3 uses $p - 1$ successive $\ell$-lifts $m_0, \ell m_0, \dots, \ell^{p-2} m_0$ for sentinel primes ($h(p) = p$). Because the bank lemma proves $\{p : h(p) = p\}$ is **finite**, $C_0 := \max(2\ell, \max_{h(p)=p} \ell^{p-1}) < \infty$ is a valid fixed finite constant, and taking stage ratio $R > C_0$ keeps all fresh windows $(T_r, C_0 T_r]$ pairwise disjoint!
   - All four extensions check out identically:
     - **Native odd rows, radix 6 (`BC-10` $2^{1-n}/n = 4^{-(n-1)/2}/n$; `BC-25` $2^{-(n+1)/2}/n = \frac{1}{2} \cdot 2^{-(n-1)/2}/n$):** exact identity $\frac{L_0 m - 1}{2} = L_0\frac{m-1}{2} + \frac{L_0 - 1}{2}$ for odd $L_0, m$ reduces $q$-scaled residues to Bank 2 with $B = B_0^{-L_0}$.
     - **Dyadic positive Taylor representations of $\log 3 = \log 2 + \log(1 + 1/2)$ and $\log 10 = 3\log 2 + \log(1 + 1/4)$:** consecutive pairs are strictly positive with odd denominators dividing $\operatorname{lcm}(2j-1, 2j)$; one clean $\log 2$ copy supplies all banks.
     - **`BC-25` positive dyadic dissection:** $\frac{2^{-n-1}}{n} + \frac{2^{-n-1}}{n(2n-1)} = \frac{2^{-n}}{2n-1}$ with $\gcd(n, 2n-1) = 1$, $Y = 2X$, verified for $1 \le n \le 300$ in `[GF-245.7]`.
     - **`BC-24` positive ternary dissection:** $\frac{2}{3} 9^{-j}\left(\frac{1}{4j+1} - \frac{1}{3(4j+3)}\right) > \frac{4 \cdot 9^{-(j+1)}}{4j+1} > \frac{9^{-(j+1)}}{j+1}$; residual off-ternary denominator divides $\operatorname{lcm}(4j+1, 4j+3, j+1)$ away from $3$ ($Y = 4X$), and $p = 2$ is handled cleanly as a sentinel prime ($h(2) = 2$, $p - 1 = 1$ lift $2^e 3^a$ gives residue $1 \bmod 2$ with zero other off-ternary primes!). Verified for $0 \le j < 150$ in `[GF-245.7]`.
   - *Script-vs-proof discrepancy noted (minor):* `odd_bank_replay()` in `scripts/phase41_cross_track_exploitation_astra.py` uses 3 lifts on odd $3$-free rays $k < p$; at $p = 5$ only $k = 1$ is admissible, giving just 3 offered residues ($< p - 1 = 4$, succeeding only because $\{1, 2, 4\} \bmod 5$ happens to span $\mathbb{F}_5$), and `BC-10` had no replay. Our independent verifier `[GF-245.7]` replays the proof's exact unconditional $(p - 1)$-lift rule for **both** `BC-10` and `BC-25` at cutoffs $X = 5, 11$ (max indices $45$ and $24057$).
4. **Native odd lower bound $M_N \ge 2N(\log_2 N - 2\log_2\log_2 N - O(1))$ (W3 §3 lines 108–112):**
   - With $Y = N - N/\log N$, PNT with de la Vallée Poussin error (**External input**) yields $\gg N/\log^2 N$ primes $p \in (Y, N]$ outside any fixed finite radix set.
   - For $M_N < Y^2$, $S_p = \{m \text{ odd} : pm \in G_p\} \subseteq [1, k]$ ($k = \lfloor M_N/Y \rfloor$, $1 \in S_p$) has at most $2^{\lceil k/2 \rceil - 1}$ possibilities. Fermat + Euler's criterion ($2^{-m(p-1)/2} \equiv (2/p)^m = (2/p)$ for odd $m$) force $p \mid \operatorname{num}(\sum_{m \in S_p} a_m) \le \exp(O(k))$, so each $S$ covers $O(k/\log Y)$ band primes. For $k \le 3\log_2 N$, $k/\log Y = O(1)$, yielding $2^{\lceil k/2 \rceil - 1} \gg N/\log^2 N \implies k \ge 2(\log_2 N - 2\log_2\log_2 N - O(1))$, and $M_N \ge kY = 2N(\log_2 N - 2\log_2\log_2 N - O(1))$. Passing to consecutive row numbers $J = (N+1)/2$ preserves the factor $2$ because both $N$ and $M_N$ scale by $2$. **Sound.**

### 1.7 Explicit minor repairs list for Reconstruction #1 (`GF-245`)

1. **`GF-245` `inputs` metadata (`docs/registry/GF.toml` line 3567):** Remove `"Weil-type"` — replace `"Weil-type and Fourier-inversion estimates for the bank lemma..."` with `"Elementary finite-field Fourier inversion, integer minor divisibility, Lagrange interpolation, and elementary divisor-counting bounds for the bank lemma (all self-contained); prime number theorem with de la Vallée Poussin error for the lower bound only."`
2. **Bézout shift wording (`w3-cross-track-exploitation-astra.md` line 89):** Clarify `"shift indices at most r - 2 for f and at most d - 1 for Q (at most r - 1 and d shifted equations)"`.
3. **Surviving count factor (`w3-cross-track-exploitation-astra.md` line 91):** Note explicitly $\log(H/(16J)) = \log(H/J) - \log 16 = (C - o(1)) L/l$, and note $K = 2$ works uniformly for all $C > 2\log 2$.
4. **Marker spacing one-liner (`w1-partitions-astra.md` line 77):** State $m(8u) = 8m(u)$ for $m(u) = 2^{\lfloor \log_2 u \rfloor + 1}$ explicitly so the factor-of-8 spacing is transparent.
5. **Sentinel constant effectivity (Candidate H):** Note that W3 §3's $C_0 = \max(2\ell, \max_{h(p)=p} \ell^{p-1})$ is finite (non-effective unless $p_0(C)$ is made effective), whereas an explicit multi-ray sentinel bank (using $\ell$-free odd $k < p$ with $\lceil 2\ell / (\ell - 1) \rceil$ lifts for $p > \ell$, or W1-A's 2-doubling bank when $\ell = 2$) makes $C_0$ explicit and independent of $p_{\max}$.

---

## 2. Independent Reconstruction #2: Twelve-Node `ln 2` Prime-Band Cancellation, Fixed-Node Optimality & Fixed-`S` Barrier (`GF-249`, `GF-250`, `BA-122`)

### 2.1 Exact 12-node identity, prime support $S_{12}$, and complete prime-band cancellation (`GF-249`)

We independently checked the 12-tuple table `(k, j, h, a)` in [`w1-log-frontiers-rays-astra.md`](../phase41/w1-log-frontiers-rays-astra.md) (lines 20–31) against [`NormalityChecker/ArithmeticSynthesis.lean`](../../NormalityChecker/ArithmeticSynthesis.lean) (lines 929–938): every single entry of `logDepth`, `logNumerator`, `logCutoff`, and `logWeight` matches identically.

**Exact prime factorizations of $1 + x_i = (2^{k_i} + j_i)/2^{k_i}$:**

| $i$ | $(k_i, j_i, h_i, a_i)$ | $2^{k_i} + j_i$ | Factorization of $2^{k_i} + j_i$ | $k_i h_i$ | $|x_i|^{h_i}$ vs $2^{-120}$ |
|---:|---|---:|---|---:|---|
| 0 | `(5, -1, 24, -183)` | `31` | $31$ | 120 | $= 2^{-120}$ (tied, $h$ even) |
| 1 | `(5, 1, 24, 18)` | `33` | $3 \cdot 11$ | 120 | $= 2^{-120}$ (tied, $h$ even) |
| 2 | `(6, 1, 24, -180)` | `65` | $5 \cdot 13$ | 144 | $= 2^{-144} < 2^{-120}$ |
| 3 | `(7, -3, 24, -172)` | `125` | $5^3$ | 168 | $< 2^{-120}$ |
| 4 | `(8, -3, 24, -18)` | `253` | $11 \cdot 23$ | **192** | $< 2^{-120}$ |
| 5 | `(8, -1, 24, 174)` | `255` | $3 \cdot 5 \cdot 17$ | **192** | $= 2^{-192} < 2^{-120}$ |
| 6 | `(8, 5, 24, -360)` | `261` | $3^2 \cdot 29$ | **192** | $< 2^{-120}$ |
| 7 | `(10, 1, 12, 174)` | `1025` | $5^2 \cdot 41$ | 120 | $= 2^{-120}$ (tied, $h$ even) |
| 8 | `(14, 15, 12, 9)` | `16399` | $23^2 \cdot 31$ | 168 | $< 2^{-120}$ |
| 9 | `(15, -9, 11, -174)` | `32759` | $17 \cdot 41 \cdot 47$ | 165 | $< 2^{-120}$ |
| 10 | `(15, 31, 12, 180)` | `32799` | $3 \cdot 13 \cdot 29^2$ | 180 | $< 2^{-120}$ |
| 11 | `(16, 29, 11, 174)` | `65565` | $3^2 \cdot 5 \cdot 31 \cdot 47$ | 176 | $< 2^{-120}$ |

**Verified facts (`[GF-249.1]`, `[GF-249/250.2]`):**
1. **Fixed finite 10-prime support:** Every odd numerator $2^{k_i} + j_i$ is supported on the fixed 10-prime set
   $$
   S_{12} = \{3, 5, 11, 13, 17, 23, 29, 31, 41, 47\}.
   $$
2. **Exact product = 2:** Both by direct `Fraction` multiplication and by exact prime-exponent summation ($\sum (-a_i k_i) = 1$ at $p = 2$, and $\sum a_i v_p(2^{k_i} + j_i) = 0$ for all $p \in S_{12}$), $\prod_{i=0}^{11} (1 + x_i)^{a_i} = 2$. Since every $1 + x_i \ge 31/32 > 0$, taking real logarithms gives $\sum_{i=0}^{11} a_i \log(1 + x_i) = \log 2$ (kernel-verified in `twelve_node_dyadic_product`, `twelve_node_log_identity`).
3. **No nonempty product-one subset:** Direct full enumeration of all $2^{12} - 1 = 4095$ nonempty subsets in prime-exponent space confirms **zero** nonempty subsets satisfy $\prod_{i \in U} (1 + x_i)^{a_i} = 1$ (`[GF-249.1]`).
4. **Complete prime-band cancellation on $12n < p \le 24n$:**
   - First-moment cancellation on $h_i = 24$ ($i = 0, \dots, 6$): $256 \sum_{h_i = 24} a_i x_i = 1464 + 144 - 720 + 1032 + 54 - 174 - 1800 = 0$.
   - Next band ($11n < p \le 12n$): $R(12) = \sum_{i=0}^{11} a_i \ell_{\lfloor h_i / 12 \rfloor}(x_i) = 18573/32768 \ne 0$.
   - For any odd prime $p$ with $12n < p \le 24n$ ($n \ge 1$), automatically $p \ge 13 \implies 24n < 2p < p^2$, so `fermat_prime_band_multicutoff` applies without any further threshold on $n$, yielding $p S_n \equiv R(p/n) = 0 \pmod p$ and hence $p \nmid \operatorname{den}(S_n)$ (kernel-verified in `twelve_node_cancelled_band`, `twelve_node_prime_band_cancellation`). Independently checked directly on full reduced prefixes $S_1, \dots, S_8$: all 90 odd primes in $(12n, 24n]$ vanish from $\operatorname{den}(S_n)$ and all 181 Fermat congruences ($\sqrt{24n} < p \le 24n$) pass (`[GF-249/250.2]`).

**Audit check on Lean formalization (`GF-249`):** All 11 declarations in `NormalityChecker/ArithmeticSynthesis.lean` (lines 927–1168) were read line by line; zero `sorry`, zero custom axioms. One minor formalization observation: `twelve_node_schedule_certificate` certifies $|x_i|^{h_i} \le 2^{-120}$ and positivity of $\sum \frac{a_i x_i}{h_i(1+x_i)}$ over the tied nodes $\{0, 1, 7\}$, while evenness of $h_i \in \{24, 24, 12\}$ on the tied set (needed for the asymptotic non-oscillation of $(-1)^{h_i n} x_i^{h_i n}$) is checked by direct inspection and in Python (`[GF-249/250.2]`). **Verdict on `GF-249`: sound.**

---

### 2.2 Passage to limsup full odd rate $1/10$ and shifted binary depth $3/5$ (`GF-250`)

1. **Exact surviving length $\alpha = 12$ and genuine limit $\lim_{n \to \infty} \frac{\log q_n}{n} = 12$:**
   - For $t > 24$: $R(t) = 0$. For $12 < t \le 24$: $R(t) = 0$. For $11 < t \le 12$: $R(t) = 18573/32768 > 0$.
   - For $0 < t \le 11$: $\lfloor h_i / t \rfloor \ge \lfloor h_i / 11 \rfloor =: m_i'$, and $\sum_{i=0}^{11} |a_i| |x_i|^{m_i'+1}/(1 - |x_i|) < 1/2 < \log 2$ (verified in `[GF-249/250.2]`), so $R(t) > 0$ throughout $(0, 11]$. Thus $\{t > 0 : R(t) \ne 0\} = (0, 12]$ has exact Lebesgue measure $12$.
   - Because all $a_i \in \mathbb{Z}$ and all $\operatorname{den}(x_i) = 2^{k_i}$, every odd prime is good. For any $\varepsilon \in (0, 12)$, on $(\varepsilon, 12]$ the function $R(t)$ takes finitely many nonzero rational values, excluding only finitely many numerator primes; primes $\le \varepsilon n$ contribute at most $\vartheta(\varepsilon n) + O(\sqrt{n}\log n)$ via $\operatorname{lcm}(1, \dots, 24n)$. Applying the Prime Number Theorem (**External input**) and letting $\varepsilon \downarrow 0$ yields the genuine limit $\lim_{n \to \infty} (\log q_n)/n = 12$.
2. **Exact actual precision slope $\kappa = 120$:**
   Integrating the finite geometric remainder by parts once gives
   $$
   \log(1 + x) - \ell_{hn}(x) = (-1)^{hn}\int_0^x \frac{t^{hn}}{1+t}\,dt = \frac{(-1)^{hn} x^{hn+1}}{hn(1+x)}\left(1 + O_x\left(\frac{1}{n}\right)\right).
   $$
   Only $i \in \{0, 1, 7\}$ attain $\max_i |x_i|^{h_i} = 2^{-120}$. All three have even $h_i \in \{24, 24, 12\}$, so $(-1)^{h_i n} x_i^{h_i n} = 2^{-120 n}$ with no parity oscillation, and their combined leading coefficient is strictly positive:
   $$
   C_{\text{lead}} = \frac{61}{248} + \frac{1}{44} + \frac{29}{2050} > \frac{1}{4}.
   $$
   All other nodes decay as $O(r_0^n)$ with $r_0 < 2^{-120}$. Hence $-\log_2|\log 2 - S_n| = 120 n + \log_2 n + O(1)$, giving exact actual precision slope $\kappa = 120$ and exact full odd rate $\lim_{n \to \infty} \frac{\log q_n}{120 n} = \frac{12}{120} = \frac{1}{10}$ nats/bit.
3. **Exact shifted binary depth limsup $3/5$ (G4 reconstruction):**
   - Upper bound: for all $n \ge 1$, $d_2(n) = v_2(\operatorname{den}\, S_n) \le \max_i(k_i h_i) n + \lfloor \log_2(24n) \rfloor = 192 n + O(\log n)$.
   - Lower bound via G4: $K_2 = 192$ is attained at $i \in \{4, 5, 6\}$ ($k_i = 8, h_i = 24$, odd $j_i \in \{-3, -1, 5\}$) with nonzero endpoint coefficient $C_2 = \frac{-18 + 174 - 360}{24} = -\frac{17}{2}$ ($v_2(C_2) = -1$). Along $n_j = 2^{j+1}$ ($j \ge 1$):
     - Normalized endpoint terms $n_j 2^{192 n_j} \cdot (-a_i (-x_i)^{24 n_j}/(24 n_j)) = -(a_i/24)(j_i^{24})^{n_j} \to -a_i/24$ in $\mathbb{Q}_2$ (since $j_i$ odd $\implies j_i^{24} \equiv 1 \pmod{2^5}$, so by LTE $(j_i^{24})^{2^{j+1}} \equiv 1 \pmod{2^{j+6}}$). Hence the endpoint sum converges to $-C_2 = 17/2$ with valuation $-1$.
     - Earlier terms $r = 24 n_j - v$ of maximizing nodes have normalized valuation $v_2(n_j) + v_2(a_i) + 8v - v_2(24 n_j - v)$, which is $\ge j + 1 + v_2(a_i) + 7v \to \infty$ for $1 \le v < 2^{j+1}$ (since $v_2(24 n_j - v) = v_2(v) < v$) and $\ge 8 \cdot 2^{j+1} - O(j) \to \infty$ for $v \ge 2^{j+1}$.
     - Non-maximizing nodes ($k_i h_i \le 180$) have normalized valuation $\ge 12 n_j - O(j) \to \infty$.
     - By the ultrametric inequality, $v_2(n_j 2^{192 n_j} S_{n_j}) = v_2(C_2) = -1$, so $d_2(n_j) = 192 n_j + v_2(n_j) - v_2(C_2) = 192 n_j + v_2(n_j) + 1$ for all large $j$ (in fact verified directly to hold already at $n = 2, 4, 8, 16$ in `[GF-249/250.2]`!).
   - Shifting by $P_n = 120 n$ yields $\limsup_{n \to \infty} \frac{d_2(n) - 120 n}{120 n} = \frac{192 - 120}{120} = \frac{3}{5}$.
4. **Gaussian realization check (line 82):** Pairing powers gives $\ell_{2m}(iz) + \ell_{2m}(-iz) = \sum_{s=1}^m (-1)^{2s-1}\frac{2(-1)^s z^{2s}}{2s} = \sum_{s=1}^m (-1)^{s-1}\frac{(z^2)^s}{s} = \ell_m(z^2)$ identically (verified in `[GF-249/250.2]`), so replacing $1/1024$ by $i/32, -i/32$ with weight $174$ and cutoff $24n$ leaves every rational prefix unchanged.

**Verdict: sound.**

---

### 2.3 Fixed-node lexicographic schedule optimality (real clearing depth & rational reduced depth)

Fix the 12 weighted nodes $(x_i, a_i)$ and normalize positive real schedules $\lambda \in \mathbb{R}_{>0}^{12}$ by $\Pi(\lambda) = \min_i \lambda_i \log_2(1/|x_i|) = 1$.

1. **Lower bound $\alpha(\lambda) \ge 1/10$ over all positive real schedules:**
   For every $t \in (0, 1/10]$, $\lfloor \lambda_i / t \rfloor \ge \lfloor 10/\log_2(1/|x_i|) \rfloor =: m_i$, characterized equivalently by $2^{10}|x_i|^{m_i} \ge 1 > 2^{10}|x_i|^{m_i+1}$, giving $m = (2, 2, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0)$. The exact rational remainder majorant satisfies $\sum_i |a_i| |x_i|^{m_i+1}/((m_i+1)(1-|x_i|)) < 1/2 < \log 2$ (and even without $1/(m_i+1)$ is $< 3/5 < \log 2$, kernel-verified in `twelve_node_short_band_tail` and `twelve_node_short_band_positive`). Hence $R(t) > 0$ on all of $(0, 1/10]$, forcing full odd rate $\alpha(\lambda) \ge 1/10$.
2. **Lexicographic clearing-depth lower bound $\max_i k_i \lambda_i - 1 \ge 3/5$ when $\alpha(\lambda) = 1/10$:**
   Suppose $\alpha(\lambda) = 1/10$ and $\max_i k_i \lambda_i < 8/5$. Let $L = \max_i \lambda_i$ and $S = \{i : \lambda_i = L\} \ne \emptyset$. Since $|x_0| = 2^{-5}$ and $\Pi(\lambda) = 1$, $L \ge \lambda_0 \ge 1/5$. Every $i \in S$ therefore satisfies $k_i < (8/5)/L \le 8$, so $S \subseteq \{0, 1, 2, 3\}$. On the nonempty open interval $I = (\max(1/10, L/2, \max_{i \notin S} \lambda_i), L) \subset (1/10, \infty)$, every $i \in S$ has $\lfloor \lambda_i / t \rfloor = 1$ and every $i \notin S$ has $\lfloor \lambda_i / t \rfloor = 0$, so $R(t) = \sum_{i \in S} a_i x_i$. Scaling by $128$ yields $\{732, 72, -360, 516\}$, whose 15 nonempty subset sums are all nonzero (`shallow_longest_tie_nonzero`, `[GF-250.3]`). Hence $R(t) \ne 0$ on $I$, giving $\alpha(\lambda) \ge 1/10 + |I| > 1/10$, contradiction!
3. **Extension to actual reduced depth and actual guaranteed precision over all positive rational schedules $\lambda_i = h_i / H$:**
   We independently reconstructed both directions on the integer-schedule subsequence $N = Hn$:
   - Collect the increment $S_{Hn} - S_{H(n-1)} = -\sum_\beta \beta^n f_\beta(n)$ by distinct rational bases $\beta = (-x_i)^{h_i}$, where $f_\beta(n) = \sum_{i \in G_\beta} a_i \sum_{j=0}^{h_i - 1} (-x_i)^{-j}/(h_i n - j) \in \mathbb{Q}(n)$.
   - **No group vanishes:** If $f_\beta \equiv 0$, telescoping from $n = 0$ gives $\sum_{i \in G_\beta} a_i \ell_{h_i n}(x_i) = 0$ for all $n \ge 0$, and sending $n \to \infty$ yields $\prod_{i \in G_\beta} (1 + x_i)^{a_i} = 1$, which is **impossible** because zero of the 4095 nonempty subsets of the 12 nodes have product $1$ (`[GF-249.1]`).
   - **Exact guaranteed actual precision slope $\kappa_{\text{act}}(\lambda) = \Pi(\lambda)$:** Termwise tails give $\kappa_{\text{act}}(\lambda) \ge \Pi(\lambda)$. Conversely, letting $R = \max_i |\beta_i| = 2^{-H\Pi(\lambda)}$, at least one parity of $n$ has a nonzero rational-function coefficient $f_{+R}(n) \pm f_{-R}(n) \not\equiv 0$ (otherwise $f_{+R} \equiv f_{-R} \equiv 0$, impossible), forcing $|S_{Hn} - S_{H(n-1)}| \ge c n^{-M} R^n$ for large $n$ of that parity, hence $\max(|\log 2 - S_{Hn}|, |\log 2 - S_{H(n-1)}|) \ge \frac{c}{2} n^{-M} R^n$, which forces $\kappa_{\text{act}}(\lambda) \le \liminf_{n \to \infty} \frac{-\log_2|\log 2 - S_{Hn}|}{Hn} \le \Pi(\lambda)$.
   - **Exact reduced binary depth limsup $D_{2,\text{red}}(\lambda) = \max_i k_i \lambda_i$:** Termwise bounds hold on all residue classes mod $H$, giving $D_{2,\text{red}}(\lambda) \le \max_i k_i \lambda_i$. Conversely, we re-proved the Phase 40 **Dominant Aggregate Lemma** from scratch at $l = 2$: setting $K = \max_i k_i h_i$, the maximal-depth aggregate $U(n) = \sum_{v_2(\beta) = -K} f_\beta(n) (2^K \beta)^n$ has distinct $2$-adic unit bases $u_\beta = 2^K \beta$ and nonzero rational coefficients; grouping by $|u_\beta|$ on a parity where the largest modulus survives produces an integer $n_0$ away from all poles with $U(n_0) \ne 0$ and finite valuation $c = v_2(U(n_0))$. Choosing $A > c + 2\max_\beta v_2(Q_\beta(n_0)) + 1$ (controlling $f_\beta(n) - f_\beta(n_0)$) and $B > c - \min_{f_\beta(n_0)\ne 0} v_2(f_\beta(n_0))$ (controlling $u_\beta^{n - n_0} - 1$ via Euler's theorem mod $2^B$), along the arithmetic progression $n = n_0 + m \cdot 2^{\max(A, B-1)}$ we obtain $v_2(U(n)) = c$ constantly while non-maximal bases have valuation $\ge n - O(\log n) \to \infty$. Ultrametricity yields $\max(v_2(\operatorname{den}\, S_{Hn}), v_2(\operatorname{den}\, S_{H(n-1)})) \ge K n - c$, giving $D_{2,\text{red}}(\lambda) \ge \limsup_{n \to \infty} \frac{v_2(\operatorname{den}\, S_{Hn})}{Hn} \ge K/H = \max_i k_i \lambda_i$.

   Notice why `w1-log-frontiers-rays-astra.md` line 55 carefully restricts reduced-depth optimality to **rational schedules** while claiming clearing-depth optimality over **all positive real schedules**: the periodic increment expansion $S_{Hn} - S_{H(n-1)} = -\sum \beta^n f_\beta(n)$ requires a common rational period $H$.

**Audit check:** Every inequality direction ($\liminf$ vs $\limsup$ on subsequences) is checked and exact. **Verdict: sound.**

---

### 2.4 Combined shifted log-denominator rate vs `CC-01`

Because $\frac{\log q_n}{120 n} \to \frac{1}{10}$ is a **genuine limit** (not merely a limsup), the limsup of the combined shifted log-denominator rate $\frac{\log(q_n \cdot 2^{\max(0, d_2(n) - 120 n)})}{120 n}$ equals the exact sum
$$
\frac{1}{10} + \frac{3}{5}\ln 2.
$$
Comparing with `CC-01` ($\ln 2 = \ln(1 + 1/8) - 2\ln(1 - 1/4)$, exponent schedule $\lambda = (1/3, 1/2)$, odd rate $1/2$, shifted binary depth $0$, combined rate $1/2$):
$$
\frac{1}{10} + \frac{3}{5}\ln 2 > \frac{1}{2} \iff 3\ln 2 > 2 \iff 8 > e^2 \quad (e^2 < 7.39 < 8).
$$
Using certified exact rational brackets for $\ln 2$ (`[GF-250.3]`):
$$
\frac{1}{2} = 0.5 < 0.5158883083 < \frac{1}{10} + \frac{3}{5}\ln 2 < 0.5158883084 < 0.581 < \text{6-node combined} < 0.659 < \text{4-node combined}.
$$
Thus the 12-node identity strictly improves the 4-node and 6-node identities in both individual coordinates and combined rate, while remaining $\approx 0.015888$ nats/bit above `CC-01` in combined shifted log-denominator rate. **Verdict: sound.**

---

### 2.5 Audit of G5 (`w1-log-frontiers-rays-astra.md`) vs `BA-122` (`docs/atlas/barriers.toml`)

**1. Audit of G5 in `w1-log-frontiers-rays-astra.md` (lines 96–113): `sound`.**
We verified BOTH theorems of G5 from scratch:
- **G5 Part A (growing fixed-$S$ clearing-budget theorem, lines 98–107):**
  - *Hypotheses:* Fixed finite prime set $S$; at each $P \to \infty$, distinct reduced dyadic nodes $x_i = j_i/2^{k_i}$ ($|x_i| < 1$, odd numerators $u_i = 2^{k_i} + j_i$ all $S$-smooth), nonzero rational coefficients $a_i$ with uniform log-height $o(P)$, and **both termwise budgets** $\min_i M_i \log_2(1/|x_i|) \ge (1 - o(1))P$ and **$\max_i k_i M_i \le (1 + o(1)) P$** (vanishing shifted clearing depth!).
  - *Proof:* $u_i < 2^{k_i + 1}$ forces all prime exponents of $u_i$ to be $O_S(k_i + 1)$, and $u_i$ odd forces $\log(u_i / 2^{k_i}) \ne 0$. Matveev's theorem (**External input**) gives $|\log(1 + x_i)| \gg_S (k_i + 1)^{-C_S}$, hence $|x_i| \gg_S (k_i + 1)^{-C_S}$ and $\log_2(1/|x_i|) = O_S(1 + \log(k_i + 1))$. The two budgets force $\log_2(1/|x_i|)/k_i \ge 1 - o(1)$, confining $k_i \le K(S)$ to a fixed finite set $\mathcal{N}(S)$ (which also bounds the number of nodes by $O_S(1)$!). For $|j_i| \ge 3$ on this finite set, $1 - (\log_2|j_i|)/k_i \le 1 - (\log_2 3)/K(S) < 1$, so eventually every active node has $|j_i| = 1$ ($x_i = \pm 2^{-k_i}$) and $M_i/P = 1/k_i + o(1)$ uniformly.
  - Outside fixed small neighborhoods (total measure $< \eta$) of the finitely many breakpoints $\frac{1}{km} \in [\varepsilon, 1]$, we have exact floor agreement $\lfloor M_i / p \rfloor = \lfloor 1/(k_i t) \rfloor$. Using the exact finite pairing identity $\ell_h(2^{-k}) = -\ell_h(-2^{-k}) + \ell_{\lfloor h/2 \rfloor}(-2^{-2k})$ and $\lfloor \lfloor 1/(kt) \rfloor / 2 \rfloor = \lfloor 1/(2kt) \rfloor$ (verified in `[BA-122.4]`), expanding into $L_u = \log(1 - 2^{-u})$ reduces the identity via E40-3 (Zsigmondy, **External input**) to the 1-parameter affine line $c_1 = c - 1, c_2 = -2c, c_3 = -c, c_6 = c$ with aligned band value $T_{\lfloor 1/t \rfloor}(c)$. If $c \ne 1$, $T_1(c) = (1 - c)/2 \ne 0$ survives on $(1/2, 1]$ away from the neighborhoods (and has numerator log-height $o(P)$ since $c = c_6$ is a linear combination of $O_S(1)$ coefficients $a_i$ of log-height $o(P)$, while all denominator primes of $a_i$ also have total log-mass $o(P)$). If $c = 1$, $T_h(1) = B_h > 0$ for all $h \ge 2$ survives on $[\varepsilon, 1/2]$. Sending $\varepsilon, \eta \downarrow 0$ gives $\liminf \log q_P / P \ge 1/2$, sharp at `CC-01`.
- **G5 Part B (reduced-depth sequence of fixed linear schedules, lines 109–113):**
  - *Hypotheses:* Sequence of fixed identities over one fixed finite $S$ (unbounded number of nodes and unbounded coefficient heights permitted), sending $n \to \infty$ first at each fixed identity, with **actual reduced shifted binary depth limsup $\delta_m \to 0$**.
  - *Proof:* Deleting every identically-zero collected-base group $G_\beta$ leaves $S_n^{(m)}$ (hence $\kappa_m, \delta_m, \rho_m$) identically unchanged and leaves $\sum a_i \log(1 + x_i) = \log 2$ intact. On the surviving nodes, the Dominant Aggregate Lemma and real-base parity argument yield $\kappa_m = \min_i h_i \log_2(1/|x_i|)$ and $\delta_m = \frac{\max_i k_i h_i}{\kappa_m} - 1 \to 0$. Applying Part A's Matveev + E40-3 argument to $\lambda_i^{(m)} = h_i^{(m)}/\kappa_m$ requires no height bound because fixed coefficient/numerator primes disappear in the inner $n \to \infty$ limit. Hence $\liminf_{m \to \infty} \rho_m \ge 1/2$.

**2. SUBSTANTIVE GAP FOUND in `BA-122` (`docs/atlas/barriers.toml` lines 1974–1988, echoed in `w2-synthesis-literature-sonnet.md` lines 68, 180):**
When G5 was transcribed into `docs/atlas/barriers.toml` as `BA-122`, **the load-bearing vanishing-shifted-depth hypothesis ($\max_i k_i M_i \le (1+o(1))P$ / $\delta_m \to 0$) was omitted**, and the 12-node identity was misclassified as a "non-fixed-$S$" / "growing prime set" bypass! Specifically:
- Current `BA-122` `statement`:
  > `"For fixed-S searches of growing order, a Matveev-type linear-forms-in-logarithms lower bound gives liminf log q_P / P ≥ 1/2, and the bound is sharp via the CC-01 identities. Hence rates below 1/2 require either a growing prime set or a non-multiplicative mechanism, as in the twelve-node identity with rate 1/10."`
- **Why this statement is FALSE as written (two explicit counterexamples verified in `[BA-122.4]` and `[GF-249.1]`):**
  1. Over the **fixed 2-prime set $S = \{3, 5\}$**, the Phase 40 three-node multiplicative identity $3\ln(9/8) - 6\ln(15/16) + 2\ln(125/128) = \ln 2$ has exact full odd rate $\hat{\rho} = 1/3 < 1/2$ (every $R(t) > 1/2 > 0$ on $(0, 1/3]$), bypassing G5 solely by paying positive shifted binary depth $\delta = \frac{7}{7 - \log_2 3} - 1 > 0.29 > 0$.
  2. The **twelve-node identity of `GF-249` itself** is a fixed-$S$ multiplicative identity over the fixed 10-prime set $S_{12} = \{3, 5, 11, 13, 17, 23, 29, 31, 41, 47\}$! It achieves odd rate $1/10 < 1/2$ **not** because $S$ grows or because it uses a non-multiplicative mechanism, but because it pays **positive shifted binary depth $\delta = 3/5 > 0$** ($\max_i k_i h_i / \kappa = 192/120 = 8/5 > 1$).
- **Secondary defect in `BA-122` `bypass_conditions`:** Listing `"effective Baker-type bounds with better constants for the actual nodes"` as a bypass condition is inverted — sharper Matveev/Baker constants tighten the finite cutoff $K(S)$ and strengthen G5 rather than bypassing $\liminf \ge 1/2$.

### 2.6 Concrete drop-in repairs for Reconstruction #2 (for Coordinator integration; NOT applied here)

1. **`docs/atlas/barriers.toml` (`BA-122`, lines 1974–1988):**
   - `name`: `"Fixed-S vanishing-shifted-depth barrier: fixed-S dyadic logarithm identities with vanishing shifted binary depth have odd rate at least 1/2"`
   - `target_property`: `"Prime-band odd-denominator rates below 1/2 simultaneously with vanishing shifted binary depth (max k_i M_i ≤ (1 + o(1)) P or δ_m → 0) over a fixed finite prime set S."`
   - `blocked_mechanism`: `"Fixed-S dyadic multiplicative-relation searches with vanishing shifted binary depth (clearing budget max k_i M_i ≤ (1 + o(1)) P and o(P) coefficient log-height, or sequences of fixed linear schedules with reduced shifted depth δ_m → 0)."`
   - `statement`: `"For dyadic logarithm identities over a fixed finite prime set S with vanishing shifted binary depth—either growing-parameter families with termwise budgets min M_i log₂(1/|x_i|) ≥ (1 − o(1)) P, max k_i M_i ≤ (1 + o(1)) P and uniform coefficient log-height o(P), or sequences of fixed linear schedules with actual reduced shifted binary depth δ_m → 0 (sending n → ∞ first)—Matveev's linear-forms bound and E40-3 (Zsigmondy) force liminf log q_P / P ≥ 1/2, sharp via CC-01. Without the vanishing-shifted-depth hypothesis, fixed-S identities readily beat 1/2 (e.g., S = {3, 5} attains 1/3 at δ > 0.29, and the twelve-node identity of GF-249 over fixed S₁₂ = {3, 5, 11, 13, 17, 23, 29, 31, 41, 47} attains 1/10 at δ = 3/5)."`
   - `bypass_conditions`: `"Allowing positive shifted binary depth δ > 0 (as in the S = {3, 5} identity at rate 1/3 and the twelve-node fixed-S₁₂ identity of GF-249 at rate 1/10, δ = 3/5), growing the prime support S = S(P), or achieving non-clearing reduced-depth cancellation along a single uncontrolled diagonal sequence with changing coefficients."`
   - `lean_scope`: `"none (Paper proof with External inputs: Matveev linear forms in logarithms, Zsigmondy's theorem via E40-3, and prime number theorem)"`
2. **`docs/registry/GF.toml` (`GF-250`, lines 3662–3665, minor text repairs):**
   - Preserve the exact schedule-class split from `w1-log-frontiers-rays-astra.md` line 55: lexicographic optimum `(1/10, 3/5)` in `(full odd rate, shifted clearing depth)` over positive real schedules, and in `(full odd rate, shifted reduced depth)` over positive rational schedules.
   - Separate the benchmarks: `1/10 < 3/20 < 5/32` and `3/5 < 5/8 < 3/4`, where `(3/20, 5/8)` are the Phase 41 six-node bounds and `(5/32, 3/4)` are the Phase 40 four-node bounds.
   - Replace `"Simultaneous local slopes at one prefix are governed by the same band equations"` with `"Simultaneous local slopes at one prefix are realized along n_j = C (∏ l)^j under the G4 endpoint condition C_l = Σ_{−h_i v_l(x_i)=K_l} a_i/h_i ≠ 0."`

---

## 3. Reusable Manuscript-Readiness Notes for Candidate H (Positive Arithmetic Partitions)

The independent reconstruction above directly clears the main mathematical bottleneck flagged in [`papers/CANDIDATES.md`](../../papers/CANDIDATES.md) (*"Ready for specialist review once a human checks the subpower bank lemma's Fourier/minors step and DdSH hypotheses"* — noting again that this cross-provider AI audit does **not** replace human specialist review, but provides a clean, referee-proof blueprint for drafting Candidate H):

1. **Zero-external-input architectural highlight:** Structure Candidate H so that **Theorem 1 (Subpower Bank Lemma)** and **Theorem 2 (Global Partition with $M_N \le N\exp((2\log 2 + o(1))\log N/\log\log N)$)** are presented as **100% elementary, self-contained theorems** (no Weil bounds, no Dias da Silva–Hamidoune, no PNT, no Mahler measure). Specifically:
   - Use the Wave III parameters directly ($C > 2\log 2$, $\alpha \in (\frac{\log 2}{C}, \frac{1}{2})$, uniform **$K = 2$**, $r = \lceil 2l \rceil$, $d = \lceil l^3 \rceil$, odd $J = 8(d+r+1)+1$, odd $k \in [H/J, 5H/(4J)]$) so one unified 2-page proof proves **both** banks $\{B^m/m\}$ and $\{B^{(m-1)/2}/m\}$ simultaneously and yields the sharp $2\log 2$ coefficient on the first pass (mentioning Wave I's `60` only as historical/exposition context if desired, or superseding it directly).
   - Keep the **elementary Lagrange interpolation bound** at $d + 1$ nonzeros of $P$ in $\{0, \dots, 2d\}$ (zero dependence on Gelfond/Mahler inequalities), and the **elementary prime-split divisor bound** at $T = L/l^3$ using only $\pi(T) \le T$ (zero dependence on PNT/Chebyshev).
2. **Make the four key subtle steps crystal-clear to prevent referee pushback:**
   - **Uniformity in $B$ and small multiplicative order ($B = \pm 1$):** Highlight explicitly why $v = J k y_{Jk}$ resolves both extremes simultaneously: when $\mathrm{ord}_p(B)$ is large, Hankel minors + Bézout force few $R$'s ($\exp(o(L/l))$); when $\mathrm{ord}_p(B)$ is small (even $B = 1$), $k \mid v$ with $v$ in $\le 2$ residue classes mod $p$ and $|v| \le \frac{5}{4} p H^{1-\alpha}$ still controls the count of $k$ via $\tau(|v|)$ because $t \in \mathbb{F}_p^\times$ is fixed globally across all $k$.
   - **Exact Bézout shift accounting:** State explicitly $\deg U \le q - 1 \le r - 2$ and $\deg V \le m - 1 \le d - 1$, giving maximum accessed $z$-index $d + r - 2 \le d + r$ (a clean slack of $2$).
   - **Exact factor-of-8 marker spacing:** Display the one-line proof $m(8u) = 8m(u)$ for $m(u) = 2^{\lfloor \log_2 u \rfloor + 1}$ so the referee immediately sees why $m_{8X} \ge 8 m_X$ and at least two powers of two in $(X/8, X]$ remain unused at every stage.
   - **Effective vs non-effective sentinel window constant $C_0$:** For $\log 2$ ($\ell = 2$), W1-A's two-doubling sentinel bank gives the explicit uniform constant $C_0 = 4$ (and explicit deadline $M_N \le 64 N H(8N)$ for all $N \ge 1$). For general odd radix prime $\ell$ (e.g. $\ell = 3$ in radix 6), note whether $C_0 = \max(2\ell, \max_{h(p)=p} \ell^{p-1})$ is kept (shortest proof, non-effective until $p_0(C)$ is quantified) or replaced by a multi-ray $\ell$-free odd-multiplier sentinel bank (giving an explicit $C_0$ independent of $p_{\max}$).
3. **Carry bound sharpening:** Note as a free corollary of Wave III's $2\log 2$ bound that the incoming prefix carry in W1-A §5 improves from $C_t = o(\log t)$ to $C_t = O(\log t / \log\log t)$.
4. **Clean separation of external inputs in Candidate H's dependency table:**
   - *Zero external inputs:* $16 N^2$ (`GF-232`), subpower bank lemma & $N \exp((2\log 2 + o(1))\log N / \log\log N)$ partitions for $\log 2$, `BC-10`, `BC-24`, `BC-25`, $\log 3$, $\log 10$ (`GF-245` upper bounds), and kernel-verified algebraic cores (`dyadic_fermat_self_similarity`, `group_binary_depth_*`, `unfinished_odd_denominator`, `factorial_*_prime_support`).
   - *External input — PNT (de la Vallée Poussin):* lower bounds $N(\log_2 N - 2\log_2\log_2 N - O(1))$ and native $2N(\log_2 N - 2\log_2\log_2 N - O(1))$, and unfinished-denominator `0.72 N` conservation (`GF-248`, `BA-121`).
   - *External input — Dias da Silva–Hamidoune (1994):* ONLY the $64 N^{3/2} + 64 N$ route and counting-only $2\sqrt{p}$ method comparison (`GF-246`, `BA-119`).
   - *External input — Chebyshev $\pi(x) \gg x/\log x$:* ONLY the $s \ge 2$ higher-polylogarithm $O_{b,s}(N^{s+2})$ polynomial bank (W1-A §3).
   - *External input — Størmer (1897) / Lehmer (1964):* factorial impossibility in general radix $b \ge 3$ (`GF-247`, `BA-120`; elementary for $b = 2$) and standalone fixed-support limitations for BBP/harmonic rows.
5. **Explicit finite-sentinel data table for Candidate H:** Our exact replay (`[GF-245.3]`, `[GF-245.7]`) provides clean small-prime tables (Bank 1 sentinels $\{3, 5, 7, 11, 13\}$ through $p \le 151$; Bank 2 odd sentinels $\{3, 5, 7, 11, 13, 17, 19, 23, 29\}$ through $p \le 151$; exact $(p-1)$-lift radix-6 certificates for both `BC-10` and `BC-25` at $X = 5, 11$), clearly labelled **Finite certificate** only.

---

## 4. Exact Verification Receipt

Running `python -B scripts/phase42_audit_bank_log_gemini.py` (with assertions enabled) exits with status `0` and produces:

- `[AUDIT]` Zero-float AST audit passed on `11,130` AST nodes (`0` float/complex literals, `0` true divisions, `0` infix powers, `0` `math`/`float` imports or calls; `10/10` negative traps caught).
- `[GF-245.1]` Certified $\sin(\pi u) \ge 2u$ and $|\cos(\pi u)| \le \exp(-2u^2)$ on `101` rational grid points (endpoints exact, `99` interior points strict).
- `[GF-245.2]` Direct missing-target Fourier $L^1 \ge 1$ and quadratic concentration $\sum (y_m/p)^2 \le \frac{1}{2}\log(p-1)$ verified across `279` missing-target instances on primes $11 \le p \le 41$ for both banks.
- `[GF-245.3]` Exact universal minimum widths through $p = 151$ (`35` odd primes): Bank 1 sentinels `[3, 5, 7, 11, 13]` (max non-sentinel `12`); Bank 2 (odd) sentinels `[3, 5, 7, 11, 13, 17, 19, 23, 29]` (max non-sentinel `21`).
- `[GF-245.4]` Exact Hankel minor $p^{r-1} \mid \det A$ and unimodular column-reduction verified on `720` minors, plus `360` quadratic $v$-congruences across $p \in \{101, 257, 1009, 10007\}$, $B \in \{1, p-1, 2, 3, 5\}$, both banks.
- `[GF-245.5]` Exact Lagrange interpolation factor-height bounds and Bézout shift degree bounds ($\deg U \le q - 1$, $\deg V \le m - 1$) verified.
- `[GF-245.6]` Wave I (`41 + 4 ln 2 < 60`) and Wave III ($C = 14/10 > 2\ln 2$, $\alpha = 499/1000$, $K = 2$, $(1-\alpha)C + \ln 2 < C$) parameter inequalities and exact prime-split divisor bounds on highly composite numbers through `720,720` verified.
- `[GF-245.7]` Exact marker scaling $m(8u) = 8m(u)$ ($1 \le u < 2000$), `BC-25` dyadic dissection ($n \le 300$), `BC-24` ternary dissection & $p=2$ sentinel lift ($j < 150$), $s = 3$ rational-argument failure ($I_2 = \{2, 4, 8\}$, depth `2`), and exact $(p-1)$-lift radix-6 completions for both `BC-10` (`[(5, 4, 45), (11, 8, 24057)]`) and `BC-25` (`[(5, 4, 45), (11, 7, 24057)]`) verified.
- `[GF-249.1]` 12-node exact product `= 2`, exact fixed 10-prime support $S_{12} = [3, 5, 11, 13, 17, 23, 29, 31, 41, 47]$, and brute-force check confirming `0/4095` nonempty subsets have product `1`.
- `[GF-249/250.2]` `90` cancelled band primes on $12n < p \le 24n$ and `181` Fermat congruences verified across $n = 1 \dots 8$; short-band tail bounds (`< 1/2` with $1/(m+1)$, `< 3/5` without), `G4` exact $d_2(n) = 192n + v_2(n) + 1$ verified directly at $n = 2, 4, 8, 16$; Gaussian conjugate identity $\ell_{2m}(iz) + \ell_{2m}(-iz) = \ell_m(z^2)$ verified.
- `[GF-250.3]` All `15` nonempty subsets of `{732, 72, -360, 516}` nonzero; perturbed schedule test ($h_4=h_5=h_6=23$) jumps odd rate from `1/10` to `>= 13/120`; exact rational brackets certify `CC-01 (0.5) < 12-node (0.5158883083..0.5158883084) < 6-node (>0.581) < 4-node (>0.659)`.
- `[BA-122.4]` Exact E40-3 finite pairing identity, cyclotomic line $T_1(c), T_2(c), T_3(c)$ and `CC-01` positivity, nonzero dominant collected rational function $f_{2^{-120}}(n)$ on the 12-node schedule, and the fixed-$S = \{3, 5\}$ counterexample (exact odd rate `1/3 < 1/2` at shifted depth `> 0.29`) confirming that `BA-122` requires the vanishing-shifted-depth hypothesis.
