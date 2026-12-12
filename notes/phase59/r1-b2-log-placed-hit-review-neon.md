# R1-B2-LogPlacedHit-Neon · Cross-provider review of W1-B2-LogPlacedHit

**Verdict: Accept with minor fixes.**

Audited [notes/phase59/w1-b2-log-placed-hit-astra.md](w1-b2-log-placed-hit-astra.md) and [scripts/phase59_w1_b2_log_astra.py](../../scripts/phase59_w1_b2_log_astra.py) on branch `research/phase-59-classical-digit-distribution` (mathematical baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`, receipt checkout `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`).

**Summary.** Zero Critical and zero Major findings. Every core mathematical argument in §§1–4—the Stoneham clock placement (1)–(3), the carry/tail bound and exact placed-hit iff equivalence (4)–(6) with $3^h$ disjoint equal-length entry-phase intervals, the congruence counts and paired-block/Borel–Cantelli estimates (7)–(8), the exact terminal-floor disagreement characterizations (9)–(11) and agreeing-word block test (12), and the BA-268 adverse control and literal coprime-anchor veto—re-derives cleanly without gap. The standalone verifier replays byte-identically under both `python -I -B` and `python -I -B -O` with all SHA-256 hashes matching the note, passes an independent strict AST audit, and agrees with independent spot-checks (including an independent $4\operatorname{atanh}(1/7)+2\operatorname{atanh}(1/17)$ certification at $q=59{,}049$). Two minor wording/certificate-emission tightenings and four nits are recorded below. `OB-12`, $D^-(\ln 2; 4) < 1$, and infinitely many genuine fourth-label matches for literal $\ln 2$ all remain **Open**; no benchmark status changes.

**Provenance.** This is a cross-provider AI review (Gemini 4 Neon reviewing an Astra lane). Cross-provider AI review is **not** independent human peer review. It changes no evidence label, registry entry, or benchmark status. Only this review file was written.

## Exact replay & independent AST audit

Executed locally on Windows AMD64, CPython 3.13.13 (native Windows Python, not WSL), from the repository root. Both commands were captured as raw stdout/stderr bytes, and the script hash was checked before and after both runs.

| Command | Exit | Stderr bytes | Stdout bytes | Stdout SHA-256 |
| --- | --- | --- | --- | --- |
| `python -I -B scripts/phase59_w1_b2_log_astra.py` | 0 | 0 | 749 | `83ca3a5590092291466a80c4d69b837a45930332757dd9cfface95b55a21755b` |
| `python -I -B -O scripts/phase59_w1_b2_log_astra.py` | 0 | 0 | 749 | `83ca3a5590092291466a80c4d69b837a45930332757dd9cfface95b55a21755b` |

- **Script** (`scripts/phase59_w1_b2_log_astra.py`, 16,880 bytes): SHA-256 `a55021db51764af2b16d2adbd42734862f7054284af2d3c8a4e33f1e05517da0` (identical before and after runs; matches note line 175).
- **Stdout** (749 bytes, ASCII/LF, byte-identical across normal and `-O` runs): SHA-256 `83ca3a5590092291466a80c4d69b837a45930332757dd9cfface95b55a21755b` (matches note line 176).
- **Stderr** (0 bytes in both runs): SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (matches note line 177).

**Independent AST audit.** A separate AST walk of `scripts/phase59_w1_b2_log_astra.py` (independent of `safe()`) confirms:
- Zero `ast.Assert`, zero `ast.Div` (including augmented assignment), zero `float`/`complex` constants, names, or attributes.
- Imports are restricted to `ast`, `fractions.Fraction`, `math.{gcd, isqrt, lcm, prod}`, `pathlib.Path`, and `sys`; no float-producing library call (`math.log`, `math.sqrt`, etc.) or dynamic code execution (`eval`, `exec`, `compile`, `__import__`) appears. The only `getattr` calls are in `safe()` on line 22 inspecting AST node attributes `id` and `attr`.
- Every `**` expression uses nonnegative integer exponents on `int` or `Fraction`, and every `pow` call is 3-argument modular exponentiation/inversion returning `int`.
- All 8 negative probes in `main()` (`2/3`, `assert 0`, `1.0`, `1j`, `float(1)`, `complex(0)`, `x.float`, `x.complex`) are rejected while `2//3` passes.

## Findings

### Critical

None.

### Major

None.

### Minor

1. **Abstract conflates continuous entry-phase intervals with discrete numerator-residue intervals** (`notes/phase59/w1-b2-log-placed-hit-astra.md`, line 3): Line 3 states *"The exceptional numerator set consists of $3^h$ explicit intervals of equal length."* In §2, it is the **entry-phase** set $\mathcal{E}(D) \subset [0, 1)$ in (6) that consists of $3^h$ disjoint real intervals of exact equal length $3/(4K)$; the corresponding discrete **numerator-residue** set for $[k]_M$ in (7) consists of $3^h$ integer intervals whose counts are $\lfloor 3M/(4K) \rfloor$ or $\lceil 3M/(4K) \rceil$, which differ by $1$ because $M = M_\ell/q$ is odd whereas $4K = 4^{h+1} \ge 4$ is even ($4K \nmid 3M$). The body (§2, (6)–(8)) is completely exact; changing *"numerator"* to *"entry-phase"* (or *"phase"*) in line 3 removes the minor imprecision.
2. **Prose reports specific $q = 243$ literal witness shifts (`272`, `294`, `292`) verified only by count in verifier stdout** (`notes/phase59/w1-b2-log-placed-hit-astra.md`, line 160; `scripts/phase59_w1_b2_log_astra.py`, line 364): Line 160 states *"On the literal window the two guarded short hits are at 272 and 294. The latter is the zero in the shorter placed block beginning at 292."* Independent exact calculation confirms all three shift indices (`guarded = [272, 294]`; the three `(3^L, 0)` blocks in $W_{243}$ are `(246, L=2)` with `[]`, `(248, L=1)` with `[]`, and `(292, L=1)` with `[294]`, guarded by $b_{26}=0$ at shift `296`). However, `packet_fixture(243)` prints only the aggregate counts `(2, 3, 1)` rather than checking or printing `[272, 294]` and `292`. Asserting or emitting these shifts makes the prose claim directly covered by the script stdout.

### Nit

1. **Unused import `gcd`** (`scripts/phase59_w1_b2_log_astra.py`, line 5): `from math import gcd, isqrt, lcm, prod` imports `gcd`, which is unused in the script.
2. **Understated guard remark at $q = 59{,}049$** (`notes/phase59/w1-b2-log-placed-hit-astra.md`, line 162): Line 162 notes that $q = 59{,}049$ lacks a forward zero within $h$ after the terminal zero *"of its first run."* By $p = q/9$ clock periodicity, both runs share the identical post-zero lookahead `[2, 2, 2, 3, 2, 2]`, so neither run has a forward zero within $h = 6$ after its terminal zero.
3. **Scaled-distance phrasing for (11)** (`notes/phase59/w1-b2-log-placed-hit-astra.md`, line 128): Describing $r$ and $qV - r$ in (11) as *"the two signed distances from $Bf + c/q$ to an integer"* omits the common scaling factor $qV$ (the unscaled distances are $r/(qV)$ and $(qV-r)/(qV)$). Clear in context, easily sharpened.
4. **Explicit `OB-12` tag in Open summary** (`notes/phase59/w1-b2-log-placed-hit-astra.md`, lines 5, 179): The note cleanly states that infinitely many genuine fourth-label matches remain Open and no unconditional change in $D^-(\ln 2; 4)$ follows; adding an explicit note that `OB-12` remains Open would further aid benchmark traceability.

## 1. Placed-hit criterion & Stoneham clock blocks (§§1–2)

**Independent verification of (1)–(3).** For $q = 3^a \ge 9$ and $1 \le b \le a$, $q - 3^b = 3^b(3^{a-b} - 1)$ is divisible by $2 \cdot 3^{b-1} = \varphi(3^b)$ (since $3^{a-b} - 1$ is even), so $2^{q - 3^b} \equiv 1 \pmod{3^b}$ and
\[
 q 2^q s = \sum_{b=1}^a \frac{q}{3^b} 2^{q - 3^b} \equiv \sum_{b=1}^a \frac{q}{3^b} = \frac{q-1}{2} \pmod q.
\]
Multiplying by $2^{1+2j} = 2 \cdot 4^j$ yields $q G_{i_j} \equiv 4^j(q-1) \equiv -4^j \pmod q$, hence $G_{i_j} \equiv -4^j/q \pmod 1$ and $b_j = d(3 G_{i_j}) = d(-3 \cdot 4^j/q)$. By lifting the exponent on $4 = 1 + 3$, $v_3(4^{3^m} - 1) = m + 1$, giving $4^{q/9} \equiv 1 \pmod{q/3}$ and exact label period $p = q/9$.

The strip (2), $96/13 < q/u < 37/5$ ($480/65 < q/u < 481/65$), is a nonempty open subinterval of B1's $(468/65, 481/65)$, so the dense forward irrational rotation $a \log_2(3)/12 - 5/12 \bmod 1$ visits its log-image $(\log_2(96/13)/12, \log_2(37/5)/12) \subset (1/6, 1/4) \subset (0, 1)$ infinitely often with $J \equiv 5 \pmod{12}$ unbounded. Writing $J = 2m + 1$ ($u = 2 \cdot 4^m$), (2) gives $(192/13) 4^m < q < (74/5) 4^m$; since $8 < 192/13 < 74/5 < 16$, $\lfloor \log_2 q \rfloor = 2m + 3 = J + 2$, so $h = \lfloor \log_4 q \rfloor - 1 = m = (J-1)/2 \ge 2$ and $4^h = u/2$. Checking each label directly:
- For $1 \le j \le h$: $0 < 3 \cdot 4^j / q \le 3 u / (2q) < 39/192 = 13/64 < 1/4$, so $\{-3 \cdot 4^j/q\} \in (3/4, 1)$ and $b_j = 3$.
- At $j = h + 1$: $6u/q \in (30/37, 13/16) \subset (3/4, 1)$, so $\{-6u/q\} = 1 - 6u/q \in (3/16, 7/37) \subset (0, 1/4)$ and $b_{h+1} = 0$.
- At $j = h + 3$: $96u/q \in (480/37, 13) = (13 - 1/37, 13)$, so $\{-96u/q\} = 13 - 96u/q \in (0, 1/37) \subset (0, 1/4)$ and $b_{h+3} = 0$.

By period $p = q/9$, all nine copies $t = 1 + rp$ ($0 \le r \le 8$) satisfy (3). Copy $r = 8$ ends (including guard) at $j = 8q/9 + h + 3 < q$, and copy $r = 1$ ends (including guard) at $i = 11q/9 + 2h + 7 \le 5q/4 \iff 72h + 252 \le q$, which holds for all $q \ge 3^7 = 2{,}187$ (and hence for every solution of (2); an independent exhaustive search over $1 \le a < 3{,}500$ confirms $(a, J, h) = (3306, 5237, 2618)$ is the unique smallest solution). For guard restoration, every tested row $j \in \{t, \dots, t+h\}$ has a forward zero among its next $h$ labels (at $t+h$ for $j < t+h$, and at $t+h+2$ for $j = t+h$ using $h \ge 2$). Since $0 < 2^i R - Y_i < 1/(i+1)$ and $4^{h+1}/(i+1) \le q/(q+2) < 1$ on $B_q$, any crossing at $i$ puts $\{4 \cdot 2^i R\} \in [0, 4/(i+1))$, forcing $d(2^{i+2k} R) = 0$ for all $1 \le k \le h$ (including exact boundary $\{4 \cdot 2^i R\} = 0$) and certifying a genuine packet match (in $W_q$ for $r = 0, 1$).

**Independent verification of (4)–(8) (carries, endpoints, and $3^h$ intervals).** Since no power of 3 lies in $(q, 3q)$, $Y_{\ell + 2j} = 4^j y + d_j$ with $d_0 = 0$ and
\[
 4^{h-j} d_j = \sum_{k=1}^{2j} \frac{2^{2h-k}}{\ell + k} \le D = d_h \le \frac{4^h - 1}{\ell + 1} < \frac{K}{\ell + 1} < \frac{1}{4},
\]
using $4K = 4^{h+1} \le q < \ell + 1$. The $h$ base-4 digits of $P = [\lfloor Ky \rfloor]_K$ equal $(d(y), \dots, d(4^{h-1}y))$ unconditionally (including negative $y$ and exact boundaries). If $d(4^j y + d_j) \neq d(4^j y)$ for some $0 \le j < h$, then $4^j y < m/4 \le 4^j y + d_j$ for some integer $m$; multiplying by $4^{h-j}$ puts $M = 4^{h-j-1} m \in \mathbb{Z}$ between $Ky$ (strictly) and $Ky + 4^{h-j} d_j \le Ky + D$, yielding $M \le Ky + D < M + D < M + 1/4$, so $\{Ky + D\} \in [0, 1/4)$ and $d(Ky + D) = 0$. Hence whenever $d(Ky + D) \neq 0$, all preceding short digits equal the frozen digits of $P$, establishing the iff equivalence (5) with zero boundary exceptions.

For $\{y\} = (c + \theta)/K$ with $c \in \{0, \dots, K-1\}$ and $\theta \in [0, 1)$, missing (5) requires $c \in \mathcal{C}_h$ ($|\mathcal{C}_h| = 3^h$) and $\{ \theta + D \} \in [1/4, 1)$. Because $0 \le D < 1/4$:
- If $\theta \in [1 - D, 1)$, then $\theta + D \in [1, 1 + D)$, so $\{\theta + D\} \in [0, D) \subset [0, 1/4)$ (a hit).
- If $\theta \in [0, 1 - D)$, then $\{\theta + D\} = \theta + D \in [1/4, 1) \iff \theta \in [1/4 - D, 1 - D)$.

Since $0 < 1/4 - D < 1 - D \le 1$, each interval $[(c + 1/4 - D)/K, (c + 1 - D)/K)$ lies strictly inside $[c/K, (c+1)/K) \subset [0, 1)$ with no boundary spill or wraparound. Thus $\mathcal{E}(D)$ is the pairwise disjoint union of **exactly $3^h$** intervals of equal length $3/(4K)$ and total length $(3/4)^{h+1}$.

At either copy in $W_q$, $L = T(q/3)$, $M = M_\ell / q$ ($\gcd(M, 6) = 1$), and $L M Y_\ell = L k + w$ with $\sigma = w/L \in [0, 1)$, giving $\{Y_\ell\} = ([k]_M + \sigma)/M$. For $r = m t + v$ ($m \mid M$, $0 \le v < m$), the inequalities $M \alpha_c - \sigma - v > -m$ and $M \beta_c - \sigma - v \le M$ ensure every counted integer $t$ automatically lies in $\{0, \dots, M/m - 1\}$ with no endpoint clipping, validating (7) and (8) and the width threshold $3M \ge 4Km$. For the paired-block measure, $p - h - 1 = q/9 - \lfloor \log_4 q \rfloor \ge 0$ for all $q = 3^a \ge 9$, so $4^p |I| = 3 \cdot 4^{p - h - 1} \in \mathbb{Z}_{\ge 3}$; backward induction on measurable pullbacks yields exact failure measure $(3/4)^{2(h+1)}$ on two copies and $(3/4)^{9(h+1)}$ on all nine. Since $\Lambda \lambda = 3 \cdot 4^{p-h-1} \ge 3 \ge 2$, each first interval's unwrapped image contains a full integer unit cell, whose pullback of any second interval has length $\lambda / \Lambda$, giving a two-block missing phase in every congruence class whenever $M \lambda \ge m \Lambda$. The fixed-translate Borel–Cantelli bound $9(3/4)^{\lfloor a \log_4 3 \rfloor}$ is geometrically summable in $a$ and properly hedged as not locating $\Delta = 0$.

## 2. Exact characterization of two-word disagreement on $W_q$ (§3)

**Independent re-derivation of (9)–(12).** With $e = 3q - 1$, $Q = M_e$, $t_* = 3q + \lceil \log_2 Q \rceil + 2$, $0 < \epsilon = X - f < 2^{-t_*}$, and $0 < S - s < v_S = 2^{1-3q}/(3q)$, we have $x_- < R < x_+$ and $2^{e+2}(x_+ - x_-) = 4/(3q) + 2^{3q+1-t_*} < 4/27 + 1/2 < 1$, so $A_+ - A_- \in \{0, 1\}$. For every even shift $i \in W_q$ ($q + 1 \le i \le w_* = 2\lfloor 5q/8 \rfloor < e$), the identity $\lfloor A_\pm / 2^{e-i} \rfloor = \lfloor 4 \cdot 2^i x_\pm \rfloor$ holds for all real $x_\pm$ (including negative values). Incrementing $A_-$ to $A_+ = A_- + 1$ changes $\lfloor A_\pm / 2^{e-i} \rfloor \bmod 4$ if and only if $2^{e-i} \mid A_+$ (covering $A_+ = 0$ and negative floors). Because $2^{e-w_*} \mid 2^{e-i}$ for all $i \le w_*$ with equality at $i = w_*$, disagreement occurs somewhere on $W_q$ iff
\[
 A_+ = A_- + 1 \qquad \text{and} \qquad 2^{e - w_*} \mid A_+,
\]
re-deriving (9) and confirming why divisibility alone fails when $A_+ = A_-$.

Put $B = 2^{w_*+2}$ and $c = 2^{w_*+1-q} \in \mathbb{Z}_{>0}$. From (1), $q B s = 2^{w_*+2-q}(q 2^q s) \equiv 2^{w_*+1-q}(q-1) \equiv -c \pmod q$, so $B s = K_0 - c/q$ for some $K_0 \in \mathbb{Z}$. Equation (9) is equivalent to $\lfloor B x_- \rfloor < \lfloor B x_+ \rfloor$, i.e., $(B x_-, B x_+]$ contains an integer $n$. Setting $N = n + K_0$ and $m = q N - c \equiv -c \pmod q$ ($3 \nmid m$) converts $B(X - \epsilon - v_S) < m/q \le B(X - \epsilon + 2^{-t_*})$ into
\[
 \epsilon - 2^{-t_*} \le X - \frac{m}{qB} < \epsilon + v_S,
\]
matching (10) with exact half-open endpoints. Substituting $f = U/V$ ($V > 0$) and $r = [q B U + c V]_{q V} \in \{0, \dots, qV - 1\}$ into $q B U + c V - q V B v_S < q V N \le q B U + c V + q V B 2^{-t_*}$ leaves only $N' \in \{0, 1\}$ (since $B(v_S + 2^{-t_*}) < 1$), yielding the mutually exclusive rational test (11): $r < q V B v_S$ or $q V - r \le q V B 2^{-t_*}$, with equality included exclusively on the upper boundary.

On agreeing windows ((9) false), $d(2^i R) = d(2^i x_-)$ for every $i \in W_q$. For either block $\ell \in \{q+3, q+3+2q/9\}$ ($\ell + 2h \le w_* < e$), $U_\ell = [\lfloor 4K \cdot 2^\ell x_- \rfloor]_{4K} = [\lfloor A_- / 2^{e - \ell - 2h} \rfloor]_{4K}$ encodes the $h+1$ common digits $(d(2^\ell x_-), \dots, d(2^{\ell+2h} x_-))$ in base 4, so the block misses a common match iff $\lfloor U_\ell / 4 \rfloor \in \mathcal{C}_h$ and $[U_\ell]_4 \in \{1, 2, 3\}$, matching (12).

## 3. Adverse control, finite certificates & scope hygiene (§§4–5)

- **BA-268 adverse control (§4):** Under $\Delta = z_0/(2^{i_0} A)$, the shift cancels identically in $2^i(R + \Delta) - (Y_i + 2^i \Delta) = 2^i R - Y_i \in (0, 1/(i+1))$. Thus guard restoration still applies to the translated short head; since $d(2^i(R + \Delta)) = d(-G_i) \neq b_j$ across $W_q$ and its guards (via the 12 off-diagonal pairs $([v]_4, 3 - \lfloor v/3 \rfloor)$), no guarded short hit can occur on either placed block, forcing both translated entry numerators into (7) with their actual lag. Because $A \mid M_i/q$, $L M (2^i \Delta)$ is an integer multiple of $L$, preserving the full seed $w$ throughout $W_q$. Since $x_\pm + \Delta$ and the restored long cut ($N = 10u - 1$) also stay within $1/(200q) + \text{exp.\ small} < 1/(4q)$ of $-G_i$, (9)–(11) fail and (12) holds on both blocks. Meanwhile, any rational head $f'$ of denominator coprime to $A \mid Q$ preserving the exact signed comparison mod 1 forces the reduced denominator of $2^{i_0}\Delta$ to both divide $A$ and be coprime to $A$ (leaving only the zero circle class), and the unwrapped comparison forces $\Delta = 0$.
- **Finite $q = 243$ controls:** Both cutoffs (`cutoff = 244`, 327-bit grid, $\max \|2^i(X+\Delta)\| \approx 4.4 \times 10^{-72}$ on $[244, 336]$; and BA-268's smaller asymptotic cutoff `cutoff = 82`, 94-bit grid, $\max \|2^i(X+\Delta)\| \approx 5.8 \times 10^{-2}$ on $[244, 336]$ and $\approx 7 \times 10^{-12}$ on $W_{243}$) are directly certified to achieve 0/47 genuine matches on all 47 even shifts `244..336`, all 47 agreeing with $d(-G_i)$, zero guarded short hits, zero placed-block hits, no terminal disagreement on $W_{243}$, full seed invariance, and literal fixed-anchor failure (`((1 << i) * delta).denominator > 1`) across $W_{243}$.
- **Larger literal witnesses ($q = 59{,}049$ and $14{,}348{,}907$):** The modular error enclosure in `modular_blocks()` is sound: summing $\lfloor 2^{80}[2^{\ell-m}]_m/m \rfloor$ over the $\ell - a$ noncore terms gives an exact lower bound with positive error $< (\ell - a) 2^{-80} < \ell 2^{-80}$, `first + 2*(2*h + 80) < 3*q` guarantees no core term enters the lookahead `extra`, and `tail` strictly bounds the remaining geometric tail. An **independent** exact certification at $q = 3^{10} = 59{,}049$ via $\ln 2 = 4\operatorname{atanh}(1/7) + 2\operatorname{atanh}(1/17)$ confirms every genuine digit on both blocks: matches at `[59056, 59060, 59062]` (terminal zero `59064` has genuine digit `3`) and `[72174, 72184]` (terminal zero `72186` has genuine digit `2`). At $q = 3^{15} = 14{,}348{,}907$ ($h = 10$), both blocks have forward zeros at offsets $+5, +6$ after the terminal zero, so the terminal-zero hit at `17537576` is properly guarded alongside `[14348910, 14348920]`. Both $q$ values are explicitly disclosed as outside strip (2) and outside $J \equiv 5 \pmod{12}$.
- **Scope & evidence hygiene:** Labels (`Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`) are strictly separated. Base-4 normality of $S$ is tagged **External input** in the conditional $D^-(\ln 2; 4) \le 5/12$ transfer; finite witnesses carry no sampling inference; infinitely many genuine fourth-label matches, $D^-(\ln 2; 4) < 1$, and `OB-12` remain **Open**. All six relative links and both baseline commit SHAs (`530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`, `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`) resolve cleanly.
