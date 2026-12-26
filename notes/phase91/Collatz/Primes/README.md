# Phase 91 · Prime and Reciprocal-Prime Collatz Companions: Reset Block Constructions and Continuing Carry Transfer

## Scope, Benchmark Discipline, and Evidence Labels

This note reconstructs and adversarially verifies the two prime-driven applications of the Phase 91 Collatz affine cut core ([`../Core/README.md`](../Core/README.md) and [`NormalityChecker/Phase91CollatzCut.lean`](../../../../NormalityChecker/Phase91CollatzCut.lean)):

1. **Part I (§§1–4) · Blockwise-reset prime and `GF-590` padded reciprocal-prime companions (`Lean-supported paper proof`):** Attaching an exact blockwise-reset shortcut Collatz parity block at $(c, m) = (0, 1)$ to each reversed $k$-bit prime — or to each reversed $k$-bit `GF-590` padded reciprocal-prime block $\overline{B}_2(p)$ ([`notes/phase78/Primes/README.md`](../../../phase78/Primes/README.md)) — yields unconditional explicit jointly normal base-$4$ companions across **every** intra-length ordering (including natural increasing prime order) and across **all** prefixes $N \to \infty$. Neither construction assumes prime bits behave like independent coins; both rely solely on the fair-counting specialization ($\alpha = 1/2$) of [`../Core/README.md`](../Core/README.md) Theorem 2.2, Chebyshev's prime lower bound $\pi_2(k) \ge c_0 2^k / k$, and the kernel-verified reversal equivariance theorem `NormalityChecker.Phase91CollatzCut.jointWindowCount_reverse`.
2. **Part II (§§5–8) · Continuing single-state `GF-595` / `GF-600` reciprocal-prime sums (`Paper proof` / `Conditional` / `Open` strictly separated):** Running a **single unreset** $2$-adic shortcut Collatz carry $(C_i, M_i)$ from $(0, 1)$ across the binary expansion of the fractional part of the continuing restricted-permutation reciprocal-prime sum $U = \sum_{j \ge 1} b^{-S_{j-1}} \frac{b^{k_j - 1}}{p_j}$ ([`notes/phase80/Primes/README.md`](../../../phase80/Primes/README.md), [`notes/phase81/Primes/README.md`](../../../phase81/Primes/README.md), [`notes/phase87/Reciprocal/README.md`](../../../phase87/Reciprocal/README.md)), where $b \ge 2$ is an arbitrary integer construction radix and $0 \le s_k \le k$ is the number of fixed leading base-$b$ digits per $k$-digit prime pool:
   - **Sublinear fixed-prefix regime $s_k = o(k)$ in ANY construction radix $b \ge 2$ (`Paper proof`):** Uniform $2^{-n + o(n)}$ binary cylinder bounds transfer via Borel–Cantelli and Theorem 2.2 ($\alpha = 1/2, (c, m) = (0, 1)$) to almost-sure base-$2$ normality of the **continuing** Collatz parity sequence $E = w_\infty(d(B))$ and base-$4$ joint normality of $(B, E)$.
   - **Fixed-ratio regime $s_k = \lfloor \theta k \rfloor$, $\theta \in (0, 1]$:** Almost surely, the binary digit row $B$ and the continuing parity row $E$ each satisfy $\underline{h}_{\mathrm{align}}(B; 2) = \underline{h}_{\mathrm{slide}}(B; 2) \ge 1 - \theta$ and $\underline{h}_{\mathrm{align}}(E; 2) = \underline{h}_{\mathrm{slide}}(E; 2) \ge 1 - \theta$ (`Paper proof`), and the paired base-$4$ stream $P = (B, E)$ satisfies the **unconditional elementary bound** $\underline{h}_{\mathrm{align}}(P; 4) = \underline{h}_{\mathrm{slide}}(P; 4) \ge \frac{1 - \theta}{2}$ (`Paper proof`, proved together with the complete 3-step sliding-to-aligned entropy bridge in §7.3, and equating to $\dim_{\mathrm{FS}}(P; 4) \ge \frac{1 - \theta}{2}$ via the aligned characterization of `External input` Bourke–Hitchcock–Vinodchandran 2005, §5, restated for finite alphabets and pairs in Case–Lutz 2021/2022, Theorem 4.9 & Corollary 4.10; see also Kozachinskiy–Shen 2021 for non-aligned frequencies). Upgrading the paired base-$4$ bound from $\frac{1 - \theta}{2}$ to $1 - \theta$ imports `plasma-ai/collatz`'s unrefereed subsequential proposition `entropy_rows` together with the shrinking convex-neighborhood and countable-subcover argument of `entropy_affine` (`joint_digits.tex` L488–L521 at `e501190a`), and is therefore isolated strictly as **`Conditional`** (§7.4).
   - **Continuing deterministic prime order (`Open`) and bounded-free-digit `GF-622` boundary (`Paper proof` limitation audit):** Continuing unreset Collatz parity normality in deterministic natural prime order (both for binary prime concatenations and deterministic `GF-595` sums, as well as `BC-48`, the ordinary decimal Copeland–Erdős prime concatenation, and binary Copeland–Erdős) remains **`Open`**. For the six-free-decimal-digit family `GF-622` ($b = 10, s_k = \max(0, k - 6)$ in [`notes/phase87/Reciprocal/README.md`](../../../phase87/Reciprocal/README.md)), `GF-622`'s own atomlessness and almost-sure transcendence on a box-dimension-zero support remain intact, whereas the binary cylinder exponent is $0$ ($|\mathcal{H}_{J(n)}| \le 10^{6 J(n)} = 2^{O(n / \log n)}$), so continuing binary Collatz transfer yields no automatic conclusion (§8).

**Benchmark roster discipline:** No benchmark status (`BC-01` = $\sqrt{2}$, `BC-08` = $\pi$, `BC-09` = $\ln 2$, `BC-48` = ordinary decimal concatenation of primes in increasing order) is modified here. Finite Python checks in [`../Core/check.py`](../Core/check.py) (Checks 2 and 4) are finite sanity certificates only, and cross-model review is not independent human peer review.

---

## Part I · Blockwise-Reset Reversed Prime and `GF-590` Reciprocal-Prime Companions

### 1. Exact Reversal Alignment, First-Bit Indexing, and Small-Prime Edge Checks ($p = 2, 5$)

For each bit-length $k \ge 2$, let $\mathcal{P}_k := \{p \text{ prime} : 2^{k-1} \le p < 2^k\}$ denote the shell of $k$-bit primes, with cardinality $\pi_2(k) := |\mathcal{P}_k|$. Every $p \in \mathcal{P}_k$ has standard **high-to-low** binary string $\mathrm{bin}(p) = (b_0(p), \dots, b_{k-1}(p)) \in \{0,1\}^k$ ($p = \sum_{j=0}^{k-1} b_j(p) 2^{k-1-j}$, $b_0(p) = 1$).

Because the shortcut Collatz map $T$ consumes integer bits from **least significant ($2^0$) to most significant ($2^{k-1}$)**, iterating $T^0(p), T^1(p), \dots, T^{k-1}(p)$ pairs step $i \in \{0, \dots, k - 1\}$ with the **low-first** bit $B_i(p) := \lfloor p / 2^i \rfloor \bmod 2 = b_{k-1-i}(p)$, i.e., with $\mathrm{bin}(p)^{\mathrm{rev}}$. This gives two equivalent aligned block conventions for every $k$-bit integer $x \in \{0, \dots, 2^k - 1\}$ with high-first padded $k$-bit string $\overline{w}(x) \in \{0,1\}^k$:

1. **Low-first reset pair (native $T$-step indexing, bit $0 = x \bmod 2$):**
   ```math
   B^{\mathrm{low}}(x) := \overline{w}(x)^{\mathrm{rev}} \in \{0,1\}^k, \qquad E^{\mathrm{low}}(x) := \bigl(T^0(x)\bmod 2, \dots, T^{k-1}(x)\bmod 2\bigr) = \Psi_{0,1}^{(k)}\bigl(B^{\mathrm{low}}(x)\bigr).
   ```
   Here index $0$ satisfies $E_0 = B_0 = x \bmod 2$ ($C_0 = 0$) and index $1$ satisfies $E_1 = B_1$ ($C_1 \in \{0, 2\}$ is always even; [`../Core/README.md`](../Core/README.md) §2.4).
2. **High-first reversed reset pair (standard reading order paired with reversed parities):**
   ```math
   B^{\mathrm{hi}}(x) := \overline{w}(x), \qquad E^{\mathrm{hi}}(x) := \bigl(E^{\mathrm{low}}(x)\bigr)^{\mathrm{rev}} = \bigl(T^{k-1}(x)\bmod 2, \dots, T^0(x)\bmod 2\bigr).
   ```
   By `NormalityChecker.Phase91CollatzCut.jointWindowCount_reverse` ([`../Core/README.md`](../Core/README.md) Proposition 1.2(1)), every pair of words $u, v \in \{0,1\}^\ell$ satisfies
   ```math
   N_{B^{\mathrm{hi}}(x), E^{\mathrm{hi}}(x)}(u, v) = N_{B^{\mathrm{low}}(x), E^{\mathrm{low}}(x)}(u^{\mathrm{rev}}, v^{\mathrm{rev}}),
   ```
   so simultaneous reversal preserves all marginal and joint discrepancy maxima identically.

**Small-prime checks ($p = 2$ and $p = 5$, verified in [`../Core/check.py`](../Core/check.py) Check 2):**
- **$p = 2$ ($k = 2$, unique even prime):** $\mathrm{bin}(2) = \texttt{10}$, $B^{\mathrm{low}}(2) = \texttt{01}$ ($2 = 0\cdot 1 + 1\cdot 2$), $T^0(2) = 2$ (`0`), $T^1(2) = 1$ (`1`), so $E^{\mathrm{low}}(2) = \texttt{01}$ and $E^{\mathrm{hi}}(2) = \texttt{10}$. For the `GF-590` reciprocal block $B_2(2) = \lfloor 2^3 / 2 \rfloor \bmod 4 = 0$ ($\overline{B}_2(2) = \texttt{00}$), $B^{\mathrm{low}}(0) = E^{\mathrm{low}}(0) = \texttt{00}$. In both cases $k = 2$ contributes $4$ total bits across $\mathcal{P}_2 = \{2, 3\}$, absorbed into $O(1)$ prefix bits.
- **$p = 5$ ($k = 3$, asymmetric parity check):** $\mathrm{bin}(5) = \texttt{101} = B^{\mathrm{low}}(5)$, shortcut iterates $5\ (\texttt{1}) \to 8\ (\texttt{0}) \to 4\ (\texttt{0})$, so **$E^{\mathrm{low}}(5) = \texttt{100}$** while **$E^{\mathrm{hi}}(5) = \texttt{001} \ne \texttt{100}$**. Pairing $\mathrm{bin}(x)$ with unreversed $E^{\mathrm{low}}(x)$ reverses only one row and therefore invalidates the simultaneous window-count reflection identity `jointWindowCount_reverse` ([`../Core/README.md`](../Core/README.md) Proposition 1.2(1)) on asymmetric blocks — for example at $p = 17$ ($\mathrm{bin}(17) = \texttt{10001}$, $E^{\mathrm{low}}(17) = \texttt{10100} \ne E^{\mathrm{hi}}(17) = \texttt{00101}$, verified in [`../Core/check.py`](../Core/check.py) Check 5 Bad control 2) or $p = 11$ ($\mathrm{bin}(11) = \texttt{1011}$, $B^{\mathrm{low}}(11) = E^{\mathrm{low}}(11) = \texttt{1101}$, $E^{\mathrm{hi}}(11) = \texttt{1011}$). Such a one-row reversal does **not** disprove Theorem 2.2 (which holds for the native low-first pair $(B^{\mathrm{low}}(x), E^{\mathrm{low}}(x))$); it simply loses the simultaneous-reflection transfer to high-first coordinates.

---

### 2. Theorem 2.1 (Blockwise-Reset Binary Prime Companion — Arbitrary Intra-Length Order)

**Status:** `Lean-supported paper proof` (`Phase91CollatzCut` prefix bijection + `jointWindowCount_reverse` in Lean 4; fair-counting Theorem 2.2 + Chebyshev prime lower bound on paper).

For each bit-length $k \ge 2$, let $\sigma_k = (p_{k,1}, \dots, p_{k, \pi_2(k)})$ be **any** permutation of $\mathcal{P}_k$ (in particular, natural increasing prime order $p_{k,1} < \dots < p_{k, \pi_2(k)}$). Concatenate the blockwise-reset pairs (each starting from reset state $(c, m) = (0, 1)$):

```math
\mathcal{B}_{\mathrm{prime}}^{\mathrm{low}} := \prod_{k=2}^{\infty} \prod_{r=1}^{\pi_2(k)} B^{\mathrm{low}}(p_{k,r}), \qquad \mathcal{E}_{\mathrm{prime}}^{\mathrm{low}} := \prod_{k=2}^{\infty} \prod_{r=1}^{\pi_2(k)} E^{\mathrm{low}}(p_{k,r}),
```

and $(\mathcal{B}_{\mathrm{prime}}^{\mathrm{hi}}, \mathcal{E}_{\mathrm{prime}}^{\mathrm{hi}})$ using $(B^{\mathrm{hi}}(p_{k,r}), E^{\mathrm{hi}}(p_{k,r}))$. Then across **all** integer prefixes $N \to \infty$:

1. $\mathcal{B}_{\mathrm{prime}}^{\mathrm{low}}$ and $\mathcal{B}_{\mathrm{prime}}^{\mathrm{hi}}$ are normal in base $2$;
2. $\mathcal{E}_{\mathrm{prime}}^{\mathrm{low}}$ and $\mathcal{E}_{\mathrm{prime}}^{\mathrm{hi}}$ are normal in base $2$;
3. $(\mathcal{B}_{\mathrm{prime}}^{\mathrm{low}}, \mathcal{E}_{\mathrm{prime}}^{\mathrm{low}})$ and $(\mathcal{B}_{\mathrm{prime}}^{\mathrm{hi}}, \mathcal{E}_{\mathrm{prime}}^{\mathrm{hi}})$ are **jointly normal in base $4$**.

*Proof.* Fix $\ell \ge 1$ and $\varepsilon \in (0, 1/2)$.

1. **Chebyshev density:** By Chebyshev's prime lower bound (or PNT), there exist $c_0 > 0$ and $k_0 \ge \ell + 2$ such that $\pi_2(k) \ge c_0 \frac{2^k}{k}$ for all $k \ge k_0$.
2. **Fair-input bad-word upper bound (zero prime-bit independence assumed):** By Theorem 2.2 of [`../Core/README.md`](../Core/README.md) at $\alpha = 1/2$, $(c_k, m_k) = (0, 1)$, and tolerance $\varepsilon / 2$, at most $C(\ell, \varepsilon/2) 2^k e^{-b(\ell, \varepsilon/2) k}$ words $w \in \{0,1\}^k$ belong to $\mathcal{B}_{k, \ell, \varepsilon/2}(0, 1; B)$. Likewise, for $w \sim \mathrm{Unif}(\{0,1\}^k)$ ($k \ge 2\ell$), partitioning the $k - \ell + 1$ overlapping window starts $\{0, \dots, k - \ell\}$ into the $\ell$ residue classes modulo $\ell$ produces within each residue class $\ge \lfloor k / \ell \rfloor$ **pairwise disjoint** (hence independent) $\ell$-bit windows; applying Hoeffding's inequality separately to each residue class and union-bounding over the $\ell$ classes and $2^\ell$ words $u \in \{0,1\}^\ell$ shows that at most $C_1(\ell, \varepsilon/2) 2^k e^{-b_1(\ell, \varepsilon/2) k}$ words $w \in \{0,1\}^k$ fail $\max_{u \in \{0,1\}^\ell} |f_k(w; u) - 2^{-\ell}| \le \varepsilon/2$. Because $p \mapsto B^{\mathrm{low}}(p)$ from $\mathcal{P}_k$ into $\{0,1\}^k$ is injective (and `jointWindowCount_reverse` transfers the exact same bound to $(B^{\mathrm{hi}}(p), E^{\mathrm{hi}}(p))$), the total number of $k$-bit primes failing either bound is at most $(C + C_1) 2^k e^{-b_* k}$ ($b_* := \min(b, b_1) > 0$), so their fraction in $\mathcal{P}_k$ satisfies
   ```math
   \frac{\#\{p \in \mathcal{P}_k : p \text{ fails single-row or paired } (\ell, \varepsilon/2)\}}{\pi_2(k)} \le \frac{C + C_1}{c_0} k e^{-b_* k} \longrightarrow 0 \qquad (k \to \infty),
   ```
   independently of the intra-shell permutation $\sigma_k$. On every passing prime $p \in \mathcal{P}_k$, $|f_k(E(p); v) - 2^{-\ell}| \le \varepsilon/2$ and $|f_k(B(p), E(p); u, v) - 4^{-\ell}| \le \varepsilon/2 + 2^{-\ell}(\varepsilon/2) < \varepsilon$ for all $u, v \in \{0,1\}^\ell$.
3. **All prefixes $N \to \infty$:** Let $N$ fall inside the $r$-th block ($1 \le r \le \pi_2(K)$) of shell $K$. By Chebyshev's bound, $N > \sum_{k=2}^{K-1} k \pi_2(k) \gg 2^K$ (so $2^K = O(N)$ and $K \le \log_2 N + O(1)$), and the incomplete final block has length $< K = O(\log N) = o(N)$. In the active shell $K$, **even if $\sigma_K$ places every bad prime of $\mathcal{P}_K$ first**, all bad primes in $\mathcal{P}_K$ combined contribute at most $K \cdot (C + C_1) 2^K e^{-b_* K} = O(K 2^K e^{-b_* K}) = o(2^K) = o(N)$ bits. Splitting the **completed** earlier shells $2 \le k \le K - 1$ at $k_* := \lfloor \frac{1}{2}\log_2 N \rfloor$, shells $k \le k_*$ contribute at most $\sum_{k \le k_*} k 2^k = O(k_* \sqrt{N}) = o(N)$ total bits; completed shells $k \in (k_*, K - 1]$ enter in full and therefore have vanishing bit-weighted bad-prime fraction $\le \sup_{k > k_*} \frac{C + C_1}{c_0} k e^{-b_* k} \to 0$ (contributing $o(N)$ bad bits); and every block in shells $k \in (k_*, K]$ has length $k > \frac{1}{2}\log_2 N$, leaving at most $\frac{2N}{\log_2 N} = o(N)$ block seams in $(k_*, K]$. Applying [`../Core/README.md`](../Core/README.md) Proposition 1.2(2) gives $\limsup_{N \to \infty} |f_N(\mathcal{B}_{\mathrm{prime}}, \mathcal{E}_{\mathrm{prime}}; u, v) - 4^{-\ell}| \le \varepsilon$ for all $\ell, \varepsilon$, proving joint base-$4$ normality. $\square$

---

### 3. Theorem 3.1 (Blockwise-Reset `GF-590` Padded Reciprocal-Prime Companion)

**Status:** `Lean-supported paper proof`.

Recall the binary ($b = 2$) padded reciprocal-prime block definition of `GF-590` ([`notes/phase78/Primes/README.md`](../../../phase78/Primes/README.md)): for each $k \ge 2$ and each $k$-bit prime $p \in \mathcal{P}_k$, define the $k$-bit integer and its left-zero-padded $k$-bit high-first binary word

```math
B_2(p) := \left\lfloor \frac{2^{2k - 1}}{p} \right\rfloor \bmod 2^k \in \{0, 1, \dots, 2^k - 1\}, \qquad \overline{B}_2(p) \in \{0, 1\}^k,
```

so that $C_2^{\mathrm{rec}} = \sum_{j \ge 1} B_2(p_j) 2^{-S_j}$ ($S_j = \sum_{m \le j} k_m$) has binary digit stream $\prod_j \overline{B}_2(p_j)$ (since $B_2(p) \le 2^k - 2$ for all $k \ge 2$, preventing infinite `1`-carries across blocks; [`notes/phase78/Primes/README.md`](../../../phase78/Primes/README.md) Lemma 1.1). Attach the reset shortcut Collatz parity block of $B_2(p)$ at $(c, m) = (0, 1)$:

```math
B_{\mathrm{rec}}^{\mathrm{low}}(p) := \overline{B}_2(p)^{\mathrm{rev}}, \qquad E_{\mathrm{rec}}^{\mathrm{low}}(p) := \bigl(T^0(B_2(p))\bmod 2, \dots, T^{k-1}(B_2(p))\bmod 2\bigr) = \Psi_{0,1}^{(k)}\bigl(B_{\mathrm{rec}}^{\mathrm{low}}(p)\bigr),
```

and $(B_{\mathrm{rec}}^{\mathrm{hi}}(p), E_{\mathrm{rec}}^{\mathrm{hi}}(p)) := (\overline{B}_2(p), (E_{\mathrm{rec}}^{\mathrm{low}}(p))^{\mathrm{rev}})$. Then for **every** sequence of intra-shell permutations $\sigma_k$ of $\mathcal{P}_k$ (including natural prime order, where $\mathcal{B}_{\mathrm{rec}}^{\mathrm{hi}}$ is the exact binary expansion of $C_2^{\mathrm{rec}}$!) and across **all** prefixes $N \to \infty$, the reset companions $(\mathcal{B}_{\mathrm{rec}}^{\mathrm{low}}, \mathcal{E}_{\mathrm{rec}}^{\mathrm{low}})$ and $(\mathcal{B}_{\mathrm{rec}}^{\mathrm{hi}}, \mathcal{E}_{\mathrm{rec}}^{\mathrm{hi}})$ are **jointly normal in base $4$** (and each row is normal in base $2$).

*Proof.* We first verify exact injectivity of $p \mapsto B_2(p)$ on every shell $\mathcal{P}_k$ ($k \ge 2$). At $k = 2$, $\mathcal{P}_2 = \{2, 3\}$ gives $B_2(2) = 4 \bmod 4 = 0$ ($\overline{B}_2(2) = \texttt{00}$) and $B_2(3) = \lfloor 8/3 \rfloor \bmod 4 = 2$ ($\overline{B}_2(3) = \texttt{10}$), distinct. For $k \ge 3$, every $p \in \mathcal{P}_k$ is odd, so $2^{k-1} < p < 2^k$, which implies $2^{k-1} < \frac{2^{2k-1}}{p} < 2^k$ and hence $B_2(p) = \lfloor 2^{2k-1}/p \rfloor \in \{2^{k-1}, \dots, 2^k - 2\}$ with no modular wraparound. Moreover, for any two distinct primes $p < p'$ in $\mathcal{P}_k$ ($k \ge 3$), both are odd so $p' - p \ge 2$, while $p p' < 2^{2k}$, giving

```math
\frac{2^{2k - 1}}{p} - \frac{2^{2k - 1}}{p'} = \frac{2^{2k - 1}(p' - p)}{p p'} > \frac{2^{2k - 1} \cdot 2}{2^{2k}} = 1,
```

and therefore $B_2(p) \ge B_2(p') + 1 > B_2(p')$! Thus $p \mapsto B_{\mathrm{rec}}^{\mathrm{low}}(p) \in \{0,1\}^k$ is **strictly injective** on $\mathcal{P}_k$ for every $k \ge 2$ (verified exhaustively for all primes $< 512$ in [`../Core/check.py`](../Core/check.py) Check 2; note that even in general radices where a map has bounded preimage multiplicity $\le M_0$, multiplying the bad-word count by $M_0$ gives the identical $o(\pi_2(k))$ decay). Applying Chebyshev's bound $\pi_2(k) \ge c_0 2^k / k$, Theorem 2.2 ($\alpha = 1/2, (0, 1)$, length $k$), `jointWindowCount_reverse`, and Proposition 1.2(2) identically to Theorem 2.1 completes the proof across all $\sigma_k$ and all prefixes $N \to \infty$. $\square$

---

### 4. Strict Separation from Continuing Deterministic Prime Concatenation (`Open`)

Check 2 of [`../Core/check.py`](../Core/check.py) compares continuing unreset shortcut parities at $(c, m) = (0, 1)$ against blockwise-reset prime parities across the first $12$ primes ($p_1 = 2, \dots, p_{12} = 37$, bit-lengths $k_1, \dots, k_{12}$ with cumulative shifts $S_0 := 0$ and $S_m := \sum_{j=1}^m k_j$, total length $S_{12} = 49$ bits, zero-based bit indices) under **both** bit orientations (writing $\mathrm{rev}_k(\sum_{i=0}^{k-1} b_i 2^{k-1-i}) := \sum_{i=0}^{k-1} b_i 2^i$ for the $k$-bit reversal of a padded block):

| Input fed to continuing map $\Psi_{0,1}^{(49)}$ | Concatenated integer ($S_0 = 0$) | Matched reset comparator | Carry $(C_2, M_2)$ after $p_1 = 2$ | First diff index | Disagreements |
| --- | --- | --- | :---: | ---: | ---: |
| Low-first words $\prod_{m=1}^{12} B^{\mathrm{low}}(p_m)$ (`01 11 101...`) | $\sum_{m=1}^{12} 2^{S_{m-1}} p_m$ | Chronological reset $\prod_{m=1}^{12} E^{\mathrm{low}}(p_m)$ | $(2, 3)$ | `6` (end of $p_3 = 5$) | `21 / 49` |
| Printed words $\prod_{m=1}^{12} B^{\mathrm{hi}}(p_m)$ (`10 11 101...`) | $\sum_{m=1}^{12} 2^{S_{m-1}} \mathrm{rev}_{k_m}(p_m)$ | Reversed reset $\prod_{m=1}^{12} E^{\mathrm{hi}}(p_m)$ | $(1, 3)$ | `2` (start of $p_2 = 3$) | `25 / 49` |

In Theorems 2.1 and 3.1, every prime $p \in \mathcal{P}_k$ enters at the **same reset carry** $(0, 1)$, so all $\pi_2(k)$ blocks are tested against one fixed bad set $\mathcal{B}_{k, \ell, \varepsilon/2}(0, 1; B)$ of size $\le C 2^k e^{-bk} = o(\pi_2(k))$. Without resets, the $r$-th prime enters at the path-dependent carry $(C^{(r)}, M^{(r)})$ determined by all preceding primes; because there are $2^{2k-1} \gg e^{bk}$ distinct modulo-$2^k$ states, a union bound over states fails unless one controls arithmetic correlations between consecutive primes and Collatz carries. Continuing Collatz parity normality for deterministic prime concatenations (and for `BC-48` / binary Copeland–Erdős) therefore remains **`Open`**.

---

## Part II · Continuing Single-State `GF-595` / `GF-600` Reciprocal-Prime Sums

### 5. Construction Radix $b \ge 2$ versus Binary Observation Radix $2$

Recall the continuing restricted-permutation reciprocal-prime model of `GF-595` / `GF-600` / `GF-622` ([`notes/phase80/Primes/README.md`](../../../phase80/Primes/README.md), [`notes/phase81/Primes/README.md`](../../../phase81/Primes/README.md), [`notes/phase87/Reciprocal/README.md`](../../../phase87/Reciprocal/README.md)): fix an integer **construction radix** $b \ge 2$ (including $b = 2$ and $b = 10$) and an integer sequence $0 \le s_k \le k$ ($k \ge 1$). Partition the $k$-digit base-$b$ primes $\{p \text{ prime} : b^{k-1} \le p < b^k\}$ into pools having identical leading $s_k$ base-$b$ digits (leaving $k - s_k$ trailing base-$b$ digits free), and permute each pool uniformly and independently across pools to produce the random prime sequence $(p_j(\omega))_{j \ge 1}$, where slot $j$ has deterministic length $k_j := k_b(p_j)$ and cumulative exponent $S_0 := 0$, $S_j := S_{j-1} + k_j$. Form the continuing real sum

```math
U(\omega) := \sum_{j=1}^{\infty} b^{-S_{j-1}} \frac{b^{k_j - 1}}{p_j(\omega)},
```

let $\{U(\omega)\} := U(\omega) - \lfloor U(\omega) \rfloor \in [0, 1)$, let $B(\omega) = (B_0(\omega), B_1(\omega), \dots) \in \{0, 1\}^{\mathbb{N}}$ be the canonical **binary** ($2$-adic observation radix) expansion $\{U(\omega)\} = \sum_{i=0}^\infty B_i(\omega) 2^{-(i+1)}$, and feed $B(\omega)$ continuously from index $0$ into a **single unreset $2$-adic shortcut Collatz transducer** starting at $(C_0, M_0) = (0, 1)$:

```math
E(\omega) := w_\infty\bigl(d(B(\omega))\bigr) = \Psi_{0,1}^{(\infty)}\bigl(B(\omega)\bigr) \in \{0, 1\}^{\mathbb{N}}.
```

#### Lemma 5.1 (Exact Base-$b$ to Base-$2$ Cylinder Covering Bound)

Suppose a probability measure $\mathbb{P}$ on $\mathbb{R}/\mathbb{Z}$ and parameters $0 \le \delta_M \le 1$ ($M \ge 0$, with $\delta_0 := 1$ at $M = 0$ so $b^{-0(1 - \delta_0)} = 1$ automatically) satisfy $\mathbb{P}(\{U\} \in [a b^{-M}, (a+1) b^{-M})) \le b^{-M(1 - \delta_M)}$ for all $M \ge 0$ and $0 \le a < b^M$. Then for every binary length $n \ge 1$ and every binary cylinder $u \in \{0,1\}^n$, setting $M(n) := \lfloor n / \log_2 b \rfloor \ge 0$ gives $2^{-n} \le b^{-M(n)}$, so the binary dyadic interval $[u 2^{-n}, (u+1) 2^{-n})$ intersects **at most $2$** base-$b$ grid cells of width $b^{-M(n)}$ (`check.py` Check 4 verifies $800$ multi-radix cases) and satisfies

```math
\mathbb{P}(B^n = u) \le 2 \cdot b^{-M(n)(1 - \delta_{M(n)})} \le 2 b^{1 - \delta_{M(n)}} \cdot 2^{-n(1 - \delta_{M(n)})}.
```

*Proof.* An interval of length $2^{-n} \le b^{-M(n)}$ contains at most one multiple of $b^{-M(n)}$ in its interior, hence meets at most two cells of width $b^{-M(n)}$ (at most one when $M(n) = 0$, where $n < \log_2 b$ and $\delta_0 = 1$ gives $2 \cdot b^0 = 2$). Since $M(n) > \frac{n}{\log_2 b} - 1$, we have $b^{-M(n)} < b \cdot 2^{-n}$; raising both sides to the nonnegative power $1 - \delta_{M(n)} \in [0, 1]$ yields the second inequality. $\square$

---

### 6. Theorem 6.1 (Continuing Sublinear-Prefix Transfer: $2^{-n + o(n)}$ Cylinder Law $\implies$ Continuing Joint Base-$4$ Normality)

**Status:** `Paper proof`.

Let $\mathbb{P}$ be any probability law on $B \in \{0,1\}^{\mathbb{N}}$ for which there exists a deterministic sequence $\eta_n \to 0$ ($\eta_n \ge 0$) with

```math
\sup_{u \in \{0,1\}^n} \mathbb{P}(B^n = u) \le 2^{-n(1 - \eta_n)} \qquad \text{for all } n \ge 1,
```

and let $E := \Psi_{0,1}^{(\infty)}(B)$ be the **continuing single-state** shortcut Collatz parity partner of $B$ at $(c, m) = (0, 1)$. Then for $\mathbb{P}$-almost every realization:

1. $B$ is normal in base $2$;
2. The continuing unreset Collatz parity stream $E$ is normal in base $2$;
3. The paired stream $(B, E)$ is **jointly normal in base $4$**.

In particular, by the uniform base-$b$ cylinder bounds of `GF-595` / `GF-600` / Phase 87 ([`notes/phase80/Primes/README.md`](../../../phase80/Primes/README.md), [`notes/phase81/Primes/README.md`](../../../phase81/Primes/README.md), [`notes/phase87/Reciprocal/README.md`](../../../phase87/Reciprocal/README.md)) and Lemma 5.1, for **every** construction radix $b \ge 2$ and **every** sublinear fixed-prefix schedule $s_k = o(k)$, $\{U(\omega)\}$ satisfies $\sup_{u \in \{0,1\}^n} \mathbb{P}(B^n(\omega) = u) \le 2^{-n + o(n)}$ (so dyadic rationals have probability $0$), and its **continuing unreset** binary Collatz parity sequence $E(\omega)$ is almost surely base-$2$ normal with $(B(\omega), E(\omega))$ jointly normal in base $4$.

*Proof.* Fix $\ell \ge 1$ and rational $\varepsilon \in (0, 1/2)$. For $u \sim \mathrm{Unif}(\{0,1\}^n)$ ($n \ge 2\ell$), splitting the $n - \ell + 1$ overlapping width-$\ell$ window starts into the $\ell$ residue classes modulo $\ell$ (each comprising $\ge \lfloor n / \ell \rfloor$ disjoint, independent $\ell$-bit windows) and applying Hoeffding's inequality within each residue class plus a union bound over the $\ell$ classes and $2^\ell$ words $w \in \{0,1\}^\ell$ shows that at most $C_1(\ell, \varepsilon) 2^n e^{-b_1(\ell, \varepsilon) n}$ prefixes $u \in \{0,1\}^n$ fail $\max_{w \in \{0,1\}^\ell} |f_n(u; w) - 2^{-\ell}| \le \varepsilon / 2$. By Theorem 2.2 of [`../Core/README.md`](../Core/README.md) specialized to fair uniform inputs ($\alpha = 1/2$, single unreset initial state $(c_n, m_n) = (0, 1)$, length $n$, tolerance $\varepsilon / 2$), at most $C_2(\ell, \varepsilon) 2^n e^{-b_2(\ell, \varepsilon) n}$ prefixes $u \in \{0,1\}^n$ belong to $\mathcal{B}_{n, \ell, \varepsilon/2}(0, 1; B)$. Because $E^n = \Psi_{0,1}^{(n)}(B^n)$ is evaluated on **one single continuing prefix of length $n$ starting at $(0, 1)$**, no intermediate state conditioning occurs. Writing $\mathcal{F}_{n, \ell, \varepsilon}$ for the union of the two bad sets and $b_* := \min(b_1, b_2) > 0$,

```math
\mathbb{P}(B^n \in \mathcal{F}_{n, \ell, \varepsilon}) \le |\mathcal{F}_{n, \ell, \varepsilon}| \cdot 2^{-n(1 - \eta_n)} \le (C_1 + C_2) \exp\!\bigl(-b_* n + \eta_n n \ln 2\bigr).
```

Since $\eta_n \to 0$, $\eta_n \ln 2 \le b_* / 2$ eventually, making $\sum_{n \ge 1} \mathbb{P}(B^n \in \mathcal{F}_{n, \ell, \varepsilon}) < \infty$. By Borel–Cantelli, almost surely for all large $n$ and all $u, v \in \{0,1\}^\ell$, $|f_n(E; v) - 2^{-\ell}| \le \varepsilon/2$ and $|f_n(B, E; u, v) - 4^{-\ell}| \le \varepsilon/2 + 2^{-\ell}(\varepsilon/2) < \varepsilon$. Intersecting over countable $\ell \ge 1$ and $\varepsilon \in \mathbb{Q} \cap (0, 1/2)$ finishes the proof. $\square$

---

### 7. Fixed-Ratio Schedules $s_k = \lfloor \theta k \rfloor$ ($\theta \in (0, 1]$): Unconditional Bounds, Complete Sliding-to-Aligned Entropy Bridge, and `Conditional` Upgrade

For $s_k = \lfloor \theta k \rfloor$ with fixed $\theta \in (0, 1]$ (`GF-600`, [`notes/phase81/Primes/README.md`](../../../phase81/Primes/README.md), [`notes/phase87/Reciprocal/README.md`](../../../phase87/Reciprocal/README.md)), Lemma 5.1 transfers the base-$b$ cylinder bound to the binary observation stream:

```math
\sup_{u \in \{0,1\}^n} \mathbb{P}_\theta(B^n = u) \le 2^{-(1 - \theta) n + \eta_n n}, \qquad \eta_n \longrightarrow 0.
```

### 7.1 Aligned and Sliding Empirical Block-Entropy Rates

For $Z \in \Sigma^{\mathbb{N}}$ ($|\Sigma| = q \in \{2, 4\}$), block width $L \ge 1$, and prefix length $N \ge L$, let $\hat{p}_{N, L}^{\mathrm{slide}}(Z)$ be the empirical distribution over the $N - L + 1$ overlapping windows $Z_{i:i+L}$ ($0 \le i \le N - L$), and let $\hat{p}_{N, L}^{\mathrm{align}}(Z)$ be the empirical distribution over the $m := \lfloor N / L \rfloor$ non-overlapping $L$-aligned blocks $Z_{tL : (t+1)L}$ ($0 \le t < m$). With $H_q(p) := -\sum_{w \in \Sigma^L} p(w) \log_q p(w) \in [0, L]$, set

```math
\underline{h}_{\mathrm{slide}}(Z; q) := \inf_{L \ge 1} \liminf_{N \to \infty} \frac{1}{L} H_q\bigl(\hat{p}_{N, L}^{\mathrm{slide}}(Z)\bigr), \qquad \underline{h}_{\mathrm{align}}(Z; q) := \inf_{L \ge 1} \liminf_{N \to \infty} \frac{1}{L} H_q\bigl(\hat{p}_{N, L}^{\mathrm{align}}(Z)\bigr).
```

By Bourke, Hitchcock, and Vinodchandran (2005, §5) (`External input`; restated for general finite alphabets and product pairs in Case and Lutz, *Finite-State Mutual Dimension*, arXiv:2109.14574 / Allerton 2022, Theorem 4.9 and Corollary 4.10 — distinct from their 2015 *Mutual dimension* article), finite-state dimension satisfies the **aligned** block-entropy characterization $\dim_{\mathrm{FS}}(Z; q) = \underline{h}_{\mathrm{align}}(Z; q)$. Case and Lutz (§4) credit Kozachinskiy and Shen (J. Comput. Syst. Sci. **118** (2021), 75–107) for the non-aligned sliding-window characterization; Lemma 7.2 (§7.3) below also proves $\underline{h}_{\mathrm{slide}}(Z; q) = \underline{h}_{\mathrm{align}}(Z; q)$ directly on paper.

### 7.2 Theorem 7.1 (Unconditional Prefix-Entropy, Individual-Row $1 - \theta$, and Paired $\frac{1 - \theta}{2}$ Bound)

**Status:** Items (1)–(3) `Paper proof`; identification with $\dim_{\mathrm{FS}}$ uses `External input` (BHV 2005, §5 / Case–Lutz 2021/2022, Theorem 4.9).

Under $\sup_{u \in \{0,1\}^n} \mathbb{P}_\theta(B^n = u) \le 2^{-(1 - \theta - \eta_n) n}$ ($\theta \in [0, 1]$, $\eta_n \to 0$) with $E = \Psi_{0,1}^{(\infty)}(B)$:

1. **Exact prefix-entropy preservation:** Because $\Psi_{0,1}^{(n)} : \{0,1\}^n \to \{0,1\}^n$ is a bijection, $\sup_{v \in \{0,1\}^n} \mathbb{P}_\theta(E^n = v) = \sup_{u \in \{0,1\}^n} \mathbb{P}_\theta(B^n = u) \le 2^{-(1 - \theta - \eta_n) n}$, and $H_2(E^n) = H_2(B^n) \ge (1 - \theta - \eta_n) n$ bits.
2. **Unconditional individual-row bound $\ge 1 - \theta$ on BOTH $B$ and $E$:** $\mathbb{P}_\theta$-almost surely,
   ```math
   \underline{h}_{\mathrm{align}}(B; 2) \ge 1 - \theta \qquad \text{and} \qquad \underline{h}_{\mathrm{align}}(E; 2) \ge 1 - \theta.
   ```
3. **Unconditional paired base-$4$ bound $\ge \frac{1 - \theta}{2}$:** Writing $P = (B_i, E_i)_{i \ge 0} \in (\{0,1\}^2)^{\mathbb{N}}$, $\mathbb{P}_\theta$-almost surely,
   ```math
   \underline{h}_{\mathrm{align}}(P; 4) \ge \frac{1}{2}\,\underline{h}_{\mathrm{align}}(B; 2) \ge \frac{1 - \theta}{2}.
   ```

*Proof.* (1) Immediate from bijectivity of $\Psi_{0,1}^{(n)}$. (2) Fix $Y \in \{B, E\}$, $L \ge 1$, and rational $r < 1 - \theta$. For $N \ge L$ ($m := \lfloor N / L \rfloor$, tail $t := N - mL < L$), there are at most $(m + 1)^{2^L}$ empirical count vectors $c = (c_u)_{u \in \{0,1\}^L}$ of sum $m$, and each type class has multinomial size $m! / \prod_u c_u! \le 2^{m H_2(c/m)}$ (since $1 = (\sum_u \frac{c_u}{m})^m \ge \frac{m!}{\prod_u c_u!} 2^{-m H_2(c/m)}$). Including $2^t \le 2^L$ tail completions, at most $2^L (N + 1)^{2^L} 2^{r N}$ strings $w \in \{0,1\}^N$ satisfy $\frac{1}{L} H_2(\hat{p}_{N, L}^{\mathrm{align}}(w)) \le r$. Multiplying by $2^{-(1 - \theta - \eta_N) N}$ gives $\mathbb{P}_\theta(\frac{1}{L} H_2(\hat{p}_{N, L}^{\mathrm{align}}(Y)) \le r) \le 2^L (N + 1)^{2^L} 2^{-(1 - \theta - r - \eta_N) N}$, summable over $N \ge L$ since $1 - \theta - r > 0$ and $\eta_N \to 0$; Borel–Cantelli across countable $(L, r)$ yields (2). (3) Deterministically for every $N, L$, $H_4(\hat{p}_{N, L}^{\mathrm{align}}(B, E)) = \frac{1}{2} H_2(\hat{p}_{N, L}^{\mathrm{align}}(B, E)) \ge \frac{1}{2} H_2(\hat{p}_{N, L}^{\mathrm{align}}(B))$. $\square$

### 7.3 Lemma 7.2 (Complete 3-Step Proof of the Sliding-to-Aligned Block-Entropy Bridge)

**Status:** `Paper proof`.

For **every** deterministic sequence $Z \in \Sigma^{\mathbb{N}}$ over a finite alphabet $\Sigma$ ($|\Sigma| = q \ge 2$),

```math
\underline{h}_{\mathrm{slide}}(Z; q) = \underline{h}_{\mathrm{align}}(Z; q).
```

*Proof.*
- **Step 1 ($\mathsf{s}^L$-invariant aligned weak* limit and $2L$-digit phase-shift sandwich, proving $\underline{h}_{\mathrm{slide}} \le \underline{h}_{\mathrm{align}}$):** Fix any $L \ge 1$ and choose an increasing subsequence $N_1 < N_2 < \dots$ realizing the aligned liminf $\alpha_L := \liminf_{N \to \infty} \frac{1}{L} H_q(\hat{p}_{N, L}^{\mathrm{align}}(Z)) = \lim_{j \to \infty} \frac{1}{L} H_q(\hat{p}_{N_j, L}^{\mathrm{align}}(Z))$. With $m_j := \lfloor N_j / L \rfloor$, the aligned empirical measures $\lambda_j := \frac{1}{m_j} \sum_{t=0}^{m_j - 1} \delta_{\mathsf{s}^{tL} Z} \in \mathcal{P}(\Sigma^{\mathbb{N}})$ omit only $N_j - m_j L < L$ tail symbols and (passing to a further subsequence, kept indexed by $j$) converge weakly to a measure $\lambda \in \mathcal{P}(\Sigma^{\mathbb{N}})$ that is **$\mathsf{s}^L$-invariant** ($(\mathsf{s}^L)_* \lambda = \lambda$) and satisfies $\frac{1}{L} H_q(\lambda^{(L)}) = \alpha_L$. For each phase offset $0 \le i < L$, $\lambda_{(i)} := (\mathsf{s}^i)_* \lambda$ is also $\mathsf{s}^L$-invariant, and for every $k \ge 2$ the shifted window $W_{i : i + kL}$ contains $W_{L : kL}$ and lies inside $W_{0 : (k+1)L}$, yielding the $2L$-digit sandwich
  ```math
  H_q\bigl(\lambda^{((k-1)L)}\bigr) \le H_q\bigl(\lambda_{(i)}^{(kL)}\bigr) \le H_q\bigl(\lambda^{((k+1)L)}\bigr).
  ```
  Dividing by $k$ and sending $k \to \infty$ proves $h_q(\lambda_{(i)}, \mathsf{s}^L) = h_q(\lambda, \mathsf{s}^L)$ for every $0 \le i < L$.

- **Step 2 ($\log_q L$-digit mixture affinity):** Form the shift-averaged measure $\mu := \frac{1}{L}\sum_{i=0}^{L-1} \lambda_{(i)} \in \mathcal{P}(\Sigma^{\mathbb{N}})$, which is $\mathsf{s}$-invariant since $(\mathsf{s})_* \lambda_{(L-1)} = (\mathsf{s}^L)_* \lambda = \lambda_{(0)}$. Concavity of $H_q$ and an auxiliary phase index $I \sim \mathrm{Unif}\{0, \dots, L - 1\}$ ($H_q(I) = \log_q L$) give
  ```math
  \frac{1}{L}\sum_{i=0}^{L-1} H_q\bigl(\lambda_{(i)}^{(kL)}\bigr) \le H_q\bigl(\mu^{(kL)}\bigr) \le \frac{1}{L}\sum_{i=0}^{L-1} H_q\bigl(\lambda_{(i)}^{(kL)}\bigr) + \log_q L.
  ```
  Dividing by $kL$ and letting $k \to \infty$ gives $h_q(\mu, \mathsf{s}) = \frac{1}{L} h_q(\lambda, \mathsf{s}^L) \le \frac{1}{L} H_q(\lambda^{(L)}) = \alpha_L$ (by subadditivity $h_q(\lambda, \mathsf{s}^L) = \inf_{k \ge 1} \frac{1}{k} H_q(\lambda^{(kL)}) \le H_q(\lambda^{(L)})$). Because $\hat{p}_{N_j, M}^{\mathrm{slide}}(Z) \to \mu^{(M)}$ for every fixed $M \ge 1$ (differing in total variation from $\frac{1}{L}\sum_{i=0}^{L-1}(\lambda_j)_{(i)}^{(M)}$ by at most $\frac{L + M}{N_j - M + 1} \to 0$), $\underline{h}_{\mathrm{slide}}(Z; q) \le \inf_{M \ge 1} \lim_{j \to \infty} \frac{1}{M} H_q(\hat{p}_{N_j, M}^{\mathrm{slide}}(Z)) = \inf_{M \ge 1} \frac{1}{M} H_q(\mu^{(M)}) = h_q(\mu, \mathsf{s}) \le \alpha_L$. Taking $\inf_{L \ge 1}$ proves $\underline{h}_{\mathrm{slide}}(Z; q) \le \underline{h}_{\mathrm{align}}(Z; q)$, and also records that **every aligned-minimizing subsequence induces a shift-invariant sliding limit $\mu$ with $h_q(\mu, \mathsf{s}) \le \alpha_L$**.

- **Step 3 (Offset-law convex decomposition across internal blocks, proving $\underline{h}_{\mathrm{align}} \le \underline{h}_{\mathrm{slide}}$):** Fix any $M \ge 1$ and choose an increasing subsequence $N_1 < N_2 < \dots$ realizing the sliding liminf $\beta_M := \liminf_{N \to \infty} \frac{1}{M} H_q(\hat{p}_{N, M}^{\mathrm{slide}}(Z)) = \lim_{j \to \infty} \frac{1}{M} H_q(\hat{p}_{N_j, M}^{\mathrm{slide}}(Z))$. Fix any $L > M$, take $j$ with $m_j := \lfloor N_j / L \rfloor \ge 1$, and for each internal offset $0 \le i \le L - M$ let $p_{j, i} \in \mathcal{P}(\Sigma^M)$ be the empirical law of $Z_{tL + i : tL + i + M}$ across $0 \le t < m_j$. For each phase $r \in \{0, \dots, M - 1\}$, slicing every aligned $L$-block into an $r$-symbol head, $k_r := \lfloor (L - r) / M \rfloor$ contiguous $M$-subblocks at offsets $i = r + sM \le L - M$, and a tail of length $< M$ (head and tail together comprising $\le 2(M - 1) < 2M$ symbols) gives $H_q(\hat{p}_{N_j, L}^{\mathrm{align}}(Z)) \le 2M + \sum_{i \equiv r \pmod M,\, 0 \le i \le L - M} H_q(p_{j, i})$ by subadditivity. Averaging over $r \in \{0, \dots, M - 1\}$ and dividing by $L$ gives $\frac{1}{L} H_q(\hat{p}_{N_j, L}^{\mathrm{align}}(Z)) \le \frac{2M}{L} + \frac{1}{ML} \sum_{i=0}^{L - M} H_q(p_{j, i})$. Now note that the $L - M + 1$ start sets $S_i := \{tL + i : 0 \le t < m_j\}$ ($0 \le i \le L - M$) are pairwise disjoint subsets of $\{0, \dots, N_j - M\}$, each of size $m_j$ (omitting $R_j := (N_j - M + 1) - m_j(L - M + 1) \ge 0$ seam-crossing and tail starts $S_{\mathrm{rem}}$, whose empirical law $p_{j, \mathrm{rem}}$ carries weight $\frac{R_j}{N_j - M + 1}$ in $\hat{p}_{N_j, M}^{\mathrm{slide}}(Z)$). Concavity and nonnegativity $H_q(p_{j, \mathrm{rem}}) \ge 0$ yield
  ```math
  H_q\bigl(\hat{p}_{N_j, M}^{\mathrm{slide}}(Z)\bigr) \ge \frac{m_j}{N_j - M + 1}\sum_{i=0}^{L - M} H_q(p_{j, i}), \qquad \frac{1}{L} H_q\bigl(\hat{p}_{N_j, L}^{\mathrm{align}}(Z)\bigr) \le \frac{2M}{L} + \frac{N_j - M + 1}{m_j L} \cdot \frac{1}{M} H_q\bigl(\hat{p}_{N_j, M}^{\mathrm{slide}}(Z)\bigr).
  ```
  Since $\frac{N_j - M + 1}{m_j L} \to 1$ as $j \to \infty$, $\liminf_{N \to \infty} \frac{1}{L} H_q(\hat{p}_{N, L}^{\mathrm{align}}(Z)) \le \liminf_{j \to \infty} \frac{1}{L} H_q(\hat{p}_{N_j, L}^{\mathrm{align}}(Z)) \le \frac{2M}{L} + \beta_M$. Taking $\inf_{L \ge 1}$ ($L \to \infty$) and then $\inf_{M \ge 1}$ proves $\underline{h}_{\mathrm{align}}(Z; q) \le \underline{h}_{\mathrm{slide}}(Z; q)$. $\square$

### 7.4 Proposition 7.3 (`Conditional` Upgrade of the Paired Base-$4$ Bound from $\frac{1 - \theta}{2}$ to $1 - \theta$)

**Status:** **`Conditional`** (imports `plasma-ai/collatz`'s unrefereed subsequential proposition `entropy_rows`, `joint_digits.tex` L103–L119 at `356812b5` / L107–L123 at `e501190a`, together with the shrinking convex-neighborhood and countable-subcover argument in `entropy_affine` L488–L521 at `e501190a`, audited in [`../Core/Provenance.md`](../Core/Provenance.md) §2.2; uses `External input` BHV 2005 §5 / Case–Lutz 2021/2022 Corollary 4.10 for $\dim_{\mathrm{FS}}$).

1. **Exact imported subsequential statement (`entropy_rows`):** Along any increasing sequence $n_k \to \infty$, given laws of $X_{n_k}$ on $\{0, \dots, 2^{n_k} - 1\}$ whose expected sliding empirical pair measures $\mathbb{E}\widehat{\mu}_{n_k}(B, E)$ converge weakly on $(\{0,1\}^2)^{\mathbb{N}}$ to $\mu$, the limit $\mu = \int \mu_\omega \, d\pi(\omega)$ is shift-invariant and satisfies (in bits, $0 \le h_2(\mu_\omega) \le 2$)
   ```math
   \limsup_{k \to \infty} \frac{H_2(X_{n_k})}{n_k} \le \int \bigl(h_2(\mu_\omega) - 1\bigr)_+ \, d\pi(\omega), \qquad t_+ := \max(t, 0).
   ```
2. **Algebraic mixture obstruction to $1 - \theta / 2$, and sharp chord bound on $[0, 2]$:** Because $t \mapsto (t - 1)_+$ is **convex**, Jensen's inequality $(h_2(\mu) - 1)_+ \le \int (h_2(\mu_\omega) - 1)_+ \, d\pi(\omega)$ goes in the wrong direction to bound $h_2(\mu) - 1$ from below. Indeed, the stationary algebraic mixture $\mu_* := \theta \delta_{(0^\infty, 0^\infty)} + (1 - \theta)(\beta_{1/2} \otimes \beta_{1/2})$ satisfies $\int (h_2(\mu_\omega) - 1)_+ \, d\pi(\omega) = 1 - \theta$ while having mean entropy $h_2(\mu_*) = 2(1 - \theta)$ bits per pair ($h_4(\mu_*) = 1 - \theta$), strictly below $2 - \theta$ whenever $0 < \theta < 1$ (verified at $\theta = 1/3$ in [`../Core/check.py`](../Core/check.py) Check 4: $h_2(\mu_*) = 4/3 < 5/3$). This mixture rules out deducing $h_4(\mu) \ge 1 - \theta/2$ from the `entropy_rows` inequality alone (it makes no claim that $\mu_*$ is realized as an empirical limit of the prime model). Instead, on $t \in [0, 2]$, convexity bounds $(t - 1)_+$ above by its chord through $(0, 0)$ and $(2, 1)$:
   ```math
   (t - 1)_+ \le \frac{1}{2} t \qquad \text{for all } t \in [0, 2] \text{ (with equality at } t = 0 \text{ and } t = 2\text{)},
   ```
   giving $\int (h_2(\mu_\omega) - 1)_+ \, d\pi(\omega) \le \frac{1}{2} h_2(\mu) = h_4(\mu)$.
3. **Conditional almost-sure deduction via countable subcover and Lemma 7.2 (`joint_digits.tex` L488–L521 at `e501190a`):** Fix rational $\delta \in (0, 1 - \theta)$ and set $\mathcal{C}_\delta := \{\mu \in \mathcal{P}_{\mathsf{s}}((\{0,1\}^2)^{\mathbb{N}}) : h_4(\mu) < 1 - \theta - \delta\}$ (which need **not** be closed or compact, as $h_4$ is upper semicontinuous). For each $\mu \in \mathcal{C}_\delta$, choose a shrinking basis $\mathcal{U}_1 \supseteq \mathcal{U}_2 \supseteq \dots$ of open **convex** neighborhoods of $\mu$ defined by finitely many cylinder inequalities. Conditionally on subsequential `entropy_rows`, some $\mathcal{U}_m$ and $\eta \in (0, \delta)$ satisfy $\#\{B^n \in \{0,1\}^n : \widehat{\mu}_n(B, E) \in \mathcal{U}_m\} \le 2^{(1 - \theta - \eta) n}$ for all large $n$: otherwise taking $\eta_k \downarrow 0$ along $m = k$ yields an increasing subsequence $n_1 < n_2 < \dots$ and violating prefix lists $\mathcal{L}_k \subseteq \{0,1\}^{n_k}$ of sizes $|\mathcal{L}_k| > 2^{(1 - \theta - \eta_k) n_k}$ whose **uniform laws** place $\mathbb{E}\widehat{\mu}_{n_k}(B, E) \in \mathcal{U}_k$ by convexity (so $\mathbb{E}\widehat{\mu}_{n_k}(B, E) \Rightarrow \mu$) while $\liminf_{k \to \infty} H_2(X_{n_k})/n_k \ge 1 - \theta$, contradicting $1 - \theta \le \int (h_2(\mu_\omega) - 1)_+ \, d\pi(\omega) \le h_4(\mu) < 1 - \theta - \delta$. Because $\mathcal{P}((\{0,1\}^2)^{\mathbb{N}})$ is compact metrizable and hence **second countable**, these open neighborhoods admit a **countable subcover** $\{\mathcal{U}^{(r)} : r \ge 1\}$ of $\mathcal{C}_\delta$ with parameters $\eta^{(r)} > 0$. On each $\mathcal{U}^{(r)}$, $\mathbb{P}_\theta(\widehat{\mu}_n(B, E) \in \mathcal{U}^{(r)}) \le 2^{(1 - \theta - \eta^{(r)}) n} \cdot 2^{-(1 - \theta - \eta_n) n} = 2^{-(\eta^{(r)} - \eta_n) n}$ is summable in $n$, so Borel–Cantelli across countable $r \ge 1$ and rational $\delta > 0$ implies that $\mathbb{P}_\theta$-almost surely every weak* subsequential limit $\mu$ of $\widehat{\mu}_n(B, E)$ satisfies $h_4(\mu) \ge 1 - \theta$. Steps 1–2 of Lemma 7.2 ($\alpha_L \ge h_4(\mu, \mathsf{s})$) then yield
   ```math
   \underline{h}_{\mathrm{align}}(P; 4) = \underline{h}_{\mathrm{slide}}(P; 4) \ge 1 - \theta \qquad \bigl(\text{Conditional on Plasma }\texttt{entropy\_rows}\text{ / }\texttt{entropy\_affine}\bigr).
   ```

---

### 8. Natural Prime Order (`Open`) and the `GF-622` Six-Free-Decimal-Digit Boundary

1. **Deterministic natural increasing prime order (`Open`):** When every pool in `GF-595` / `GF-600` uses its unique increasing prime permutation ($\theta = 1$, Dirac measure $\delta_{U_{\mathrm{nat}}}$ with maximal cylinder mass $1$), Theorem 6.1 does not apply, while Theorem 7.1 holds at $\theta = 1$ with the **trivial lower bound $1 - \theta = 0$**; continuing binary Collatz parity normality of $U_{\mathrm{nat}}$ remains **`Open`**.
2. **Exact boundary check on `GF-622` (`notes/phase87/Reciprocal/README.md`):** In `GF-622`, the construction radix is $b = 10$ and $s_k = \max(0, k - 6)$ fixes all leading $k - 6$ decimal digits of each $k$-digit prime, leaving at most $6$ free trailing decimal digits per pool:
   - *Preserved `GF-622` scope:* [`notes/phase87/Reciprocal/README.md`](../../../phase87/Reciprocal/README.md) establishes that `GF-622` is atomless and almost surely transcendental on a support of **box and Hausdorff dimension $0$** ($D_- = D_+ = 0$, $s_k / k \to 1$, effective $\theta = 1$); nothing here alters that result.
   - *Failure of binary cylinder transfer:* Each prime pool has cardinality at most $10^6$ (an absolute constant cap independent of $k$, analogously checked at small scale in [`../Core/check.py`](../Core/check.py) Check 4). Because slot $j$ advances $S_j = S_{j-1} + k_j$ by $k_j \asymp \log j$ decimal places, the first $n$ binary digits ($M(n) = \lfloor n / \log_2 10 \rfloor$ decimal places) depend up to carry on $J(n) = \Theta(n / \log n)$ prime slots, spanning at most $|\mathcal{H}_{J(n)}| \le (10^6)^{J(n)} = 2^{O(n / \log n)}$ prefix configurations. Thus the maximal binary cylinder exponent is $0$ (not $1$): Theorem 6.1 does not apply, and Theorem 7.1 at $\theta = 1$ gives only the trivial lower bound $0$, yielding no normality or positive-dimension conclusion for the continuing binary Collatz parity sequence of `GF-622`.
   - *Single-stream normality alone never suffices:* Even when a binary digit sequence $B$ is normal in base $2$, normality of $B$ alone never forces normality of its continuing Collatz parity partner $E = \Psi_{0,1}^{(\infty)}(B)$: running the role-swapped parity-prescribed `C2` editor ([`../Core/README.md`](../Core/README.md) §3.1) on $E^{\mathrm{in}} = 0^\infty$ injects $o(N)$ ones into $0^\infty$, yielding a parity stream $E$ of asymptotic `1`-density $0$ (non-normal in base $2$) whose unique $2$-adic preimage $B = (\Psi_{0,1}^{(\infty)})^{-1}(E)$ is normal in base $2$.
