# Phase 59 R1-C Skeptical Review (Cross-Provider · Gemini 4 Neon)

- **Reviewer role:** Phase 59 `R1-C-SubspaceAbc-Neon` (cross-provider skeptical audit; Gemini 4 Neon).
- **Branch / baseline:** `research/phase-59-classical-digit-distribution` (HEAD `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`; Phase 58 math baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`).
- **Audited files:**
  - `notes/phase59/w1-c-subspace-abc-sol.md`
  - `scripts/phase59_w1_c_subspace_abc_sol.py`
- **Verdict:** **Accept with minor fixes**
- **Finding summary:** 0 `Critical`, 0 `Major`, 1 `Minor`, 3 `Nit`.

> **Review caveat.** This is a cross-provider AI skeptical review. Cross-model machine review is **not** independent human peer review and does not substitute for human refereeing or kernel verification of the Wave III Lean proofs.

---

## 1. Classified Findings

### Critical
None.

### Major
None.

### Minor

- **M1 (`C0`, target-exponent absorption parameter $\delta = \eta/3$ when $L > 1$):**
  - *Location:* `notes/phase59/w1-c-subspace-abc-sol.md`, line 48: *"Equivalently, one can use $\delta = \eta/3$ in the two product estimates for a target exponent $\eta$, absorb the fixed factors, then let $\eta \downarrow 0$."*
  - *Issue:* Combining $[P]_{T \cap B} \le [P]_{B \cup T} < L q^\delta$, the eventual equality $[D]_{T \cap B} = [P]_{T \cap B}^2$, and $[D]_{T \setminus B} < L q^\delta$ yields $[D]_T < L^3 q^{3\delta}$. Setting $\delta = \eta/3$ gives $[D]_T < L^3 q^\eta$. While $L = 1$ (the unshifted floor) leaves no factor to absorb, the general bounded-error statement covers fixed shifts $P + j$ ($j \ne 0$, $L = |j| + 1 \ge 2$) and the golden-ratio numerator $Z = 2p - q$ ($L = 2$), where $L^3 > 1$ cannot be absorbed into $q^\eta$ without strictly reducing $\delta$ below $\eta/3$.
  - *Impact:* Does not affect the theorem $[D]_T = q^{o(1)}$ (taking logs directly gives $\limsup_{m\to\infty} (\log [D]_T)/\log q \le \eta$, then $\eta \downarrow 0$).
  - *Fix:* Use $\delta = \eta/4$ (or any $\delta < \eta/3$) so that $L^3 q^{3\delta} < q^\eta$ eventually, or replace "absorb the fixed factors" with taking $\limsup_{m\to\infty} (\log [D]_T)/\log q \le \eta$ before letting $\eta \downarrow 0$.

### Nit

- **N1 (`C0`, Evertse 2011 Section 1 example description):**
  - *Location:* `notes/phase59/w1-c-subspace-abc-sol.md`, line 17: *"Evertse gives this normalization in Theorem 1.1, inequality (1.1), and applies it with two forms in two variables in the example immediately preceding §2."*
  - *Note:* Evertse's Theorem 1.1 (`dio2011-padicsubspace.pdf`, May 2011, inequality (1.1)) states $r \ge n \ge 2$ over $\mathbb{C}$ and $\overline{\mathbb{Q}}_p$ and directly supports the $r = n = 2$ normalization used in C0. Because Section 1's featured Example `(1.2)` ($|2^u + 3^v - 5^w| \le \max(|2^u|, |3^v|, |5^w|)^{1-\delta}$) begins in three variables $x = (2^u, 3^v, 5^w)$, double-check that the phrasing *"two forms in two variables in the example immediately preceding §2"* matches the cited page of the PDF (or cite Theorem 1.1 with $r = n = 2$ directly).
- **N2 (`C2`, odd-$q_m$ oddness of $F_m$ not asserted in the finite verifier):**
  - *Location:* `notes/phase59/w1-c-subspace-abc-sol.md`, line 210 vs. `scripts/phase59_w1_c_subspace_abc_sol.py`, lines 147–162 & 194–230.
  - *Note:* The proof of oddness of $F_m = q_m^2 + p_m q_m - p_m^2$ for odd $q_m$ is trivial ($1 + p_m - p_m^2 \equiv 1 \pmod 2$), and line 266 accurately scopes the 51 finite parity checks to $d \in \{2, 5, 8\}$. Adding a 1-line check `if q % 2 == 1: check(phi_norm % 2 == 1, (b, m))` in `quadratic_checks` would give complete finite coverage of line 210.
- **N3 (`C2`, explicit mention of leading-prefix relaxation in the one-cut control):**
  - *Location:* `notes/phase59/w1-c-subspace-abc-sol.md`, line 232.
  - *Note:* Line 232 accurately states that $N = 5q^2 - P^2$ and successive-cut normalization are omitted. For maximum clarity, it could also note explicitly that $2q \le P < 3q$ constrains only the integer-part trit (`2`) and the $H$-trit suffix $w$ (not higher fractional trits of $\sqrt{5}$), and that $q/1000 < N < q$ is stricter than the genuine upper range $0 < D < 2\sqrt{5}q$. No overclaiming is present.

---

## 2. Detailed Technical Audit

### 2.1 C0 · Unconditional $p$-adic Subspace $S$-part Proof (`lines 9–61`)

**Independent re-derivation (all load-bearing steps verified):**

1. **Archimedean place ($\infty$):** For $P > 0$ with $|P - q\alpha| \le L$ ($q = b^m \ge 1$, $\alpha = \sqrt{d}$ with $d > 0$ nonsquare), $D = dq^2 - P^2 \ne 0$, $|D| \le L(2\alpha + L)q$ (and $0 < D < 2\alpha q$ for the floor). The linear forms $L_{1,\infty} = X - \alpha Y$, $L_{2,\infty} = Y$ have real algebraic coefficients and determinant $1$, with product
   $$q|P - q\alpha| = \frac{|D|}{\alpha + P/q}, \qquad \alpha < \alpha + P/q \le 2\alpha + L.$$
2. **Base primes ($\ell \in B = \{\ell : \ell \mid b\}$):** Using $X, Y$ at every $\ell \in B$ with $|\ell|_\ell = \ell^{-1}$ gives $\prod_{\ell \in B} |P|_\ell |q|_\ell = (q [P]_B)^{-1}$, valid identically for composite $b$ and prime-power factors of $b$ since every prime factor of $q = b^m$ lies in $B$.
3. **Additional primes ($\ell \in T \setminus B$):** Since $\ell \nmid q$, $|q|_\ell = 1$.
   - *Numerator system* ($X, Y$): contributes $[P]_{T \setminus B}^{-1}$, giving $\Lambda_P = |P - q\alpha| / [P]_{B \cup T} = |D| / ((\alpha + P/q) q [P]_{B \cup T})$.
   - *Norm system* ($X - \alpha_\ell Y, X + \alpha_\ell Y$ with $\alpha_\ell \in \overline{\mathbb{Q}}_\ell$, $\alpha_\ell^2 = d$): coefficients are algebraic over $\mathbb{Q}$ in $\overline{\mathbb{Q}}_\ell$; $\det = 2\alpha_\ell \ne 0$ in characteristic zero, including at $\ell = 2$ and at ramified or square-factor primes $\ell \mid d$. (Non-unit $|\det|_\ell$ is harmless under Evertse Theorem 1.1, which allows arbitrary nonzero constants $C$.) By multiplicativity of the unique extension of $|\cdot|_\ell$ to $\overline{\mathbb{Q}}_\ell$,
     $$|P - \alpha_\ell q|_\ell \, |P + \alpha_\ell q|_\ell = |(P - \alpha_\ell q)(P + \alpha_\ell q)|_\ell = |P^2 - dq^2|_\ell = |-D|_\ell = |D|_\ell = \ell^{-v_\ell(D)}$$
     in **all** cases: split ($\alpha_\ell \in \mathbb{Q}_\ell$), inert, ramified ($\alpha_\ell \in \overline{\mathbb{Q}}_\ell \setminus \mathbb{Q}_\ell$, where the two factors are $\mathbb{Q}_\ell$-conjugates of valuation $|D|_\ell^{1/2}$ each), $\ell = 2$, and non-squarefree $d$. Both root choices $\pm \alpha_\ell$ merely swap the two forms.
   - *Independent cross-check on $\overline{\mathbb{Q}}_\ell$ vs. $\mathbb{Q}_\ell$:* (a) Passing to a finite Galois closure $F/\mathbb{Q}$ containing all coefficients and applying the number-field Subspace Theorem with $\sum_{w \mid v} [F_w : \mathbb{Q}_v] = [F : \mathbb{Q}]$ and $T \cap \mathbb{Q}^2 \subsetneq \mathbb{Q}^2$ confirms the exact inequality $\prod_{\nu \in S} |L_{1,\nu}(x) L_{2,\nu}(x)|_\nu \le C \|x\|_\infty^{-\delta}$ over $\overline{\mathbb{Q}}_\ell$ with no extra degree factor. (b) Moreover, for any non-splitting prime $\ell \in T \setminus B$ (where $d$ is not a square in $\mathbb{Q}_\ell$ and $\ell \nmid q$), elementary local arithmetic already bounds $v_\ell(D) \le v_\ell(d) + 2$ uniformly in $m$, so the Subspace Theorem is only strictly load-bearing at splitting primes $\ell \in T \setminus B$.
4. **Primitive reduction, height normalization, and order of limits:** Setting $g = \gcd(P, q)$ and $(a, v) = (P/g, q/g)$ gives a primitive integer pair with $H = \max(a, v) \le Aq$ ($A = \max(1, \alpha + L)$). Because every prime factor of $g \mid b^m$ lies in $B \subseteq S$, the product formula gives $\prod_{\nu \in S} |g|_\nu^{-2} = 1$, leaving both $\Lambda_P$ and $\Lambda_D$ invariant under division by $g$. Fixing $\delta > 0$ before varying $m$, $\Lambda \le q^{-\delta} \implies \Lambda \le A^\delta H^{-\delta}$, so by Evertse Theorem 1.1 all violating primitive pairs lie in finitely many proper $\mathbb{Q}$-lines. The line $Y = 0$ is excluded by $v \ge 1$; each remaining line fixes a rational slope $a/v = P/q \in \mathbb{Q}$, which can be hit for only finitely many $m$ (even if a primitive pair repeats) because $|P/q - \alpha| \le L/q \to 0$ and $\alpha \notin \mathbb{Q}$. Thus eventually $\Lambda_P > q^{-\delta}$ and $\Lambda_D > q^{-\delta}$, giving $[P]_{B \cup T} < L q^\delta$, $|D| > \alpha q^{1-\delta}$, and $[D]_{T \setminus B} < L q^\delta$.
5. **Base-prime valuation dominance:** For each $\ell \in B$, $[P]_{B \cup T} < L q^\delta$ for every fixed $\delta > 0$ yields $v_\ell(P) = o(m)$, whereas $v_\ell(dq^2) = v_\ell(d) + 2 m v_\ell(b) \ge 2m$ has strictly positive linear slope (for all $d > 0$ including non-squarefree $d$, and all composite $b \ge 2$). Hence $2v_\ell(P) < v_\ell(dq^2)$ eventually, and the strict ultrametric triangle inequality gives $v_\ell(D) = 2v_\ell(P)$ exactly (including at $\ell = 2$ and for signed $D$). Together with the $\delta < \eta/3$ adjustment noted in **M1**, this proves $[P]_T = q^{o(1)}$, $[D]_T = q^{o(1)}$, and $|D| = q^{1+o(1)}$.
6. **Golden ratio and fixed shifts:**
   - For $\varphi = (1+\sqrt{5})/2$, $p = \lfloor q\varphi \rfloor$, $Z = 2p - q$, $F = q^2 + pq - p^2$: verified $0 < q\sqrt{5} - Z < 2$, $Z > 0$ for all $q \ge 1$, and $5q^2 - Z^2 = 4F$, so the bounded-error C0 argument ($d = 5, L = 2$) controls $[Z]_T, [4F]_T, [F]_T = q^{o(1)}$ and $F, 4F = q^{1+o(1)}$.
   - Direct C0 control for $p$: $(X - \varphi Y, Y)$ at $\infty$ and $(X, Y)$ at all finite places gives $\Lambda_p = (q\varphi - p)/[p]_{B \cup T}$, primitive invariance holds since $g \mid q$ is $B$-supported, slope limit is $\varphi \notin \mathbb{Q}$, giving $[p]_T = q^{o(1)}$. For $\ell \in B$, $v_\ell(p) = o(m) < v_\ell(q)$ makes $v_\ell(-p^2) = 2v_\ell(p) < \min(v_\ell(pq), v_\ell(q^2))$, so $v_\ell(F) = 2v_\ell(p)$ eventually.
   - Fixed shifts $P + j$: verified $L = |j| + 1$, eventual positivity $P + j > 0$, and $D_j \ne 0$ by irrationality of $\sqrt{d}$.
7. **External input labeling:** Clearly labeled `**External input.**` (line 17) and summarized at line 5 (`Schlickewei 1977`; `Evertse 2011, Theorem 1.1`).

---

### 2.2 C1 · Conditional Ordinary Rational `abc` Radical Lemma (`lines 62–194`)

**Independent re-derivation (all steps verified):**

1. **Exact normalization & pairwise coprimality:** With $g = \gcd(P, q)$, $a = P/g$, $v = q/g$, $E = D/g^2 = dv^2 - a^2 \in \mathbb{Z} \setminus \{0\}$:
   - $\gcd(a, v) = 1 \implies \gcd(a^2, v^2) = 1 \implies h := \gcd(a^2, |E|, dv^2) = \gcd(a^2, dv^2) = \gcd(a^2, d) \mid d$. Verified prime-by-prime for non-squarefree $d$ (where $h$ can be a prime power, e.g. $b=3, d=8, m=1 \implies P=8, q=3, D=8, g=1, h=8, (A, B, C) = (8, 1, 9)$), composite $b$, and both signs of $E$ (and even $m = 0$).
   - Taking $(A, B, C) = (a^2, |E|, dv^2)/h$ when $E > 0$ and $(dv^2, |E|, a^2)/h$ when $E < 0$ yields positive integers with $A + B = C$ and $\gcd(A, B, C) = 1$. Since $A + B = C$, any common divisor of two terms divides the third, guaranteeing exact pairwise coprimality in all cases.
   - Because $h \mid d$ and $d > 0$, $d/h \ge 1$, so in both signs $C \ge dv^2 / h \ge v^2 = q^2 / g^2$ (strictly $C = a^2/h > dv^2/h \ge q^2/g^2$ when $E < 0$).
   - For shifted numerators $P_j = \lfloor q\sqrt{d} \rfloor + j$ (on the eventual range $P_j > 0$): $j \le 0 \implies D_j > 0$; $j \ge 1 \implies D_j < 0$; $D_j = 0$ is impossible since $d$ is nonsquare. $U = \alpha + |j| + 1$ and $V = (|j|+1)(2\alpha + |j| + 1)$ are verified.
2. **Radical bounds and exponents:** Since $ABC h^3 = a^2 |E| d v^2$ and every prime of $v \mid b^m$ divides $b$, every prime factor of $ABC$ divides $db \cdot a \cdot |E|$ and also $db \cdot P \cdot |D|$. Thus with $R_0 = \operatorname{rad}(db)$, $R = \operatorname{rad}(ABC)$, $W = \operatorname{rad}(P)\operatorname{rad}(|D|)$:
   $$R \le R_0 a |E| \le R_0 UV \frac{q^2}{g^3}, \qquad R \le R_0 W.$$
   Applying $C \le K(\varepsilon) R^{1+\varepsilon}$ with $K_0 = K(\varepsilon) R_0^{1+\varepsilon}$ gives:
   - $q^2/g^2 \le K_0 (UV q^2/g^3)^{1+\varepsilon} \implies g^{1+3\varepsilon} \le K_0 (UV)^{1+\varepsilon} q^{2\varepsilon} \implies g \le C_g q^{2\varepsilon/(1+3\varepsilon)}$, where $C_g = [K_0 (UV)^{1+\varepsilon}]^{1/(1+3\varepsilon)}$.
   - $q^2/g^2 \le K_0 W^{1+\varepsilon}$ with $2 - 4\varepsilon/(1+3\varepsilon) = 2(1+\varepsilon)/(1+3\varepsilon)$ gives $W \ge (K_0 C_g^2)^{-1/(1+\varepsilon)} q^{2/(1+3\varepsilon)}$.
   - Combining with $\operatorname{rad}(P) \le Uq$ and $\operatorname{rad}(|D|) \le Vq$, dividing logs by $\log q$ ($m \ge 1$), and taking $m \to \infty$ followed by $\varepsilon \downarrow 0$ yields $(\log \operatorname{rad}(P))/\log q \to 1$ and $(\log \operatorname{rad}(|D|))/\log q \to 1$.
3. **Golden ratio scope:** Applying C1 with $d = 5$ to $Z = 2p - q > 0$ (norm $4F$, with $1 \le \operatorname{rad}(4F)/\operatorname{rad}(F) \le 2$) controls $Z, 4F, F$, and accurately notes that it does **not** control $\operatorname{rad}(p)$ individually because $p(p-q) + F = q^2$ places three $O(q)$ factors ($p, p-q, F$) on the radical side.
4. **Lean 4 blueprint audit (`lines 111–188`):**
   - `RationalABC` is declared as a `Prop` structure (no `axiom`) and passed explicitly as a hypothesis in `ConditionalPowerBounds`, `ConditionalShiftedConclusion`, and `ConditionalPhiConclusion`.
   - `phiPrefix q := (Nat.sqrt (5 * q ^ 2) + q) / 2` equals $\lfloor q\varphi \rfloor$ identically for all $q \in \mathbb{N}$ (via $\lfloor (\lfloor q\sqrt{5} \rfloor + q)/2 \rfloor = \lfloor (q\sqrt{5} + q)/2 \rfloor$).
   - `Normalization` and `PowerBounds` are mathematically true under the stated premises (including at $m = 0$, where $q = 1, g = 1, v = 1$, and even when $d$ is a square provided `D ≠ 0`), and `ConditionalPowerBounds` cleanly implies both `ConditionalShiftedConclusion` and `ConditionalPhiConclusion` via the four-step Wave III roadmap (lines 190–193).
   - Evidence label: clearly marked `**Conditional.**`, with Alpöge's Dec 7 statements archive accurately described as containing proof placeholders.

---

### 2.3 C2 · Avoidance & Squarefree One-Cut Controls (`lines 195–260`)

1. **Linked-cut identities & dyadic valuations:** Verified $D_{m+k} = Q^2 D_m - 2Q P_m w - w^2$ and $Q^2 D_m - D_{m+k} = w(2Q P_m + w)$. Under eventual omission of trit $1$, $w = 2u$ is even, preserving parity of $P_m$ and contributing a factor $4$. Since $q_m^2 = 9^m \equiv 1 \pmod 8$:
   - $\sqrt{5}$: $v_2(D_m) = 0$ ($P_m$ even) and $D_m \equiv 4 \pmod 8$, $v_2(D_m) = 2$ ($P_m$ odd).
   - $\sqrt{2}$: $v_2(D_m) = 0$ ($P_m$ odd) and $1$ ($P_m$ even).
   - $\sqrt{8}$: $v_2(D_m) = 0, 2, 3$ for $P_m$ odd, $P_m \equiv 2 \pmod 4$, $P_m \equiv 0 \pmod 4$ (using $8q_m^2 \equiv 8 \pmod{16}$).
   - $\varphi$ with odd $q_m$: $F_m \equiv 1 + p_m - p_m^2 \equiv 1 \pmod 2$.
   - Constant blocks: all-0 length-$k$ block gives $P_{m+k} = 3^k P_m, D_{m+k} = 9^k D_m$; a trit $2$ resets $v_3(P_{m+1}) = v_3(D_{m+1}) = 0$; all-2 length-$k$ block gives $P_{m+k} + 1 = 3^k(P_m + 1)$. Hence C0 (for $P$ and $P+1$) excludes cofinal linear-fraction constant blocks.
2. **Conditional square-divisor equivalence:** Verified prime-by-prime $\lfloor e/2 \rfloor \le e - 1 \le 2\lfloor e/2 \rfloor$ for all $e \ge 1$, giving $s_{\max}(N) \le N/\operatorname{rad}(N) \le s_{\max}(N)^2$, so C1 excludes $s^2 \mid D_m$ with $s \ge q_m^\eta$ cofinally.
3. **Squarefree one-cut controls (`lines 222–254`):**
   - *Bijection:* On $\{2q + w + tM : 0 \le t < q/M\}$ ($M = 3^H$, $1 \le H \le \gamma m < m/2$, $w \equiv 2 \pmod 3$), any two elements satisfy $P_1 + P_2 \equiv 1 \pmod 3$, so $q \mid (P_1^2 - P_2^2) \implies q \mid (P_1 - P_2) \implies P_1 = P_2$. Since $N = (-P^2 \bmod q) \equiv -w^2 \equiv 2 \pmod 3$ avoids $0$, the map is a bijection onto $\{N \in (0, q) : N \equiv -w^2 \pmod M\}$ of equal cardinality $q/M$, and $\gcd(PN, 3) = 1$ automatically.
   - *Avoidance & sieve bound:* $N/q \in J = (1/1000, 1/2) \cup (1 - 4/81, 1 - 1/20000)$ gives $r = (P^2 \bmod q)/q = 1 - N/q \in (1/20000, 4/81) \cup (1/2, 1 - 1/1000)$, completely disjoint from $I = [0, 1/20000] \cup [4/81, 1/2]$ (cross-checked with `notes/phase58/w1-a1-ternary-union-sol.md`). For each prime $\ell \ne 3$, $\gcd(M, \ell^2) = 1$, so CRT merges divisibility by $\ell^2$ with the congruence mod $M$ into one class mod $M\ell^2$, excluding at most $q/(M\ell^2) + 1$ values of $P \in [2q, 3q)$ and at most $\theta q/(M\ell^2) + 2$ values of $N \in qJ$. Summing over $\ell \le \sqrt{3q}$ yields $\ge (\theta - (1+\theta)\sigma) q/M - 3\sqrt{3q} - 2$ survivors uniformly in $w$. Since $q/M \ge q^{1-\gamma}$ with $1 - \gamma > 1/2$, survivors grow unboundedly, and at most one satisfies $N = 5q^2 - P^2$ (since $0 < N < 2P + 1$ uniquely pins the floor).
   - *Exact rational tail & margin check:* Verified $\sum_{n \ge 25, \text{odd}} 1/n^2 < \sum_{n \ge 25, \text{odd}} 1/(n^2-1) = \frac{1}{2} \cdot \frac{1}{24} = 1/48$, and independently computed:
     - $\theta = 888299 / 1620000 \approx 0.5483327$,
     - $\theta / (1 + \theta) = 888299 / 2508299 \approx 0.3541440$,
     - $\sigma_{\text{ub}} = 23461366574108893 / 66360571526449200 \approx 0.3535438$,
     - $\theta - (1+\theta)\sigma_{\text{ub}} = 5876882935443276929 / 6323772110167512000000 \approx 9.2933 \times 10^{-4} > 0$.
   - *Constraint inventory (zero overclaiming):*
     - **Preserved:** $2q \le P < 3q$, exact $H$-trit suffix $P \equiv w \pmod{3^H}$ in $\{0,2\}$ ending in $2$, one-cut congruence $N \equiv 5q^2 - P^2 \pmod q$, norm-size bounds $q/1000 < N < q$ (hence $0 < N < 2P + 1$), raw-union avoidance $(P^2 \bmod q)/q \notin I$, coprimality $\gcd(PN, 3) = 1$, and squarefreeness of both $P$ and $N$ ($\operatorname{rad}(P) = P$, $\operatorname{rad}(N) = N$, bounded $T$-parts).
     - **Omitted:** exact equality $N = 5q^2 - P^2$, higher fractional prefix digits of $\sqrt{5}$ beyond the integer part `2`, and multi-cut / successive-cut normalization.
     - The open input from A1 (forcing a power-sized divisor on infinitely many **genuine** linked avoiding cuts) is stated plainly and without overclaim.

---

## 3. Independent Exact Verifier Replay & AST Audit

### 3.1 Environment and Commands
Executed locally on Windows (CPython 3.13.13, native Windows Python; no WSL):
- `python -I -B scripts/phase59_w1_c_subspace_abc_sol.py`
- `python -I -B -O scripts/phase59_w1_c_subspace_abc_sol.py`

### 3.2 Replay Verification & SHA-256 Receipts

| Artifact | Metric | Value | Match vs. Note |
| :--- | :--- | :--- | :--- |
| `scripts/phase59_w1_c_subspace_abc_sol.py` | Size | 13,249 bytes (LF) | Exact |
| `scripts/phase59_w1_c_subspace_abc_sol.py` | SHA-256 | `97962687f6356b366c04cca07eed9dc5d40018720bc15bbe27b3d48f4760b53a` | Exact match |
| `-I -B` and `-I -B -O` runs | Exit code / stderr | `0` / `0` bytes (both runs) | Exact match |
| `-I -B` vs. `-I -B -O` stdout | Byte identity | `True` (486 raw bytes, CRLF) | Exact match |
| Local Windows raw stdout (CRLF, 486 B) | SHA-256 | `d038bd832493c5553af19ebd328082ede2ea2958dcf5be5286c8338646d54f2b` | Windows CRLF variant of 9-line output |
| LF-normalized stdout (477 B) | SHA-256 | `27d9dd6c4ac55c16c461b22d0921541b9e60d4ebdf4ebd9310c82aa488e87b69` | **Exact match** to Hail Linux replay (477 B) |

Exact replayed stdout:
```text
AST audit passed
C0/C1 cases: sqrt=294 shifted=1139 phi=42 skipped_nonpositive=37
C0 strict-order valuation checks: 1800
C1 observed normalization factors: 1,2,3,4,5,8,9,12,18,27
C1 finite lower grid (eighths, capped at 8) for P,D,Z,F: 2,0,2,0
C2 exact parity checks: 51; linked square-divisor checks: 153
C2 linked constant-word cases: zero=19, two=22
C2 congruence certificate: 75 suffix cases; 19327 survivors; minimum 6
C2 first control (q,H,w,P,N): (729, 1, 2, 1478, 329)
```

### 3.3 Independent AST & Exactness Audit
An independent `ast.walk(ast.parse(...))` over `scripts/phase59_w1_c_subspace_abc_sol.py` confirmed:
- **0** `ast.Assert` nodes (no `-O`-sensitive checks).
- **0** `ast.Div` nodes and **0** `AugAssign` true-division nodes (`/` and `/=` absent).
- **0** `float` or `complex` literals, names, attributes, or imports; **0** `eval`, `exec`, or `__import__` calls.
- Allowed imports only: `ast`, `fractions.Fraction`, `itertools.product`, `math.gcd`, `math.isqrt`, `math.prod`, `pathlib.Path`.
- Manual inspection of every `**` operator in the script confirmed all exponents are nonnegative integers (no runtime `int ** negative_int` float promotion).
- Independent recomputation confirmed all reported counts (`294 = 6×7×7`, `42 = 6×7`, `1139 + 37 = 1176 = 294×4`, `51 = 3×17`, `153 = 51×3`, `75` suffix cases), the first control `(729, 1, 2, 1478, 329)` (squarefree $1478 = 2 \cdot 739$, $329 = 7 \cdot 47$, raw residue $400/729 \notin I$, exact norm $5\cdot 729^2 - 1478^2 = 472721$), and passed an expanded stress test of C1 normalization across $b \in \{2, 6, 10, 12, 30\}$, non-squarefree $d \in \{8, 12, 18, 20, 27, 48, 50, 72, 108\}$, $m \in \{0, 1, 2, 5, 10\}$, and shifts $j \in \{-10, -3, -1, 0, 1, 3, 10\}$.
