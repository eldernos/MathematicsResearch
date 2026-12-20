# Phase 78 Wave 2 Review · Package C (Exceptional Multipliers)

- **Reviewer:** Wave 2 independent cross-provider referee (Antigravity Gemini Neon)
- **Reviewed commit:** `eb338eecd35c74ba9a03e89ab495b2c893ed9df9` (tree `b5950fdbde3b927412039e28b5519bbe301f8e22`)
- **Reviewed files:**
  - `notes/phase78/Multipliers/README.md` (SHA-256 `96446a80402af217f6a7105ebd832fe524d9065e1f832f06b5aaf2186895513e`)
  - `notes/phase78/Multipliers/check.py` (SHA-256 `f66f37bc84a36e81507d41fa582512920866562cc36d70cad7fa6ac6dbbd2892`)
- **Evidence discipline:** Cross-model review is not independent human peer review. Finite computations are finite measurements only and establish no infinite-tail property of any input. No permanent benchmark status changes.

---

## 1. Verdict Summary

| Claim / Component | Evidence Label | Verdict | Strongest Surviving Version |
| --- | --- | --- | --- |
| **C1** · Simultaneous separation (`README.md:27–60`) | `Paper proof` | **ACCEPT** | For every integer $b \ge 2$, $Q \ge 1$, starting cut $N \ge 0$, and irrational $x \in \mathbb{R}$, there exists $n \ge N$ with $\|q b^n x\| > 1/((b+1)Q)$ (hence $\ge 1/((b+1)Q)$) for all $1 \le q \le Q$. |
| **C2** · Finite injection & union bound (`README.md:3–25, 62–90`) | `Paper proof` | **ACCEPT** | For every integer $b \ge 2$, irrational $x \in \mathbb{R}$, $M, H \ge 1$, $I = \{H,\ldots,H+M-1\}$, finite list $F$ of nonempty base-$b$ strings, and every $k \ge 0$ with $b^k \ge (b+1)M$ (or $b^k \ge (b+1)(M-1)$ when $M > 1$), $E_F(I,x) \le \min(M, A_F(k))$. For missing at least one $w \in F$, the count is at most $\min(M, \sum_{w \in F_{\mathrm{distinct}}} A_{\{w\}}(k))$. |
| **C3** · Sharp digit exponent & factorial construction (`README.md:91–137`) | `Paper proof` | **ACCEPT** | For $b \ge 3$ and one digit $a$, $E_{\{a\}}(I,x) \le (b-1)(b+1)^\alpha M^\alpha$ ($\alpha = \log_b(b-1)$); for $b = 2$, $E_{\{a\}}(I,x) = 0$. For $b \ge 3$ and $z = \sum_{j \ge 3} b^{-j!}$, $E_{\{a\}}([1, b^h-1], z) = (b-1)^h - 1$ for $a \ne 0$, and $E_{\{0\}}([1, b^h-1], 1-z) = (b-1)^h - 1$. For any $b \ge 2$ and nonempty $F$ of max length $L$, $mz$ eventually avoids $F$ iff $0^L s 0^L$ avoids $F$ (giving $A_F(h)-1$ when every $w \in F$ starts and ends with a nonzero digit), while binary $F = \{01\}$ has $A(k) = k+1$ with $E = 0$ for all irrational $x$. |
| **C4** · Language growth, polynomial factor & density (`README.md:139–185`) | `Paper proof` | **ACCEPT** | If $A_F(t) = 0$ for some $t$, then $E_F = 0$. Otherwise $\rho = \inf_{t \ge 1} A_F(t)^{1/t} \ge 1$ satisfies $A_F(k)^{1/k} \to \rho$ ($\rho < b$ for $F \ne \emptyset$), $E_F \le b^{t-1} R (b+1)^{\log_b R} M^{\log_b R}$ ($R = A_F(t)^{1/t}$), and $E_F = O_{b,F}((1+\log M)^{s-1} M^{\log_b \rho})$ via the $s$-state suffix automaton ($s = \#\{\text{allowed strings of length} \le d-1\}$). For aligned starts $n \equiv 0 \bmod L$ ($B = b^L$), simultaneous-recurrence exceptions are at most $B(B-1)(B+1)^\beta M^\beta$ ($\beta = \log_B(B-1)$) for $B \ge 3$ and $0$ for $B = 2$. |
| **Scope & Prior Citations** (`README.md:187–208`) | `External input` / `Kernel-verified` comparison | **ACCEPT** | Alon–Peres (1992) Cor. 7.2 & remark, `GF-505` (`exists_mul_word_recurrent_farey_sharp`), Phase 55 §5, and Phase 57 §§1–2 are all cited accurately at their actual hypotheses, with priority left `Open`. |
| **Wave 3 Lean Interfaces** (`README.md:210–253`) | Proposed Lean statements (uncompiled) | **ACCEPT WITH MINOR REVISIONS** | All three theorem statements (`common_cut`, `cut_card`, `eventual_card`) are mathematically true as typed (including $S = \emptyset$, $0 \in S$, negative $x$, and `ℕ` truncated subtraction in `hdiam`). Update module header to Lean 4.2x repo conventions (`module`, `public import`, `@[expose] public section`) and add the `wordAt_subword` offset bridge in Wave 3 to close full C2 formalization. |
| **Finite Certificate** (`check.py`, `README.md:255–279`) | `Finite certificate` | **ACCEPT WITH MINOR REVISIONS** | Replays identically on Hail (`exit 0`, `successor pairs 197536 separated cuts 118636`, `finite copy tests 5617`) using pure integer arithmetic. Replace `assert` with an explicit `require(...)` helper so the checker also passes under `python3 -I -B -O` (currently exits 1 with `RuntimeError: Enable assertions`). |

No fatal or major mathematical defects were found in C1–C4. All findings below are minor polish, scope-clarification, or Wave 3 engineering items.

---

## 2. Independent Reconstruction & Pressure-Point Audit

### 2.1 Claim C1 — Simultaneous separation (`notes/phase78/Multipliers/README.md:27–60`)

**Reconstruction.** Fix integers $b \ge 2$, $Q \ge 1$, $N \ge 0$, and irrational $x \in \mathbb{R}$ (positive or negative). Set $D = (b+1)Q$.
1. *Strictness for irrational $x$:* If $\|q b^n x\| = 1/D$ for some $1 \le q \le Q$, then $q b^n x = a \pm 1/D$ for some $a \in \mathbb{Z}$, forcing $x = (aD \pm 1)/(q b^n D) \in \mathbb{Q}$, impossible. Hence $\ge 1/D$ is equivalent to $> 1/D$ for irrational $x$.
2. *Determinant bound:* Suppose for contradiction that for every $n \ge N$, there exist $q_n \in \{1, \ldots, Q\}$ and $a_n \in \mathbb{Z}$ with $|q_n b^n x - a_n| < 1/D$. Fix $n \ge N$ and write $y = b^n x$, $(q, a) = (q_n, a_n)$, $(r, c) = (q_{n+1}, a_{n+1})$. Then in $\mathbb{Z}$:
   $$bra - qc = q(rby - c) - br(qy - a).$$
   Since $q, r \in \{1, \ldots, Q\}$ are positive and both error terms are strictly less than $1/D$,
   $$|bra - qc| \le q|rby - c| + br|qy - a| < \frac{q + br}{D} \le \frac{Q + bQ}{(b+1)Q} = 1.$$
   Because $bra - qc \in \mathbb{Z}$, we obtain $bra = qc$, hence $c/r = b(a/q)$ in $\mathbb{Q}$.
3. *Edge cases checked:*
   - **$Q = 1$:** $q = r = 1$, $D = b+1$, $|ba - c| < (1+b)/(b+1) = 1 \implies c = ba$. Unchanged.
   - **Non-reduced fractions $a/q$ and coincident centers:** No coprimality or center distinctness is ever used; $bra - qc$ is an integer regardless of $\gcd(a,q)$ or $\gcd(c,r)$.
   - **Wraparound through $0$:** Because the proof works with the unreduced real lifts $y_n = b^n x$ and $a_n \in \mathbb{Z}$ rather than modulo $1$, $y_{n+1} = b y_n$ and $c/r = b(a/q)$ hold as exact equalities in $\mathbb{R}$ with zero wraparound cases.
   - **Error transport with changing denominators:** Set $e_n = b^n x - a_n/q_n$. Then for every $n \ge N$,
     $$e_{n+1} = b^{n+1} x - \frac{a_{n+1}}{q_{n+1}} = b \cdot b^n x - b \frac{a_n}{q_n} = b e_n,$$
     even when $q_{n+1} \ne q_n$. By induction $e_{N+j} = b^j e_N$ for all $j \ge 0$, while $|e_{N+j}| = |q_{N+j} b^{N+j} x - a_{N+j}| / q_{N+j} < 1/(q_{N+j} D) \le 1/D < 1$. If $e_N \ne 0$, choosing $j$ with $b^j \ge 1/|e_N|$ yields $|e_{N+j}| \ge 1 > 1/D$, contradiction. Hence $e_N = 0$, so $x = a_N/(q_N b^N) \in \mathbb{Q}$, contradicting irrationality.
   - **Boundary strictness witness ($b=2, Q=1, y=1/3$):** $D = 3$, $1/D = 1/3$. At cut $0$, $|1 \cdot (1/3) - 0| = 1/3$ ($a=0$); at cut $1$, $|1 \cdot (2/3) - 1| = 1/3$ ($c=1$); here $ba/q = 0 \ne 1 = c/r$ and $|bra - qc| = 1$. Strict `< 1/D` is essential. For $x = 0$, every cut fails and in base 2 all $M$ multiples avoid `1`, violating $E \le A(k) = 1$ for $M > 1$.

**Verdict:** **ACCEPT**. Zero gaps.

---

### 2.2 Claim C2 — Finite injection and the two exceptional sets (`notes/phase78/Multipliers/README.md:3–25, 62–90`)

**Reconstruction.**
1. *Displayed $k$ and coprimality (`README.md:18–25`):* For $b \ge 2$ and $M \ge 1$, $\gcd(b, b+1) = 1$ implies $(b+1)M$ is never a power of $b$. Thus $k = 1 + \lfloor \log_b((b+1)M) \rfloor$ satisfies $b^{k-1} < (b+1)M < b^k$ strictly (and $k \ge 1$). Any $k \ge 0$ with $b^k \ge (b+1)M$ also forces $k \ge 1$ (since $(b+1)M \ge 3$), as does $b^k \ge (b+1)(M-1)$ for $M > 1$. Non-monotonicity of $A_F(k)$ is genuine (e.g., binary $F = \{00, 01, 10\}$ has $A_F(1) = 2 > 1 = A_F(2)$), so larger $k$ yield distinct, sometimes sharper bounds.
2. *Separation and strict half-open cylinder inequality (`README.md:64–77`):* Let $S \subseteq I = \{H,\ldots,H+M-1\}$ be the counted set and $N = \max(\{0\} \cup \{N_m : m \in S\})$. Apply C1 with $Q = M$ (or $Q = M-1$ when $M > 1$) at starting cut $N$ to obtain $n \ge N$ with $\|q b^n x\| \ge 1/D$ for all $1 \le q \le Q$, $D = (b+1)Q$. For any $m > l$ in $S$, we have $1 \le m - l \le M - 1 \le Q$. Putting $u_m = \{m b^n x\} \in [0, 1)$ gives
   $$u_m - u_l = (m-l) b^n x - (\lfloor m b^n x \rfloor - \lfloor l b^n x \rfloor) \equiv (m-l) b^n x \pmod 1,$$
   valid for arbitrary real $x$ (positive or negative). Hence
   $$|u_m - u_l| \ge \|u_m - u_l\| = \|(m-l) b^n x\| \ge 1/D.$$
   If $u_m, u_l$ share the same length-$k$ code $c = \lfloor b^k u_m \rfloor = \lfloor b^k u_l \rfloor$, then $u_m, u_l \in [c/b^k, (c+1)/b^k)$. Because the upper endpoint is strictly excluded, both $u_m - u_l < (c+1)/b^k - c/b^k = b^{-k}$ and $u_l - u_m < b^{-k}$, giving the **strict** inequality $|u_m - u_l| < b^{-k} \le 1/D$ (even if one point lay at the lower endpoint $c/b^k$ or if $b^k = D$), contradicting $|u_m - u_l| \ge 1/D$. For $M = 1$, there are no pairs $m > l$ in $S$, so the code map is vacuously injective (even for $k = 0$).
3. *Subword-offset identity (verified for all real $y$, including negative $x$, `README.md:78–80`):* Let $y = mx \in \mathbb{R}$, $u = \{b^n y\} \in [0, 1)$, and $C = \lfloor b^k u \rfloor = \sum_{j=0}^{k-1} d_j b^{k-1-j}$ ($0 \le d_j < b$), so $b^k u = C + \theta$ with $\theta \in [0, 1)$. For any offset $i \ge 0$ and length $L \ge 1$ with $i + L \le k$:
   $$b^i u = \sum_{j=0}^{i-1} d_j b^{i-1-j} + R, \qquad R := \sum_{j=i}^{k-1} d_j b^{i-1-j} + \frac{\theta}{b^{k-i}}.$$
   Here the first sum is an integer and $0 \le R \le (1 - b^{-(k-i)}) + \theta b^{-(k-i)} < 1$, so $R = \{b^i u\} = \{b^{n+i} y\}$ (since $b^i u - b^{n+i} y = -b^i \lfloor b^n y \rfloor \in \mathbb{Z}$, regardless of the sign of $y$). Multiplying by $b^L$:
   $$b^L \{b^{n+i} y\} = b^L R = \sum_{r=0}^{L-1} d_{i+r} b^{L-1-r} + \left(\sum_{j=i+L}^{k-1} d_j b^{i+L-1-j} + \frac{\theta}{b^{k-i-L}}\right).$$
   The bracketed tail lies in $[0, 1)$, so $\lfloor b^L \{b^{n+i} y\} \rfloor = \sum_{r=0}^{L-1} d_{i+r} b^{L-1-r} = \lfloor C / b^{k-i-L} \rfloor \bmod b^L$. Thus a forbidden subword $w \in F$ of length $L$ at offset $i$ inside the length-$k$ code at cut $n$ literally occurs at cut $n+i \ge N \ge N_m$ of $mx$, contradiction.
4. *Edge cases & union bound (`README.md:80–89`):*
   - When $k < \min_{w \in F} |w|$ or $F = \emptyset$, $A_F(k) = b^k > M$, so $\min(M, A_F(k)) = M$ holds trivially; for $F = \emptyset$, $E_\emptyset(I,x) = M$.
   - Failing simultaneous recurrence means $\exists w \in F$ occurring only finitely often, which is the union $\bigcup_{w \in F} S_{\{w\}}$ of size at most $\min(M, \sum_{w \in F} A_{\{w\}}(k))$ (zero for $F = \emptyset$). In base $3$ with $z = \sum_{j \ge 3} 3^{-j!}$, $m = 1$ misses `2` but repeats `1`, separating $E_{\{1,2\}}$ from $\bigcup_{w \in \{1,2\}} E_{\{w\}}$.
   - *Minor wording point (Finding F1):* Line 5 states "Repetitions have no effect", whereas line 86 writes $\sum_{w \in F} A_{\{w\}}(k)$ over a "list $F$". Duplicate entries in $F$ do not falsify the inequality (they only loosen the sum), but summing over distinct elements of $F$ keeps the bound repetition-invariant as well.

**Verdict:** **ACCEPT** (minor editorial note F1).

---

### 2.3 Claim C3 — Sharp digit exponent & factorial construction (`notes/phase78/Multipliers/README.md:91–137`)

**Reconstruction.**
1. *Single-digit upper bound (`README.md:93–101`):* For $b \ge 3$, $\alpha = \log_b(b-1)$, and $k = 1 + \lfloor \log_b((b+1)M) \rfloor < 1 + \log_b((b+1)M)$:
   $$E_{\{a\}}(I,x) \le A_{\{a\}}(k) = (b-1)^k < (b-1) \cdot (b-1)^{\log_b((b+1)M)} = (b-1)(b+1)^\alpha M^\alpha.$$
   For $b = 2$ and irrational $x$, any $m \in I$ has $m > 0$, so $mx$ is irrational. Eventual avoidance of `1` gives an all-`0` tail ($2^{N_m} mx \in \mathbb{Z}$, rational); eventual avoidance of `0` gives $\{2^n mx\} \in [1/2, 1)$ for all $n \ge N_m$, forcing $1 - \{2^{N_m} mx\} \le 2^{-j-1}$ for all $j \ge 0$, impossible since $\{2^{N_m} mx\} < 1$. Thus $E_{\{a\}}(I,x) = 0$.
2. *Factorial construction $z = \sum_{j \ge 3} b^{-j!}$ (`README.md:103–125`):*
   - *Irrationality:* $z \in (0, 1)$ has `1` at positions $j!$ ($j \ge 3$) and `0` elsewhere, with unbounded zero runs $(j+1)! - j! - 1 \to \infty$, hence not eventually periodic, hence irrational.
   - *No-carry tail expansion for fixed $m \in [1, b^h - 1]$:* Choose $J > 3$ such that $j! - (j-1)! > h$ for all $j \ge J$. Then:
     - Prefix $P_J = \sum_{j=3}^{J-1} m b^{-j!} = K b^{-(J-1)!}$ for $K \in \mathbb{Z}_{>0}$.
     - Each summand $m b^{-j!}$ ($j \ge J$) writes the width-$h$ padded base-$b$ string $s$ of $m$ on positions $j! - h + 1, \ldots, j!$. Since $J! - h + 1 \ge (J-1)! + 2$ and $(j+1)! - h + 1 \ge j! + 2$, all copies lie strictly after $(J-1)!$ on pairwise disjoint positions separated by at least one zero digit.
     - Comparing the tail $T_J = \sum_{j \ge J} m b^{-j!}$ termwise with $\sum_{t > (J-1)!} (b-1) b^{-t} = b^{-(J-1)!}$ gives $0 < T_J < b^{-(J-1)!}$ (strict because infinitely many positions are `0 < b-1`). Thus there is no carry into $P_J$ or between copies, and infinitely many zeros guarantee canonical (half-open) expansion.
   - *Exact count for $a \ne 0$:* A multiplier $m \in [1, b^h - 1]$ eventually avoids $a \ne 0$ in $mz$ iff $a$ does not occur in $s$ (else $a$ occurs in every copy $j \ge J$). Since $0^h$ avoids $a$ and is excluded from $[1, b^h - 1]$, the exact count is $(b-1)^h - 1$.
   - *Complementation for $a = 0$ via $x = 1 - z$:* For every $m \ge 1$ and $n \ge 0$, $b^n mz$ is irrational, so $\{b^n m(1-z)\} = 1 - \{b^n mz\} \in (0, 1)$ and $b\{b^n mz\} \notin \mathbb{Z}$. Hence
     $$\lfloor b\{b^n m(1-z)\} \rfloor = \lfloor b - b\{b^n mz\} \rfloor = (b-1) - \lfloor b\{b^n mz\} \rfloor.$$
     Digit `0` in $m(1-z)$ corresponds bijectively at every cut $n$ to digit $b-1 \ne 0$ in $mz$, yielding the exact same count $(b-1)^h - 1$. Meanwhile for $z$ itself, `0` always recurs in $mz$.
   - *Asymptotic sharpness:* As $h \to \infty$ with $M = b^h - 1$, $((b-1)^h - 1)/(b^h - 1)^\alpha = (1 - (b-1)^{-h})/(1 - b^{-h})^\alpha \to 1$, ruling out both any uniform exponent $< \alpha$ and any uniform $o(M^\alpha)$ bound.
3. *Padded-word characterization $0^L s 0^L$ & binary `01` control (`README.md:127–137`):*
   - For any nonempty $F$ of maximum length $L$, choosing $J$ so all gaps after $(J-1)!$ satisfy $g_j \ge 2L$ ensures every late window of length $\ell \le L$ meets at most one copy of $s$ and is a substring of $0^L s 0^L$ (including $0^\ell \sqsubseteq 0^L$), while every substring of $0^L s 0^L$ of length $\le L$ repeats in every $0^{g_j} s 0^{g_{j+1}}$. Thus $mz$ eventually avoids $F$ iff $0^L s 0^L$ avoids $F$.
   - If every $w \in F$ starts and ends with a nonzero digit, any occurrence of $w$ in $0^L s 0^L$ must begin and end inside $s$, hence lie wholly in $s$ (this holds even when $|w| > h$); and $0^h$ avoids $F$, giving exact count $A_F(h) - 1$.
   - *Minor scope note (Finding F2):* Line 103 fixes $b \ge 3$ for $z = \sum_{j \ge 3} b^{-j!}$, and line 133 then invokes `001100` in binary ($b = 2$). The no-carry proof and $0^L s 0^L$ test hold verbatim for $b = 2$ as well (only the nontrivial single-digit exponent $\alpha > 0$ needs $b \ge 3$); stating "$b \ge 2$" for the $0^L s 0^L$ paragraph removes this slight jump.
   - Binary `01` control: binary length-$k$ strings avoiding `01` are precisely $1^i 0^{k-i}$ ($0 \le i \le k$), so $A_{\{01\}}(k) = k+1$, while any infinite avoiding tail is eventually constant (all `0` or all `1`), impossible for irrational $mx$. Thus $A(k) = k+1$ coexists with $E = 0$ for every irrational $x$.

**Verdict:** **ACCEPT** (minor editorial note F2).

---

### 2.4 Claim C4 — Growth, polynomial correction, and uniform density (`notes/phase78/Multipliers/README.md:139–185`)

**Reconstruction.**
1. *Extinct case & Fekete limit (`README.md:141–158`):*
   - If $A(t) = 0$ for some $t \ge 1$, then by C2's offset property no infinite avoiding tail exists, so $E = 0$ for every interval and every $x$.
   - Otherwise $A(t) \ge 1$ for all $t \ge 1$, so $\rho = \inf_{t \ge 1} A(t)^{1/t} \ge 1$. Prefix/suffix splitting gives $A(u+v) \le A(u) A(v)$, hence for $k = jt + r$ ($0 \le r < t$), $A(k) \le A(t)^j A(r) \le A(t)^j b^r$. Taking $k$-th roots and letting $k \to \infty$ gives $\limsup A(k)^{1/k} \le A(t)^{1/t}$, then taking the infimum over $t \ge 1$ gives $A(k)^{1/k} \to \rho$.
   - For nonempty $F$, any $w \in F$ of length $L$ gives $A(L) \le b^L - 1$, so $\rho \le (b^L - 1)^{1/L} < b$. For $F = \emptyset$, $A(t) = b^t$ gives $\rho = b$.
   - With $k = 1 + \lfloor \log_b((b+1)M) \rfloor = \log_b M + O_b(1)$, $\log_b A(k) / \log_b M = (k / \log_b M)(\log_b \rho + o(1)) = \log_b \rho + o(1)$ as $M \to \infty$ (valid including $\rho = 1$), uniformly in $x, H$.
   - Explicit split bound: for fixed $t \ge 1$ and $R = A(t)^{1/t} \in [1, b]$, $A(k) \le R^{jt} b^r = R^k (b/R)^r \le b^{t-1} R^k \le b^{t-1} R (b+1)^{\log_b R} M^{\log_b R}$ (valid for all $M \ge 1$).
2. *Automaton & polynomial correction (`README.md:159–176`):*
   - Let $d = \max(\{1\} \cup \{|w| : w \in F\}) \ge 1$, and let the state set be all allowed strings of length $\le d-1$ (size $s \ge 1$, since $\emptyset$ is always allowed because all $w \in F$ are nonempty).
   - **Boundary case $d = 1$ (empty $F$ or single-digit forbidden words):** States = $\{\emptyset\}$ ($s = 1$). Appending a digit $a$, rejecting if $a \in F$, and retaining the last $\le 0$ digits returns to $\emptyset$ with multiplicity $b - |F_{\text{distinct}}|$. Because $T$ *counts digit choices*, $T = (b - |F_{\text{distinct}}|)$ is $1 \times 1$ and $e_\emptyset^T (I - zT)^{-1} \mathbf{1} = (1 - (b - |F_{\text{distinct}}|) z)^{-1} = \sum_{k \ge 0} A(k) z^k$. Works cleanly!
   - **Case $d \ge 2$:** By induction on $k$, the state after $k$ steps is the suffix of length $\min(k, d-1)$ of the allowed length-$k$ string; any newly completed $w \in F$ must be a suffix of length $\le d$, hence a suffix of $ua$. Thus $(T^k)_{\emptyset, v}$ counts allowed length-$k$ strings ending in state $v$, and $G(z) := \sum_{k \ge 0} A(k) z^k = e_\emptyset^T (I - zT)^{-1} \mathbf{1}$ in $\mathbb{Q}[[z]]$.
   - **Reduced denominator & poles:** By the adjugate formula, $G(z) = P_0(z)/Q_0(z)$ where $Q_0(z) = \det(I - zT) \in \mathbb{Z}[z]$ has $\deg Q_0 \le s$, $Q_0(0) = 1$, and $P_0(z) = e_\emptyset^T \operatorname{adj}(I - zT) \mathbf{1} \in \mathbb{Z}[z]$ has $\deg P_0 \le s-1$. Cancelling $\gcd(P_0, Q_0)$ (normalized at $0$ to $1$) yields reduced $P(z)/Q(z)$ with $Q(0) = 1$ and $p := \deg Q \le s$. In the non-extinct branch ($A(k) \ge 1$ for all $k$), $G(z)$ is not a polynomial, so $p \ge 1$. Factoring $Q(z) = \prod_{i=1}^p (1 - \lambda_i z)$ over $\mathbb{C}$ ($\lambda_i \ne 0$): $G(z)$ converges absolutely on $|z| < 1/\rho$ by $A(k)^{1/k} \to \rho$, and $Q(z) G(z) = P(z)$ holds pointwise on $|z| < 1/\rho$. Any root $z_0 = 1/\lambda_i$ with $|z_0| < 1/\rho$ would force $P(z_0) = 0$, contradicting $\gcd(P, Q) = 1$. Hence $|\lambda_i| \le \rho$ for all $i$.
   - **Coefficient & numerator bound (handles $\deg P \ge \deg Q$ and negative numerator coefficients):** Writing $Q(z)^{-1} = \sum_{m \ge 0} b_m z^m$, expanding $\prod_{i=1}^p (1 - \lambda_i z)^{-1}$ gives $|b_m| \le \binom{m+p-1}{p-1} \rho^m$ by counting weak compositions of $m$ into $p$ parts. Writing $P(z) = \sum_{j=0}^{r} c_j z^j$ ($r \le s-1$),
     $$A(k) = \left|\sum_{j=0}^{\min(r,k)} c_j b_{k-j}\right| \le \sum_{j=0}^{\min(r,k)} |c_j| \binom{k - j + p - 1}{p - 1} \rho^{k - j} \le \left(\sum_{j=0}^{r} |c_j|\right) \binom{k + p - 1}{p - 1} \rho^k,$$
     using both monotonicity of the binomial coefficient in $k - j \le k$ and $\rho \ge 1 \implies \rho^{k-j} \le \rho^k$. This requires neither nonnegativity of $c_j$ nor $\deg P < \deg Q$. Since $p \le s$ and $k = 1 + \lfloor \log_b((b+1)M) \rfloor$, $\binom{k+p-1}{p-1} = O_{b,F}((1 + \log M)^{p-1}) = O_{b,F}((1 + \log M)^{s-1})$ (well-defined at $M = 1$ since $1 + \log 1 = 1$, and at $s = 1$ giving exponent $0$), and $\rho^k \le \rho (b+1)^{\log_b \rho} M^{\log_b \rho}$, yielding $E \le A(k) = O_{b,F}((1 + \log M)^{s-1} M^{\log_b \rho})$.
   - *Minor scope note (Finding F3):* Line 159 omits an explicit reminder "In the non-extinct case ($A(t) > 0$ for all $t$)," even though lines 169 ("since all counts are positive") and 175 ("since $\rho \ge 1$") rely on the "Otherwise" branch opened at line 143.
3. *Uniform density one & aligned base-$B = b^L$ bound (`README.md:178–185`):*
   - For fixed $L \ge 1$, the singleton union bound over the $b^L$ words of length $L$ gives $O_{b,L}(M^{\beta})$ exceptions with $\beta = \log_{b^L}(b^L - 1) < 1$, uniformly in $x, H$, establishing uniform density one.
   - At aligned starts $n = Lr \equiv 0 \bmod L$, $\lfloor B \{B^r mx\} \rfloor = \lfloor b^L \{b^{Lr} mx\} \rfloor$ is the base-$B$ digit of $mx$. Applying C3 and the union bound over all $B$ digits gives at most $B(B-1)(B+1)^\beta M^\beta$ exceptions for $B \ge 3$ and $0$ for $B = 2$ (which also dominates the unaligned count). Scope disclaimers on line 184–185 are accurate.

**Verdict:** **ACCEPT** (minor editorial note F3).

---

### 2.5 Audit of Prior Results & Citations (`notes/phase78/Multipliers/README.md:187–208`)

Checked each cited source directly at its actual hypotheses:
- **`docs/representation-geometry.md#exceptional-multipliers`:** Matches the Phase 78 target and steps 1–4.
- **`notes/phase55/w1-q-allbase-priority-astra.md` §5 (line 142):** Confirms Alon–Peres (1992), GAFA 2, Corollary 7.2 and remark on pp. 26–27 give Mahler's existence result and density-one / prime / square remarks in base $b^L > 1$ for irrational $x$. Correctly labeled `External input for comparison only`; C1–C4 do not depend on it.
- **`docs/results.md#gf-505` & `NormalityChecker/Phase56ClassicalRecurrence.lean#L827`:** Verified `exists_mul_word_recurrent_farey_sharp` at line 827 gives `0 < m ∧ m ≤ b * b ^ L - b - 1 ∧ m < b ^ (L + 1) ∧ ∃ᶠ n in atTop, wordAt b L ((m : ℝ) * x) n = w` for all `2 ≤ b`, `1 ≤ L`, `w < b^L`, `Irrational x`. Lines 749–825 (`exists_mul_word_farey_before_base_factor`) indeed use the exact-successor geometric error blowup `e (k + 1) = b * e k`. Confirmed that C2's counting bound does not recover the small $b^{L+1} - b - 1$ single-word witness cap in general.
- **`notes/phase57/w1-e1-farey-lit-audit-sonnet.md` §§1–2:** Accurately cited for the Ping-Pong Farey Bridge lower construction and priority qualifications (`Open`).

No inapplicable citations found.

---

### 2.6 Wave 3 Lean Interfaces (`notes/phase78/Multipliers/README.md:210–253`)

Checked against `NormalityChecker/SimpleNormalityKernel.lean#L65`, `NormalityChecker/Basic.lean#L15`, `NormalityChecker/Phase55ClassicalRecurrence.lean`, `NormalityChecker/Phase56ClassicalRecurrence.lean`, and `NormalityChecker/Phase77Repair.lean`:

1. **`wordAt` semantic match:** In `SimpleNormalityKernel.lean:65` and `Basic.lean:15`,
   `wordAt b L y n = ⌊(b : ℝ) ^ L * Int.fract ((b : ℝ) ^ n * y)⌋₊`.
   Because `Int.fract z = z - ⌊z⌋ ∈ [0, 1)` for all `z : ℝ` (including negative `z`), `(b : ℝ)^k * Int.fract ((b : ℝ)^n * ((m : ℝ) * x)) ≥ 0`, so `Nat.floor` matches $\lfloor b^k \{b^n m x\} \rfloor$ identically for all $x \in \mathbb{R}$ (positive or negative).
2. **`hdiam : ∀ m ∈ S, ∀ l ∈ S, m - l ≤ Q` under `ℕ` truncated subtraction:** For any `m, l ∈ S`, if `m ≤ l` then `m - l = 0 ≤ Q`, while if `l < m` then `m - l` is the exact positive difference `m - l > 0` and `hdiam` requires `m - l ≤ Q`. Since both orders `(m, l)` and `(l, m)` are quantified, `hdiam` is equivalent to `max(S) - min(S) ≤ Q` (diameter $\le Q$) on `Finset ℕ`. Works for both $Q = M$ and $Q = M - 1$ ($M > 1$).
3. **`S = ∅` and `0 ∈ S` in `cut_card` and `eventual_card`:**
   - When `S = ∅`, `S.card = 0 ≤ A.card` holds trivially; `eventual_card` does **not** need `S.Nonempty` (the finite intersection `(eventually_all_finset S).mpr hmem` yields `N = 0`, `common_cut` still supplies `n ≥ 0`, and `cut_card` holds vacuously).
   - Even when `0 ∈ S`, both `cut_card` and `eventual_card` remain true! With `l = 0 < m`, `q = m - 0 = m` satisfies `0 < q ≤ Q`, `u_0 = Int.fract 0 = 0`, `u_m - u_0 = m b^n x - ⌊m b^n x⌋`, so choosing `a = ⌊m b^n x⌋ - ⌊0⌋` in `hcut` gives `1 ≤ ((b+1)*Q) * |u_m - u_0| ≤ b^k * |u_m - u_0| = |b^k * u_m - b^k * u_0| < 1` if their `wordAt` codes coincided.
   - Likewise, `cut_card` does not even need `Irrational x` (only `hcut`), which is well-factored.
4. **Minor revisions needed for Wave 3 (Findings F4, F5):**
   - **F4 (Lean 4.2x module boilerplate):** All current project Lean modules use `module`, `public import ...`, and `@[expose] public section` (cf. `Phase56ClassicalRecurrence.lean:1–10`, `Phase77Repair.lean:1–8`). Lines 219–223 use legacy `import` without `module`/`public import`/`@[expose] public section`. Also, `public import NormalityChecker.SimpleNormalityKernel` alone suffices for the statements (and avoids the heavy `Phase55`+`Phase56` compile graph unless reusing a specific private/public helper; `Finset.eventually_all` is already in Mathlib).
   - **F5 (Open subword bridge):** As lines 252–253 explicitly note, `eventual_card` formalizes only the abstract allowed-code injection (`wordAt b k ((m : ℝ) * x) n ∈ A`), not yet C2's subword-offset bridge. Adding the elementary lemma
     `(wordAt b k y n / b ^ (k - i - L)) % b ^ L = wordAt b L y (n + i)` (for `i + L ≤ k`)
     in Wave 3 will complete kernel verification of the full C2 forbidden-word bound.

**Verdict:** **ACCEPT WITH MINOR REVISIONS** (F4, F5).

---

### 2.7 Finite Certificate & Hail Replay (`notes/phase78/Multipliers/check.py`, `README.md:255–279`)

**Code audit:**
- Pure exact integer arithmetic (`divmod`, `//`, `%`, `*`, `abs`); zero floating-point operations.
- `close_centers(t, d, M, D)` (`check.py:5–9`): uses Python floor `divmod(t*q, d)` so $0 \le r < d$ even for $t < 0$; since $D = (b+1)M \ge 3 > 2$, ties $2r = d$ never pass `D * min(r, d - r) < d`, and `a + int(2*r > d)` selects the unique nearest integer with $|q(t/d) - a'| < 1/D$.
- `separation()` (`check.py:12–39`): checks $2 \le b \le 5$, $1 \le M \le 7$, $1 \le d \le 80$, $-d \le t \le d$ (including negative and unreduced fractions), verifying $b^{k-1} < D < b^k$, determinant $bra = qc$, error transport $q(btr - cd) = br(tq - ad)$, injectivity of `B*u//d` on $H = 10^{15}+3$, modular gap identity, and the strictness witness at $b = 2, Q = 1, y = 1/3$.
- `strings()` (`check.py:42–66`): checks $A_{\{01\}}(8) = 9$, `"01" not in "11"` vs `"01" in "001100"`, $A_{\{111\}}(2) = 4$, overlapping occurrences of `"11"` in `"1111"`, and exact 24-digit long division of $m(b^{-6} + b^{-24})$ plus digitwise complement $(b^{24}-1) - m(b^{18}+1)$ over $3 \le b \le 5$, $1 \le h \le 5$ ($\sum_{b=3}^5 \sum_{h=1}^5 (b^h - 1) = 358 + 1359 + 3900 = 5617$ cases). README lines 277–278 accurately qualify that the finite complement uses $b^{24}-1$ rather than the canonical expansion of a complemented rational and establishes no infinite-tail property.

**Hail replay results:**
1. Standard replay:
   ```powershell
   Get-Content -Raw notes/phase78/Multipliers/check.py | ssh hail 'python3 -B -'
   ```
   - **Exit code:** `0`
   - **Stdout:**
     ```text
     successor pairs 197536 separated cuts 118636
     finite copy tests 5617
     ```
   - Matches `README.md:268–269` byte-for-byte.
2. Optimized-mode check (`-O`):
   ```powershell
   Get-Content -Raw notes/phase78/Multipliers/check.py | ssh hail 'python3 -B -O -'
   ```
   - **Exit code:** `1`
   - **Stderr:** `RuntimeError: Enable assertions` (from `check.py:70–71`).
   - While lines 70–71 prevent silent assertion stripping under `-O`, project checkers (e.g., `scripts/phase55_w1_q_allbase_astra.py`) prefer an explicit `require(cond, msg)` helper without `assert` statements so the exact same verification executes and passes under both `python3 -B` and `python3 -I -B -O` (Finding F6).

**Verdict:** **ACCEPT WITH MINOR REVISIONS** (F6; optional coverage note F7).

---

## 3. Structured Findings Ledger

| ID | Claim | Path & Lines | Classification | Failed Implication / Gap | Explicit Witness / Proof | Smallest Defensible Correction |
| --- | --- | --- | --- | --- | --- | --- |
| **F1** | C2 | `notes/phase78/Multipliers/README.md:5, 86` | Incomplete proof / unstated hypothesis (minor wording) | Line 5 states "Repetitions have no effect" on list $F$, while line 86 bounds the union by $\sum_{w \in F} A_{\{w\}}(k)$. If $F$ contains duplicates, summing over list indices inflates the upper bound (the inequality remains true, but the stated bound is not repetition-invariant). | For $F = [1, 1]$ in base 3, $E_{\{1\}} \le A_{\{1\}}(k) = 2^k$, whereas a list-indexed sum gives $2 \cdot 2^k$. | Clarify at line 86 that the sum runs over distinct $w \in F$ (or deduplicate $F$ at line 5). |
| **F2** | C3 | `notes/phase78/Multipliers/README.md:103, 127–133` | Incomplete proof / unstated hypothesis (minor scope) | Line 103 fixes $b \ge 3$ for $z = \sum_{j \ge 3} b^{-j!}$, and line 133 then illustrates the $0^L s 0^L$ test with binary ($b = 2$) `001100` for `01` without noting that the no-carry tail expansion of $z$ also holds at $b = 2$. | At $b = 2$, $z = \sum_{j \ge 3} 2^{-j!}$ still has $0 < T_J < 2^{-(J-1)!}$ (strict by infinitely many zero gaps), so `001100` genuinely represents $3z$'s padded block. | Add "The same no-carry expansion and $0^L s 0^L$ test hold for $b = 2$." at line 127 (or move "$b \ge 3$" to the single-digit count sentence at line 116). |
| **F3** | C4 | `notes/phase78/Multipliers/README.md:159–176` | Incomplete proof / unstated hypothesis (minor scope) | The polynomial-correction paragraph opens without restating the non-extinct hypothesis ($A(t) > 0$ for all $t \ge 1$) from line 143, though lines 169 ("since all counts are positive") and 175 ("since $\rho \ge 1$") rely on it. | For extinct $F = \{0, 1\}$ in base 2, $G(z) = 1$ has reduced denominator $1$ ($p = 0$, not $p \ge 1$), while $E = 0$ holds by line 141. | Begin line 159 with "In the non-extinct case ($A(t) > 0$ for all $t$), here is also a polynomial correction for a finite list." |
| **F4** | Wave 3 Lean interfaces | `notes/phase78/Multipliers/README.md:219–223` | Incomplete proof / unstated hypothesis (interface boilerplate) | Proposed snippet omits Lean 4.2x module headers (`module`, `public import`, `@[expose] public section`) required by all repository Lean units, and imports the heavy `Phase56ClassicalRecurrence` rather than `SimpleNormalityKernel`. | Compare `NormalityChecker/Phase56ClassicalRecurrence.lean:1–10` and `NormalityChecker/Phase77Repair.lean:1–8`. | In Wave 3, start `NormalityChecker/Phase78Multipliers.lean` with `module`, `public import NormalityChecker.SimpleNormalityKernel`, and `@[expose] public section`. |
| **F5** | Wave 3 Lean interfaces | `notes/phase78/Multipliers/README.md:239–253` | Incomplete proof / unstated hypothesis (acknowledged scope) | `eventual_card` formalizes the abstract allowed-code injection (`wordAt b k (m * x) n ∈ A`), leaving the subword-offset bridge to C2's forbidden-word statement unformalized (already acknowledged at lines 252–253). | Proof in §2.2 above shows `(wordAt b k y n / b ^ (k - i - L)) % b ^ L = wordAt b L y (n + i)` for all $y \in \mathbb{R}$ and $i + L \le k$. | Formalize `wordAt_subword` alongside `common_cut`, `cut_card`, `eventual_card` in Wave 3 so full C2 is kernel-verified. |
| **F6** | Checker | `notes/phase78/Multipliers/check.py:19, 24–25, 31, 35, 37–38, 43–46, 58–59, 65, 70–71` | Finite-only observation (minor polish) | `check.py` uses `assert` and aborts under `-O` (`RuntimeError: Enable assertions`). While it avoids silent stripping, it cannot run under `python3 -I -B -O`, unlike repo checkers that avoid `assert` altogether. | Hail run `Get-Content -Raw notes/phase78/Multipliers/check.py \| ssh hail 'python3 -B -O -'` exited 1 with `RuntimeError: Enable assertions`. | Replace `assert cond` with `def require(cond, msg=""): if not cond: raise AssertionError(msg)` and remove the `__debug__` guard so both `-B` and `-I -B -O` pass identically. |
| **F7** | Checker | `notes/phase78/Multipliers/check.py` | Finite-only observation (optional coverage) | `check.py` covers C1, C2 ($Q = M$), and C3 finite copies, but includes no regression check for C4's automaton matrix $T$ (e.g., $d = 1$ single-digit and $d \ge 2$ mixed-length $F$) or the $Q = M - 1$ variant. | Non-blocking: C4 is a self-contained `Paper proof` and does not depend on `check.py`. | Optionally add exact integer checks of $e_\emptyset^T T^k \mathbf{1} = A_F(k)$ for $d = 1$ and mixed-length $F$ in Wave 3. |

No **False statement** and no **Inapplicable citation** were found anywhere in Package C.
