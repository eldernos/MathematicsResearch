# Deterministic Joint-Test Sparse Editing and Single-Record Forced-Header Recovery

**Status:** `Paper proof` (Theorem 1.1, universal tile onset, forced-header dual-carry recovery, and parameter-scope dichotomy) + `Finite certificate` ([`verify.py`](verify.py) / [`expected.txt`](expected.txt)). Cross-model review is not independent human peer review.

---

## 1. Theorem 1.1 (Joint-Test Sparse Editor and Single-Record Forced-Header Lossless Codec)

Let $Q_1 = (a_1, c_1, c_{0,1}, m_1)$ and $Q_2 = (a_2, c_2, c_{0,2}, m_2)$ be integer quadruples with $a_j, c_j, m_j$ odd, $|a_1| \ge 3$, $|a_2| \ge 3$, and **either**:
- $a_1 \ne a_2$ (for example our primary pair $Q_1 = (3, 1, 0, 1)$ and $Q_2 = (5, 1, 0, 1)$), **or**
- $a_1 = a_2 = a$ with disjoint $2$-adic slope cosets $(m_2 m_1^{-1})(c_2 c_1^{-1})^{-1} \notin \overline{\langle a \rangle} \subset \mathbb{Z}_2^\times$ (for example $Q_1 = (3, 1, 0, 1)$ and $Q_2 = (3, -1, 0, 1)$).

Fix a protected prefix length $P \ge 0$. For every infinite binary source $A \in \{0, 1\}^{\mathbb{N}}$, both the **ordinary joint-test `C2` editor** and the **single-record forced-header lossless editor** (designating $Q_1$ for headers) deterministically produce an edited binary stream $B \in \{0, 1\}^{\mathbb{N}}$ agreeing with $A$ on $[0, P)$, together with its continuing unreset parity records $E^{(1)} = \Psi_{Q_1}^{(\infty)}(B)$ and $E^{(2)} = \Psi_{Q_2}^{(\infty)}(B)$, using $O(\log N)$ source lookahead and polynomial deterministic bit operations per prefix $N$, such that:

1. **Zero edit density, genuine base-$4$ partner joint normality, and triple product laws:** For every width $\ell \ge 1$, every $u, v, w \in \{0, 1\}^\ell$, and **both** $D = B$ and the unedited source $D = A$,
   ```math
   \frac{1}{N} d_H(A_{0:N}, B_{0:N}) \longrightarrow 0, \qquad f_N\bigl(E^{(1)}, E^{(2)}; v, w\bigr) \longrightarrow 4^{-\ell}, \qquad f_N\bigl(D, E^{(1)}, E^{(2)}; u, v, w\bigr) - 4^{-\ell} f_N(D; u) \longrightarrow 0,
   ```
   uniformly in $A \in \{0, 1\}^{\mathbb{N}}$ (with computable uniform moduli via universal joint tile search below). In particular, both marginals $E^{(1)}, E^{(2)}$ are base-$2$ normal, $(E^{(1)}, E^{(2)})$ is base-$4$ normal, and whenever $A$ is base-$2$ normal both $(A, E^{(1)}, E^{(2)})$ and $(B, E^{(1)}, E^{(2)})$ are **base-$8$ normal**.
2. **Collision-free single-record forced-header recovery and exact parameter scope:** Under the forced-header editor, a deterministic polynomial-prefix-time decoder recovers the exact unedited prefix $A_{0:N}$ from at most $N + o(N)$ bits of:
   - the **designated record $E^{(1)}$** given $(P, Q_1)$ **alone** (with **zero** knowledge of $Q_2$); or
   - the **non-designated partner record $E^{(2)}$** given $(P, Q_1, Q_2)$ (both quadruples required: omitting $Q_1$ recovers $B_{0:N}$ but leaves $A_{0:N}$ undetermined across distinct candidate designated quadruples, while omitting $Q_2$ leaves $B_{0:N}$ itself underdetermined).

---

## 2. Ordinary Joint-Test Short-Block Selection, 9-Bit Collision, and Certified Onset $L^*_{\mathrm{joint}}(2) = 4$

### 2.1 Cleared-Denominator Joint Block Predicate and Fast Observed-Window Check

Copy $A_{0:P}$ unchanged while advancing both exact integer states $S_1 = (C_{P,1}, M_{P,1})$ and $S_2 = (C_{P,2}, M_{P,2})$. From $t = P$ onward, partition sites into short blocks $[t, t + d)$ of length $d = L(t) := \max(1, \lfloor \log_2(t + 2) \rfloor)$. On a block of length $d \ge 2$ with candidate ordinary word $W \in \{0, 1\}^d$ and partner blocks $V^{(1)} = \Psi_{S_1 \bmod 2^d}^{(d)}(W)$ and $V^{(2)} = \Psi_{S_2 \bmod 2^d}^{(d)}(W)$ (exact by [`README.md`](README.md) Theorem 1.1(2)), joint level $j \in \{2, \dots, d\}$ passes iff for every width $1 \le \ell \le j$ ($z := d - \ell + 1$, $Q_4 := 4^\ell$):

```math
j \cdot \bigl|Q_4 N_{V^{(1)}, V^{(2)}}(v, w) - z\bigr| \le Q_4 z \quad \forall v, w \in \{0, 1\}^\ell,
```

```math
j \cdot \bigl|Q_4 N_{W, V^{(1)}, V^{(2)}}(u, v, w) - N_W(u)\bigr| \le Q_4 z \quad \forall u, v, w \in \{0, 1\}^\ell.
```

Checking only observed pairs $(v, w)$ and observed triples $(u, v, w)$ together with the two closed-form missing-entry guards — (i) $\#\mathrm{Obs}_\ell(V^{(1)}, V^{(2)}) < 4^\ell \implies j \le 4^\ell$, and (ii) for each observed $u$, $\#\{(v, w) : N_{W, V^{(1)}, V^{(2)}}(u, v, w) > 0\} < 4^\ell \implies j \cdot N_W(u) \le 4^\ell z$ — is Boolean-identical to full $8^\ell$ enumeration (missing $u$ has $N_W(u) = 0$ and $N_{W, V^{(1)}, V^{(2)}}(u, v, w) = 0$, contributing $0 \le 4^\ell z$). Test $j = d, d - 1, \dots, 2$ in descending order subject to $d_H(W, A_{t:t+d}) \le \lfloor d / j \rfloor$ and choose the tuple-lexicographically first passing word $W \in \{0, 1\}^d$ (copying $A_{t:t+d}$ at level $0$ if none passes), then advance **both** full integer states $S_1, S_2$ across the winning block.

### 2.2 Uniform Feasibility, Universal Joint Tiles, and Explicit 9-Bit Unreserved Collision

- **Uniform feasibility:** Fix $j \ge 2$. On any source block $A_{t:t+d}$ and any incoming state $(S_1, S_2)$ in $(\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$ (when $a_1 \ne a_2$) or in the invariant clopen reachable-coset set $\mathcal{K}_{\mathrm{reach}}(m_1, m_2)$ (when $a_1 = a_2$ with disjoint slope cosets), flip each bit of $A_{t:t+d}$ independently with probability $\frac{1}{2j}$. By Chebyshev's inequality, $\Pr(d_H > \lfloor d / j \rfloor) \le \frac{2j}{d}$ (for $d$ divisible by $j$, and $\le \frac{8j}{d}$ for all $d \ge 4j$). By [`README.md`](README.md) Theorem 2.1 / Theorem 3.2 at $\alpha = \frac{1}{2j}$ and $\varepsilon = \frac{1}{j}$, each width $\ell \in \{1, \dots, j\}$ fails the joint test with probability $\le e^{-b_\ell d} \to 0$ uniformly over all admitted states $(S_1, S_2)$. Hence for all $d \ge D_{\mathrm{joint}}(j)$, at least one feasible candidate exists for **every** source block and **every** admitted incoming state.
- **Exact certified universal joint tile $\mathrm{Cert}_{\mathrm{joint}}(4, 2) = \text{True}$:** Define $\mathrm{Cert}_{\mathrm{joint}}(M, j)$ ($M \ge j^2$) to hold when every joint residue state in $\bigl((\mathbb{Z}/2^M\mathbb{Z}) \times (\mathbb{Z}/2^M\mathbb{Z})^\times\bigr)^2$ (or $\mathcal{K}_{\mathrm{reach}} \bmod 2^M$) and every source word $X \in \{0, 1\}^M$ admits a level-$j$ joint witness within $\lfloor M / j \rfloor$ edits. For $(3, 1)$ and $(5, 1)$, [`verify.py`](verify.py) Check 5 verifies exhaustively across all $16,384$ joint states mod $16$ and all $16$ source words ($262,144$ pairs) that **$\mathrm{Cert}_{\mathrm{joint}}(4, 2) = \text{True}$**, establishing the exact onset $L^*_{\mathrm{joint}}(2) = 4$. Repeating certified tiles at level $q = 4j$ of length $b = L^*_{\mathrm{joint}}(4j)$ as in [`Phase 91 Edits`](../../phase91/Collatz/Edits/README.md) gives the computable uniform threshold $F_{\mathrm{joint}}(j) = 4 j b$ for every $d \ge F_{\mathrm{joint}}(j)$.
- **Explicit 9-bit unreserved joint collision:** At $Q_1 = (3, 1, 0, 1)$, $Q_2 = (5, 1, 0, 1)$, and $P = 0$, the first five block lengths are $1, 1, 2, 2, 3$ ($[0,1), [1,2), [2,4), [4,6), [6,9)$). On $[0, 6)$, `000000` copies to $B_{0:6} = E^{(3)}_{0:6} = E^{(5)}_{0:6} = \texttt{000000}$ with state $((0, 1), (0, 1))$. On $[6, 9)$ ($d = 3$), level $3$ fails ($3 < 4^1$? No: at $\ell = 3$, $z = 1$, $3 |64 \cdot 1 - 1| = 189 > 64$). At level $2$ ($\lfloor 3 / 2 \rfloor = 1$ edit), `000` gives $E^{(3)} = E^{(5)} = \texttt{000}$ and fails width $\ell = 1$ ($2 |4 \cdot 3 - 3| = 18 > 12$), whereas `001` gives $E^{(3)} = E^{(5)} = \texttt{001}$ and passes widths $1$ and $2$ ($2 |4 \cdot 2 - 3| = 10 \le 12$, $2 |16 \cdot 1 - 2| = 28 \le 32$). Thus **both** $A^{(0)} = \texttt{000000000}$ and $A^{(1)} = \texttt{000000001}$ emit $B_{0:9} = E^{(3)}_{0:9} = E^{(5)}_{0:9} = \texttt{000000001}$ and reach the **identical** joint outgoing state $\bigl((3, 1, 2, 3),\; (5, 1, 3, 5)\bigr)$, permanently erasing bit $A_8$ across both records!

---

## 3. Single-Record Forced Headers with Passive Dual-State Carry

To achieve lossless recovery without multi-record bit-forcing collisions:

1. **Startup:** Copy $s_0 = \max(1, P)$ bits of $A$, advancing **both** exact integer states $S_1, S_2$; initialize header debt $r = 0$.
2. **Data batch $[s, s + M)$:** Set $M := \lceil \sqrt{s(r + 1)} \rceil$. Run full ordinary joint-test `C2` blocks of length $L(t)$ while $t + L(t) \le s + M$, copying any remaining tail fragment $< L(t)$ and advancing **both** $S_1$ and $S_2$ on every emitted ordinary bit $B_i$. Let $\mu_i := A_{s+i} \oplus B_{s+i}$ ($0 \le i < M$) be the data edit mask of weight $h := \sum_{i<M} \mu_i$.
3. **Single-record header forcing $[s + M, s + M + r')$:** Put $w := \lceil \log_2(M + 1) \rceil$, $d_{\mathrm{rk}} := \lceil \log_2 \binom{M}{h} \rceil$ ($0$ when $h \in \{0, M\}$), $\Delta := w + d_{\mathrm{rk}}$, and $r' := r + \Delta$. Concatenate MSB-first: (i) $h$ in $w$ bits, (ii) the zero-based tuple-lexicographic rank of $\mu$ among weight-$h$ masks in $d_{\mathrm{rk}}$ bits, and (iii) the $r$ displaced source bits $A_{s-r : s}$ from the previous header, forming $H_{\mathrm{hdr}} \in \{0, 1\}^{r'}$. Force $E^{(1)}_{s+M : s+M+r'} = H_{\mathrm{hdr}}$ **solely through the designated state $S_1$** via its unit-slope inverse $B_i = H_{\mathrm{hdr}, i - (s+M)} \oplus (C_{i,1} \bmod 2)$, while **passively advancing $S_2$ on those very same forced ordinary bits $B_i$**! Save $A_{s+M : s+M+r'}$ for the next header and update $(s, r) \leftarrow (s + M + r', r')$.

**Why passive carry preserves joint feasibility on subsequent batches:** For $a_1 \ne a_2$, $(S_1, S_2)$ at $s' = s + M + r'$ remains in $(\mathbb{Z}_2 \times \mathbb{Z}_2^\times)^2$; for $a_1 = a_2 = a$ with disjoint slope cosets, advancing $S_1, S_2$ on any bits $B_i$ multiplies $M_{i,j}$ by $a^{E^{(j)}_i}$, keeping $(S_1, S_2)$ inside the invariant clopen set $\mathcal{K}_{\mathrm{reach}}(m_1, m_2)$. In both cases, uniform feasibility gives $h / M \to 0$, $\Delta \le w + M H_2(h / M) + 1 = o(M)$, $r = o(s)$ (by summing increments $\Delta$ over disjoint completed data intervals), $M = o(s)$, $r' = o(M)$, $s' / s \to 1$, and $s'' / s \to 1$. Hence headers, end fragments, and block seams occupy $o(N)$ sites at every prefix $N$, preserving all three convergence conclusions in Theorem 1.1(1) (replacing $B$ by $A$ alters at most $\ell$ window starts per edited or forced bit, costing $\le \ell \cdot d_H(A_{0:N}, B_{0:N}) = o(N)$).

---

## 4. Exact Decoder Scope, Complexity, and Comparison with `GF-655`

### 4.1 Exact Decoder Parameter Requirements and Negative Controls

| Observed Record | Supplied Parameters | Recoverable Objects | Why Sharper (Omitting Any Parameter Fails) |
| --- | --- | --- | --- |
| **Designated record $E^{(1)}$** | $(P, Q_1)$ **only** | $B_{0:N}$, $A_{0:N}$ (at deadline $N + o(N)$) | Causal inversion at $Q_1$ recovers $B$, and $E^{(1)}$ already contains $(h, \mathrm{rank}, A_{s-r:s})$. No trial simulation and **no knowledge of $Q_2$** are used! |
| **Partner record $E^{(2)}$** | $(P, Q_1, Q_2)$ (**both** quadruples) | $B_{0:N}$, $E^{(1)}_{0:N}$, $A_{0:N}$ (at deadline $N + o(N)$) | Step 1: invert $E^{(2)} \mapsto B$ using $Q_2$. Step 2: run $Q_1$ forward on $B \mapsto E^{(1)}$. Step 3: parse headers from $E^{(1)}$ to unrank masks and restore $A$. |
| **Partner record $E^{(2)}$** | $(P, Q_2)$ **without $Q_1$** | Edited $B_{0:N}$ **only** (**not** $A_{0:N}$) | $E^{(2)} \mapsto B$ is invertible via $Q_2$, but $B$ carries headers encoded relative to $Q_1$: evaluating candidate headers under a wrong designated quadruple $Q'_1 \ne Q_1$ produces wrong parities $E^{\prime(1)}$ and either triggers header count/rank rejection or decodes to a false source $A' \ne A$ ([`verify.py`](verify.py) Check 5). |
| **Partner record $E^{(2)}$** | $(P, Q_1)$ **without $Q_2$** | **Neither** $B_{0:N}$ **nor** $A_{0:N}$ | Without $Q_2 = (a_2, c_2, c_{0,2}, m_2)$, $E^{(2)}$ does not determine $B$ (different states $Q'_2$ map every prefix of $E^{(2)}$ to distinct ordinary prefixes $B' \ne B$). |

### 4.2 Conservative Deterministic Complexity Bounds

Let $n$ be the number of encoded output sites (or consumed parity sites), $l := L(n) + 1 = O(\log n)$, and $D$ be $l$ plus the bit length of $2 + P + \sum_{j=1}^2 (|a_j| + |c_j| + |c_{0,j}| + |m_j|)$.
- **Exact state carry & inversion:** By [`README.md`](README.md) Theorem 1.1(4), both states fit in $O(n D)$ bits; $n$ exact updates or causal inversions take $O(n^2 D^2)$ deterministic bit operations.
- **Joint `C2` block search:** At start $t < n$, block length $d \le l$ tests at most $2^d \le n + 2$ candidates across at most $d \le l$ levels, using $d$-bit trial residues reduced once per block. Even under conservative naive linear scans over observed triples ($O(d)$ entries of $O(d)$ bits per width), each `(candidate, level)` check costs $O(l^5)$ bit operations ($O(n^2 l^6)$ across at most $n$ blocks; $O(n^2 l^2 \log l)$ under single-pass balanced sorting). Source lookahead never exceeds $L(n) = O(\log n)$ bits.
- **Header binomial ranking/unranking & decoding:** Schoolbook multiplicative binomial ranking/unranking across disjoint data batches costs $O(n^3)$ bit operations and $O(n D + l^3)$ working bits. Decoding from $E^{(1)}$ maintains one state ($Q_1$); decoding from $E^{(2)}$ maintains two states ($Q_2$ then $Q_1$) and performs **zero** `C2` searches.

### 4.3 Comparison with Phase 91 `GF-655`

In [`GF-655`](../../phase91/Transducers/Editing.md), each block candidate $W$ is tested against `all(passes(W, E_q, level) for q in states)`, checking only the $2(2^\ell - 1)$ single-partner marginal characters and $2^\ell (2^\ell - 1)$ source-partner single-row characters per map. That design intentionally accommodates arbitrary lists including scaled duplicates such as $(5, 1, 0, 1)$ and $(5, -1, 0, -1)$, where $(E^{(1)}, E^{(2)})$ is trapped on the diagonal $\{(0, 0), (1, 1)\}^{\mathbb{N}}$. Theorem 1.1 here replaces separate marginal checks by the full $4^\ell$-pair and $8^\ell$-triple joint tests, controlling all $(2^\ell - 1)^2$ mixed partner Walsh characters simultaneously whenever $Q_1, Q_2$ avoid the exact same-coset degeneracy classified in [`Controls.md`](Controls.md) §§1–2.
