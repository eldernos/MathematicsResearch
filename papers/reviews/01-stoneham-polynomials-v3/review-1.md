# Independent Cross-Provider Referee Report — Paper I v3.0

- **Reviewer model:** Gemini 4 Neon
- **Provider:** Antigravity
- **Role:** Independent cross-provider referee (auditing draft authored by OpenAI GPT-6.2 Astra / `codex_codex_manual`)
- **Edition reviewed:** Paper I v3.0 (*Polynomial Images of Stoneham Numbers*, `papers/01-stoneham-polynomials-v3/`, pinned Lean commit `3a5340bcc04018353848c9b7a4bef005eb28b91f`)
- **Date:** 2026-12-12
- **Note:** Cross-model review is not independent human peer review.

---

## Verdict: **Accept** (0 Critical, 0 Major, 4 Minor non-blocking suggestions)

Paper I v3.0 cleanly extends Paper I v2.0 with three new individual dyadic-Stoneham degrees ($d \in \{129, 130, 256\}$) and nine new infinite families ($3p^r$ for $p \in \{2731, 1103, 2089, 178481\}$ and $4p^r$ for $p \in \{43691, 262657, 178481, 616318177, 164511353\}$, $r \ge 0$), adds a fair comparison with Chokri Manai's arXiv:2508.09319v4, preserves full Mira Cult S08 attribution and the open status of the resonant quadratic $\alpha_{b,2}^2 - 2\alpha_{b,2}$, tightens evidence-label hygiene to the exact seven repository labels, and supplies a standalone zero-float Python checker (`independent_check.py`) that passed full independent replay under `python -O -B`.

Every critical mathematical step in §4 (Hilbert series / inclusion–exclusion, Kraft variation bound, finite-word truncation for row orbits, closed-form cubic reduction, cyclic rotation descent, compactness / monotone-subsequence uniform loss bound, and reflection into `RetainsDenominator` and `rational_sum_normal_of_retention`) was reconstructed from scratch and verified airtight. All 30 pinned Lean line references in `paper.tex` and `VERIFICATION.md` resolve to the exact declarations at `3a5340bcc04018353848c9b7a4bef005eb28b91f`, all 17 declarations in `check.lean` match `VERIFICATION.md`, all 23 `metadata.toml` registry IDs exist, and all submission-pack hygiene requirements are met.

---

## Findings

### Critical Findings

None.

### Major Findings

None.

### Minor Findings (Optional Polish)

1. **Proof of Proposition 4.2 opening sentence inherited from v2.0 (`paper.tex`, lines 551–554, 574–575).**
   - *Observation:* The proof of Proposition 4.2 begins: *"The verifiers run the algorithm of Section~\ref{algsec}; by Lemmas~\ref{tree} and \ref{words} a successful run proves the stated nonvanishing."* While line 574 redirects to Section 4.2 for the nine additional pairs and three individual degrees, the opening sentence literally applies only to the v2.0 certificates: in v3.0, `independent_check.py` uses a strengthened Kraft variation bound and left-endpoint test for $d \in \{129, 130, 256\}$, and the three cubic seeds $p \in \{1103, 2089, 178481\}$ do not use Lemma 4.6's row-orbit closure at all (they use the closed-form cubic reduction and exhaustive subgroup test over $G = \langle 2 \rangle \subset \mathbb{F}_p^\times$).
   - *Recommendation:* Qualify line 552 as *"For the earlier certificates, the verifiers run the algorithm of Section~\ref{algsec}..."* (or note up front that Section 4.2 uses a strengthened variation bound for $129, 130, 256$ and an explicit subgroup test for the three cubic primes).

2. **Terse steps in the cubic explicit-formula derivation (`paper.tex`, lines 785–788).**
   - *Observation:* For $1 < t < 3/2$ with $x = 2(t-1)$ and $B = 2^j$ chosen so $Bx \in [1, 2)$, the text states $8M_3(2t) = 32 + 48M_1(2x)$ and $M_1(2x) = -B/2$ without explicitly noting that $0 < x < 1$ forces $j \ge 1$ (so $B/2 = 2^{j-1}$ is an integer power of $2$ and $2^{j-1}(2x) = Bx \in [1, 2)$) and without writing the one-line recurrence expansion $M_3(2+x) = 8(-1) + 12(1) + 6M_1(2x) = 4 + 6M_1(2x)$.
   - *Recommendation:* Add *"with $j \ge 1$"* after $B = 2^j$ and include the intermediate $M_3(2+x) = 4 + 6M_1(2x)$ identity so a first-time reader can check integrality of $-B/2$ and the coefficient $32$ at a glance.

3. **Standalone checker leaf counts for $d = 129, 130$ (`paper.tex`, lines 737–749).**
   - *Observation:* The table in §4.2 gives the source partition cell counts (`414`, `331`, `582` from Phases 40/42/44), while `independent_check.py` produces `389`, `381`, `582` cells (recorded in `VERIFICATION.md`, lines 78–80). Lines 748–749 already explain why the leaf counts can differ.
   - *Recommendation:* Mentioning the standalone checker counts (`389` and `381` for $d = 129, 130$, matching `582` for $d = 256$) parenthetically on line 749 would spare a reader who runs `independent_check.py` from having to cross-check `VERIFICATION.md` to confirm the expected stdout.

4. **Unreduced base return in `endpoint` (`independent_check.py`, lines 29–31).**
   - *Observation:* `endpoint(a, n)` returns `(-1) ** a` (i.e. `-1` for odd `a`) when `n >= a`, without `% modulus`. This is mathematically harmless because `endpoint` is only queried at live states (`n < a`) at top level and every recursive caller multiplies and reduces modulo `modulus` (`& mask` in `partition`, `% p` in `orbit`).
   - *Recommendation:* Optionally return `(-1) ** a % modulus` so `endpoint` always returns canonical residues in `[0, modulus)`.

---

## Independent Mathematical Reconstruction Notes

All seven critical steps in the v3.0 argument were reconstructed from scratch and checked against both the raw sources (`NormalityChecker/StonehamPolynomialRetention.lean`, `NormalityChecker/DyadicQuartic.lean`, `NormalityChecker/StonehamPolynomialPrefix.lean`, `notes/phase40`–`phase45`, `docs/registry/{GF,ST}.toml`) and independent exact Python scripts.

### 1. Hilbert-series / inclusion–exclusion integer-valuedness of $M_d(t)$ (`paper.tex:474-486`)
- $U_t = \{v \in \mathbb{N}^d : \sum_{i=1}^d 2^{-v_i} \le t\}$ is an upper set in $\mathbb{N}^d$; by Dickson's lemma it has finitely many minimal elements $w_1, \ldots, w_g$ ($g \ge 1$ for $t > 0$, $g = 0$ for $t = 0$).
- Every nonempty intersection $\bigcap_{r \in I} (w_r + \mathbb{N}^d) = w_I + \mathbb{N}^d$ (coordinatewise maximum $w_I$) has Hilbert series $z^{|w_I|}/(1-z)^d \in \mathbb{Z}[[z]]$.
- Coefficientwise inclusion–exclusion yields $\sum_{v \in U_t} z^{|v|} = K_{d,t}(z)/(1-z)^d$ with $K_{d,t}(z) = \sum_{\varnothing \ne I} (-1)^{|I|+1} z^{|w_I|} \in \mathbb{Z}[z]$.
- In $\mathbb{Z}_2$, $|2|_2 = 1/2 < 1$, so $\sum_{n \ge 0} 2^n = (1-2)^{-1} = -1$. Since inclusion–exclusion holds on every finite truncation $|v| < L$, passing to the $2$-adic limit gives $M_d(t) = (-1)^d K_{d,t}(2) \in \mathbb{Z}$. Edge cases $t = 0$ ($M_d(0) = 0$ for $d \ge 1$), $t \ge d$ ($M_d(t) = (-1)^d$), and $t < 1$ ($M_d(t) = 2^d M_d(2t)$) all hold. **Verified.**

### 2. Direct-partition variation bound and octave coverage for $d = 129, 130, 256$ (`paper.tex:736-760`)
- For any live state $(a, n)$ we have $a \ge 1$ and $0 \le n \le a - 1$, so $a/(n+1) \ge 1$ and $s = \lfloor \log_2 \lfloor a/(n+1) \rfloor \rfloor \ge 0$ is always well-defined.
- Setting $k = s + 1 - v \in \mathbb{Z}$, the claimed inequality $v \ge s + 2 - 2^{s+1-v}$ is equivalent to $2^k - k - 1 \ge 0$, which holds for every integer $k \in \mathbb{Z}$ with equality precisely at $k \in \{0, 1\}$, i.e. $v \in \{s, s+1\}$. The discrete-slope explanation in lines 752–754 ($\Delta f(v) = 2^{s-v}$ is $\ge 2$ for $v \le s-1$ and $\le 1/2$ for $v \ge s+1$) is exact.
- For every tuple $v \in U_{n+f}$ ($0 \le f < 1$), $\sum_{i=1}^a 2^{-v_i} \le n + f < n + 1$:
  - At most $n$ coordinates can vanish (since $n+1$ zeros already give sum $\ge n+1 > n+f$), so $|v| \ge a - n$.
  - Summing $v_i \ge s + 2 - 2^{s+1-v_i}$ gives $|v| > (s+2)a - 2^{s+1}(n+1)$ (strict, hence even $\ge (s+2)a - 2^{s+1}(n+1) + 1$).
- Thus $B(a, n) := \max(a - n, (s+2)a - 2^{s+1}(n+1))$ lower-bounds $|v|$ for *every* tuple in $U_{n+f}$ ($0 \le f < 1$), which simultaneously proves:
  1. $v_2(M_a(n+f)) \ge B(a,n)$ for all $f \in [0, 1)$, validating dropping live states with $v_2(w) + B(a,n) \ge L$ modulo $2^L$ (`independent_check.py:91-92`), and
  2. $v_2(M_a(n+f) - M_a(n)) \ge B(a,n)$ for all $f \in [0, 1)$, validating cylinder acceptance whenever $v_2(M_d(t_0)) < \min(L, \min_{(a,n)} (v_2(w_{a,n}) + B(a,n)))$.
- **Verified.**

### 3. Row-orbit bit-transition argument for the six families (`paper.tex:643-663, 700-732, 762-774`)
- Splitting $v \in U_{n+f}$ ($0 \le n < \ell$, $2f = \epsilon + f'$) by the number $m$ of zero coordinates gives $m \le n < \ell$ (so $\ell - m \ge 1$ always), yielding \eqref{digitrec}:
  $$M_\ell(n+f) = \sum_{m=0}^n \binom{\ell}{m} 2^{\ell-m} M_{\ell-m}(2(n-m)+\epsilon+f').$$
- Finite-word truncation claim: For any $x = \sum_{i=1}^e 2^{-v_i}$ with $N = \max_i v_i$, $2^N x = \sum_{i=1}^e 2^{N - v_i} \in \mathbb{N}$ has binary popcount $s_2(2^N x) \le e$ because each addition of a power of $2$ changes popcount by $1 - (\text{carries}) \le 1$.
- Writing any real $t \in [1, 2)$ in its canonical binary expansion (no trailing infinite $1$s):
  - If $t$ has fewer than $e$ ones (including the leading $1$), then $t$ is a dyadic rational and equals the zero continuation after reading its finite prefix.
  - If $t$ has at least $e$ ones, let $s \ge 0$ be the bit position of the $e$-th one and $t_0$ the truncation through position $s$. Because $t$ does not end in all $1$s, $t_0 \le t < t_0 + 2^{-s}$. Any Kraft sum $x \in (t_0, t]$ would agree with $t_0$ through bit $s$ (already $e$ ones) and possess at least one further $1$ beyond bit $s$, contradicting $s_2(2^N x) \le e$. Hence $U_t = U_{t_0}$ and $M_e(t) = M_e(t_0)$.
- Therefore, showing that every row reachable from $(e, 1)$ over $\mathbb{F}_p$ evaluates nonzero at the zero continuation proves $M_e(t) \not\equiv 0 \pmod p$ for *every* real $t \in [1, 2)$. **Verified.**

### 4. Cubic explicit formulas for $e = 3$, $p \in \{1103, 2089, 178481\}$ (`paper.tex:776-797`)
- $M_1(0) = 0$; for $x \in (0, 2)$ with unique $h \ge 0$ such that $2^h x \in [1, 2)$, $M_1(x) = -2^h$.
- For $y \in [1, 2)$, $M_2(y) = 4 + 4 M_1(2(y-1)) = 4(1 - C)$ with $C = 0$ at $y = 1$, $C = 1$ on $[3/2, 2)$, and $C = 2^h$ ($h \ge 1$, $2^h \cdot 2(y-1) \in [1, 2)$) on $(1, 3/2)$. All boundaries covered; $C \bmod p \in G \cup \{0\}$.
- For $t \in [1, 2)$, $M_3(t) = 8 M_3(2t) + 12 M_2(2(t-1))$:
  - $t = 1$: $M_3(2) = -8 + 12 + 0 = 4 \implies M_3(1) = 32$ (a unit modulo every odd prime $p$).
  - $3/2 \le t < 2$: $2t \ge 3 \implies 8M_3(2t) = -8$ and $2(t-1) \in [1, 2) \implies M_3(t) = -8 + 48(1 - C)$ with $C \bmod p \in G \cup \{0\}$.
  - $1 < t < 3/2$: $x = 2(t-1) \in (0, 1)$, $2t = 2 + x \in (2, 3)$, so $M_3(2+x) = -8 + 12 + 6M_1(2x) = 4 + 6M_1(2x)$ and $8M_3(2t) = 32 + 48M_1(2x)$. Choosing the unique $j \ge 1$ with $Bx \in [1, 2)$ ($B = 2^j$), we have $2^{j-1}(2x) = Bx \in [1, 2)$ with $j-1 \ge 0$ (both for $j=1$ where $2x \in [1, 2)$ and for $j \ge 2$ where $2x \in (0, 1)$), so $M_1(2x) = -2^{j-1} = -B/2$ and $48M_1(2x) = -24B$. Meanwhile $M_2(x) = (2^2)^j M_2(2^j x) = B^2 M_2(Bx) = 4B^2(1-C)$, giving $M_3(t) = 32 - 24B + 48B^2(1-C)$ with $B \bmod p \in G$, $C \bmod p \in G \cup \{0\}$.
- Independent exact verification: confirmed `M2_formula` and `M3_formula` match exact digit-recurrence values across all 64 dyadic cuts $k/64 \in [1, 2)$, and independently verified primality, subgroup orders $(29, 29, 23)$, and all $(900, 900, 576)$ nonzero modular evaluations for $p \in \{1103, 2089, 178481\}$. No boundary or $B/C$ case is missed. **Verified.**

### 5. Cyclic rotation descent for $r \ge 1$ (`paper.tex:593-606`)
- Acting by simultaneous 1-step cyclic shifts of $e$ blocks of $p^r$ coordinates on $\{v \in U_t^{(ep^r)} : |v| = m\}$ gives orbits of size dividing $p^r$; non-singleton orbits have size divisible by $p$, and fixed points correspond bijectively to $u \in U_{t/p^r}^{(e)}$ with $|v| = p^r |u|$.
- Hence in $\mathbb{F}_p[[z]]$, $K_{ep^r, t}(z)/(1-z)^{ep^r} \equiv K_{e, t/p^r}(z^{p^r})/(1-z^{p^r})^e \pmod p$.
- Using Frobenius $(1-z)^{ep^r} = (1-z^{p^r})^e$ in $\mathbb{F}_p[z]$ clears both denominators cleanly to the polynomial congruence $K_{ep^r, t}(z) \equiv K_{e, t/p^r}(z^{p^r}) \pmod p$ (and at $z = 2$, $1 - 2 = -1$ and $1 - 2^{p^r} \equiv -1 \pmod p$ are units regardless).
- Evaluating at $z = 2$ via Fermat's congruence $2^{p^r} \equiv 2 \pmod p$ and odd $p$ (so $(-1)^{ep^r} = (-1)^e$) yields $M_{ep^r}(t) \equiv M_e(t/p^r) \pmod p$.
- Doubling $j \ge 1$ times to $y = 2^j t / p^r \in [1, 2)$ applies $M_e(u) = 2^e M_e(2u)$ strictly on $(0, 1)$ at every step, giving $M_{ep^r}(t) \equiv 2^{ej} M_e(y) \pmod p$ with $2^{ej}$ a unit mod $p$.
- Independently cross-checked numerically against exact $M_d(t)$ for $(e, p, r) \in \{(1,3,1),(1,5,1),(2,3,1),(3,3,1),(3,5,1),(4,3,1)\}$ across $k/8 \in [1, 2)$. **Verified.**

### 6. Compactness / monotone-subsequence uniform boundedness of $v_2(M_d(t))$ (`paper.tex:496-506`)
- Suppose $v_2(M_d(t_m)) \to \infty$ for $t_m \in [1, 2)$ while $M_d(t) \ne 0$ on $[1, 2)$. Pass to a monotone subsequence with limit $t_* \in [1, 2]$.
- Constant subsequence: immediate contradiction at $t_* \in [1, 2)$.
- Strictly decreasing ($t_m \downarrow t_*$): necessarily $t_* \in [1, 2)$, and $\mathbf{1}_{U_{t_m}} \to \mathbf{1}_{U_{t_*}}$ pointwise on $\mathbb{N}^d$.
- Strictly increasing ($t_m \uparrow t_*$): necessarily $t_* \in (1, 2]$, and $\mathbf{1}_{U_{t_m}} \to \mathbf{1}_{U_{t_*}^{<}}$ pointwise on $\mathbb{N}^d$. No strictly increasing sequence of Kraft sums $x_n = \sum_{i=1}^d 2^{-v_i^{(n)}} \in S_d$ can converge to $t_*$ from below: passing to a subsequence where each coordinate $v_i^{(n)}$ is either constant ($i \in I$) or tends to $+\infty$ ($i \notin I$) gives $\lim x_n = \sum_{i \in I} 2^{-c_i} \le x_n$ for every $n$ (since the remaining summands are nonnegative), contradicting $x_n < t_*$. Thus $\delta := \sup\{x \in S_d : x < t_*\} < t_*$. Picking any $t' \in [\max(1, \delta), t_*) \subset [1, 2)$ yields $U_{t_*}^{<} = U_{t'}$ (this applies equally to $t_* = 2$, where $\delta = 2 - 2^{1-d} < 2$).
- Since $M_d$ modulo $2^L$ depends only on the finite set $\{v \in \mathbb{N}^d : |v| < L\}$, $M_d$ is continuous for pointwise indicator convergence, forcing $M_d(t_*) = 0$ or $M_d(t') = 0$ in $[1, 2)$, contradiction. **Verified.**

### 7. Reflection and instantiation of `rational_sum_normal_of_retention` (`paper.tex:799-833`)
- Given $v_2(M_d(t)) < L$ ($L \ge 1$) on $[1, 2)$ and $n > 0$ with $k = \lfloor \log_2 n \rfloor = \texttt{Nat.log 2 n} \ge 2L + d$, $t = n / 2^k \in [1, 2)$:
  - Every retained tuple $j$ in $R_d(n)$ has $\sum 2^{j_i} \le n < 2^{k+1} \implies j_i \le k \implies v_i = k - j_i \ge 0$, and $j_i \ge 1 \implies v_i \le k - 1$.
  - For all $v \in U_t$ with $|v| < L$, $v_i \le L - 1$, so $j_i = k - v_i \ge L + d + 1 > L \ge 1$ is positive (so the tuple is retained in $R_d(n)$) and satisfies $v_2(b^{2^{j_i}} - 1) \ge j_i + 2 > L$ for every odd $b$, hence $b^{-2^{j_i}} \equiv 1 \pmod{2^L}$.
  - All tuples with $|v| \ge L$ vanish mod $2^L$ in both sums, yielding $2^{dk} b^{-n} R_d(n) \equiv M_d(t) \pmod{2^L}$ in $\mathbb{Z}_2$.
  - Since $v_2(M_d(t)) \le L - 1$ and $b$ is odd, $v_2(R_d(n)) \le L - 1 - dk$, so $v_2(2^d R_d(n)) \le L - 1 + d - dk$, giving $2^{\max(0, dk - (L - 1 + d))} \mid \den(2^d R_d(n))$.
- Verified directly against `NormalityChecker/DyadicQuartic.lean:16` and `NormalityChecker/StonehamPolynomialPrefix.lean:15-42`: `(shiftedBinaryPower d).model b 2 n` has `position = ∑ 2 * 2^(j_i) = ∑ 2^(j_i+1)` and denominator `2^(∑ j_i)`, which equals $2^d R_d(n)$ verbatim via $j_i \mapsto j_i - 1$.
- Witnessing `RetainsDenominator b 2 (shiftedBinaryPower d)` (`StonehamPolynomialRetention.lean:14`) with `(L - 1 + d, 2L + d)` satisfies every quantifier (`0 < n`, `K ≤ Nat.log 2 n`).
- Checked every hypothesis of `rational_sum_normal_of_retention` (`StonehamPolynomialRetention.lean:161`) and `binary_polynomial_normal_of_retention` (`DyadicQuartic.lean:80`): `hb : 2 ≤ b` (from $b \ge 3$), `hp : Nat.Prime 2`, `cop : b.Coprime 2` (from odd $b$), `t := shiftedBinaryPower d`, `degree : 0 < d`, `c := P_d / 2^d ≠ 0`, `s := range d`, `u := shiftedBinaryPower`, `a i := P_i / 2^i` (including the constant term at `i = 0`, where `(shiftedBinaryPower 0).value b 2 = ∏_{Fin 0} = 1`), `lt : ∀ i < d, i < d`. **Verified.**

---

## Code Audit of `independent_check.py`

- **Exactness / zero floats:** Imports only `fractions.Fraction`, `functools.cache`, `math.comb`, `math.isqrt`. Zero float literals, zero true-division `/` operators (`//`, `Fraction(1, 2)`, `%`, `&`, `<<` only).
- **Behavior under `-O`:** Zero `assert` statements; all checks go through `require(condition, context)` raising `ArithmeticError`.
- **Partition coverage / gap / overlap:** Stack pushes `bit = 1` before `bit = 0`, ensuring strict left-to-right DFS leaf order; every accepted leaf enforces `left == next_left` starting at `Fraction(1)`, updates `next_left = left + width`, and exits only if `next_left == 2`. Also checks `variation < precision` before splitting so unresolved cylinders fail explicitly.
- **Primality & subgroup exhaustion:** `prime_check(p)` verifies `p > 2` and trial division through `isqrt(p)` inclusive. `cubic(p)` constructs $G = \langle 2 \rangle \subset \mathbb{F}_p^\times$, checks `b == 1` and `32 % p != 0`, and tests all $|G| + 1$ and $|G|(|G|+1)$ evaluations against zero modulo $p$.
- **Independent replay result:** Executed `python -O -B papers/01-stoneham-polynomials-v3/independent_check.py` cleanly (exit code `0`, 4m31s). Output matched `VERIFICATION.md` lines 78–89 byte for byte:
  - `degree 129: 389 cells, losses 783..916, first maximum 524289/524288`
  - `degree 130: 381 cells, losses 791..920, first maximum 259/256`
  - `degree 256: 582 cells, losses 1801..2049, first maximum 2129/2048`
  - `seed (3,2731): 1270 reachable rows, all nonzero`
  - `seed (4,43691): 67643 reachable rows, all nonzero`
  - `seed (4,262657): 42454 reachable rows, all nonzero`
  - `seed (4,178481): 27100 reachable rows, all nonzero`
  - `seed (4,616318177): 109562 reachable rows, all nonzero`
  - `seed (4,164511353): 147977 reachable rows, all nonzero`
  - `cubic seed 1103: subgroup order 29, 900 nonzero tests`
  - `cubic seed 2089: subgroup order 29, 900 nonzero tests`
  - `cubic seed 178481: subgroup order 23, 576 nonzero tests`

---

## Deduplication, Literature Attribution, Pin Integrity, and Submission Hygiene

- **Deduplication:** Verified independently that $129 = 3 \cdot 43$, $130 = 2 \cdot 5 \cdot 13$, and $256 = 2^8$ lie outside $3\text{--}120$, $128$, odd prime powers, and all 16 v2.0 families; the 8 distinct new primes $\{1103, 2089, 2731, 43691, 178481, 262657, 164511353, 616318177\}$ are all prime, exceed $256$, and are disjoint from all 10 v2.0 seed primes; unique factorization and parity separate all 25 pairs for $r \ge 1$; and `paper.tex:835` and `CHANGES.md` transparently record that $r = 0$ repeats degrees $3$ and $4$ and that $65, 96$ in `GF-241` were replays only.
- **Raw source consistency:** All cell counts, precisions, extremal losses, first maximizers, reachable-row counts, and subgroup orders match `GF-241`, `GF-260`, `GF-276`, `GF-338`, `GF-388`, and the corresponding Phase 40–45 notes.
- **Mira Cult S08 attribution:** Preserved intact across abstract, §1 (Theorems A, B, Antecedents), §6, `references.bib`, `LEDGER.md`, `PRIORITY_AND_READINESS.md`, `CHANGES.md`, and `submission/*`.
- **Chokri Manai v4 comparison:** Independently checked against `arXiv:2508.09319v4` (22 September 2026): Theorem 1.1, Definition 1.5, Section 5, the abstract's *"integer-valued"* vs. Definition 1.5's $p \in \mathbb{Z}[X]$, clearing denominators for rational coefficients, Sierpiński covering construction, and separate LIL-normal construction are all accurately represented in `paper.tex:89-95`, `references.bib:97-102`, and `PRIORITY_AND_READINESS.md:5`.
- **Open resonant quadratic $\alpha_{b,2}^2 - 2\alpha_{b,2}$:** Explicitly preserved as **Open** across the abstract, §3, §4.2, Remark 5.3, `VERIFICATION.md`, `LEDGER.md`, `PRIORITY_AND_READINESS.md`, and `submission/*`.
- **Evidence-label discipline:** All 29 `\evidence{...}` tags in `paper.tex` and the summary tables in `VERIFICATION.md` and `LEDGER.md` use exclusively the exact seven repository labels (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`).
- **Lean link pins & PDF build:** Every `\lean` link in `paper.tex` (and all 30 entries in `VERIFICATION.md`) resolves to the exact declaration line at `3a5340bcc04018353848c9b7a4bef005eb28b91f`; `paper.pdf` compiles to 19 pages with zero `??` placeholders, 33 URIs pinned to `3a5340b...`, and zero unexpected `e4809cf...` links (only the archived v1.1 bibliography entry). All 17 audited declarations in `check.lean` match `VERIFICATION.md`, and `lean-toolchain` confirms `leanprover/lean4:v4.36.0`.
- **Submission pack hygiene:** `submission/abstract.txt` is 173 words ($\le 250$), matches `metadata.toml` and `submission/alphaxiv.md`; `submission/alphaxiv.toml` has `owner_confirmed = false`; no `manuscripts-v2.0.0` or `CC BY` strings appear anywhere; license is explicitly pending owner decision; no fake human peer review is claimed; all relative markdown links across `papers/01-stoneham-polynomials-v3/` resolve.
