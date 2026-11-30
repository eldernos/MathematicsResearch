# Phase 29 Track E3 — Carefully Scoped Cryptographic Distinguishers on Toy Seeded Generators and Toy Hash Functions

## 0. Strict Scope, Zero-Overclaim Statement, and Evidence Labels

> **Scope and zero-overclaim boundary (mandatory):**
> 1. **Normality of a public computable number provides zero secret entropy and does not establish cryptographic security.** A fixed computable normal number — even one with a kernel-verified proof of full normality ([ST-11](../../docs/results.md#st-11)) and a Lean-supported discrepancy rate ([ST-28](../../docs/results.md#st-28)), such as the Stoneham number $\alpha(2, 3)$ — is completely deterministic and has $0$ bits of min-entropy. Any polynomial-time distinguisher knowing its description computes the leading $\ell$ digits and distinguishes it from the uniform distribution $U_\ell$ on $\{0, 1\}^\ell$ with advantage $1 - 2^{-\ell}$. Normality is an asymptotic frequency property of a single deterministic orbit; it yields neither a cryptographically secure pseudorandom generator (PRG) nor unpredictability nor collision resistance.
> 2. **Toy mathematical constructions only.** Every generator and hash function analyzed in this note and in [`scripts/phase29_toy_crypto_distinguishers.py`](../../scripts/phase29_toy_crypto_distinguishers.py) is a **small, mathematically defined toy seeded generator or toy hash function** over $\{0, 1\}^n$. This study makes **ZERO claims of weakness** in any deployed cryptographic hash function (SHA-2, SHA-3, BLAKE2/BLAKE3) or deployed cryptographic pseudorandom number generator (ChaCha20, AES-CTR-DRBG).
> 3. **Evidence labels** follow [`docs/research-objectives.md`](../../docs/research-objectives.md):
>    - **Paper proof** (`paper`): Theorems 1–3 (cryptographic definitions, the Efficient-Test Implication Theorem, the Converse Limitation Theorem, and the Walsh–Plancherel collision-bias identity) together with the closed-form algebraic derivations of the Walsh spectra / multiplicity laws for Constructions 1, 3, 4, 5, and the 1-bit count of Construction 2A (whereas Construction 2's exhaustive maximum Walsh masks, contiguous word maxima, and word-count threshold advantages are `Finite certificate` outputs).
>    - **Finite certificate** (`computation`): All 3,565 exact `int`/`Fraction` checks executed exhaustively over full finite seed and output spaces in `scripts/phase29_toy_crypto_distinguishers.py` (AST self-audited to contain zero floating-point operations across all 31 top-level functions, 0 excluded).
>    - **Kernel-verified finite identities.** The implementation proves the word- and parity-test bounds, total-variation upper bound and Walsh–Plancherel collision identity for uniform finite seeds. [Lean source](../../NormalityChecker/ConstraintSynthesis.lean) · [GF-83](../../docs/results.md#gf-83)
> 4. **Peer-review disclaimer:** Cross-model review is **not** independent human peer review.

Within the repository's four standing objectives ([`docs/research-objectives.md`](../../docs/research-objectives.md)), this note contributes primarily to **Objective 4 (rigorous mathematical limitations)** — drawing the exact boundary between finite-dimensional distributional balance ($k$-wise independence, fixed-word uniformity, $\mathrm{TV} = 0$) and cryptographic security (computational indistinguishability, collision resistance) — and secondarily to **Objective 3 (exact distribution quantification)** on finite probability spaces via exact Walsh–Fourier analysis.

---

## 1. Formal Cryptographic Definitions and Walsh–Fourier Framework

### 1.1 Seeded Generators, Distinguishers, and PRG Security

Let $n \in \mathbb{N}$ be the **security parameter** (supplied in unary $1^n$ to asymptotic algorithms). Write $U_m := \mathrm{Unif}(\{0, 1\}^m)$ for the uniform probability distribution on $\{0, 1\}^m$, assigning mass $u_m(y) := 2^{-m}$ to every string $y \in \{0, 1\}^m$.

- **Seeded expanding generator.** Let $\ell : \mathbb{N} \to \mathbb{N}$ be a polynomial-time computable stretch function with $n < \ell(n) \le \mathrm{poly}(n)$ for all $n \ge 1$. A **seeded generator** is a family $G = \{G_n : \{0, 1\}^n \to \{0, 1\}^{\ell(n)}\}_{n \ge 1}$ computable by a deterministic polynomial-time algorithm. For a uniform seed $s \leftarrow U_n$, let
  $$p_n(y) := \Pr_{s \leftarrow U_n}[G_n(s) = y] = \frac{\#\{s \in \{0, 1\}^n : G_n(s) = y\}}{2^n}, \qquad y \in \{0, 1\}^{\ell(n)},$$
  denote the induced output distribution of $G_n(U_n)$.

- **Distinguisher and distinguishing advantage.** A (probabilistic) **distinguisher** $\mathcal{A}$ with explicit time (or Boolean circuit size) bound $T(n)$ takes $(1^n, y)$ with $y \in \{0, 1\}^{\ell(n)}$ (and internal coin flips if randomized) and outputs a bit $\mathcal{A}(1^n, y) \in \{0, 1\}$ in at most $T(n)$ steps. Its **distinguishing advantage** on $G_n$ is
  $$\mathrm{Adv}_{\mathcal{A}}(G_n) := \left| \Pr_{s \leftarrow U_n}\big[\mathcal{A}(1^n, G_n(s)) = 1\big] - \Pr_{y \leftarrow U_{\ell(n)}}\big[\mathcal{A}(1^n, y) = 1\big] \right|.$$

- **Negligible functions and PRG security.** A function $\nu : \mathbb{N} \to \mathbb{R}_{\ge 0}$ is **negligible** if for every constant $c > 0$ there exists $n_0 \in \mathbb{N}$ such that $\nu(n) < n^{-c}$ for all $n \ge n_0$. Conversely, $\varepsilon(n)$ is **non-negligible** if there exists a polynomial $q(n)$ such that $\varepsilon(n) \ge 1/q(n)$ for infinitely many $n$.
  - Concrete security: $G_n$ is a **$(T, \varepsilon)$-PRG** if $\mathrm{Adv}_{\mathcal{A}}(G_n) \le \varepsilon$ for every distinguisher $\mathcal{A}$ with time/size bound $T$.
  - Asymptotic security: $G = \{G_n\}$ is a **cryptographic pseudorandom generator (PRG)** if for every probabilistic polynomial-time (PPT) distinguisher $\mathcal{A}$, the function $n \mapsto \mathrm{Adv}_{\mathcal{A}}(G_n)$ is negligible.

- **Total variation distance and the support-size barrier.** For any distribution $p$ on $\{0, 1\}^m$, the **total variation (statistical) distance** to $U_m$ is
  $$\mathrm{TV}(p, U_m) := \frac{1}{2} \sum_{y \in \{0, 1\}^m} \left|p(y) - 2^{-m}\right| = \max_{E \subseteq \{0, 1\}^m} \left|p(E) - U_m(E)\right| = \sup_{\text{all }\mathcal{A}} \mathrm{Adv}_{\mathcal{A}}(p).$$
  **Crucial cryptographic remark.** For *every* strictly expanding generator ($\ell(n) > n$), the image $S_n := G_n(\{0, 1\}^n)$ has cardinality $|S_n| \le 2^n$, so the indicator of $S_n$ always witnesses
  $$\mathrm{TV}(G_n(U_n), U_{\ell(n)}) \ge \Pr[G_n(U_n) \in S_n] - \Pr[U_{\ell(n)} \in S_n] = 1 - \frac{|S_n|}{2^{\ell(n)}} \ge 1 - 2^{n - \ell(n)} \ge \frac{1}{2}.$$
  Hence unbounded statistical distance is *always* large for any expanding generator; PRG security depends specifically on whether an **efficiently testable** event $E_n$ (decidable in time $T(n) \le \mathrm{poly}(n)$) achieves non-negligible advantage. By contrast, for a **compressing** hash function $h : \{0, 1\}^n \to \{0, 1\}^m$ ($n > m$), $\mathrm{TV}(h(U_n), U_m)$ *can* equal $0$.

### 1.2 Exact Walsh–Fourier Analysis on $\{0, 1\}^m$

For masks $\alpha = (\alpha_0, \dots, \alpha_{m-1}) \in \{0, 1\}^m$ and strings $y = (y_0, \dots, y_{m-1}) \in \{0, 1\}^m$, write
$$\langle \alpha, y \rangle := \sum_{i=0}^{m-1} \alpha_i y_i \bmod 2 \in \{0, 1\}, \qquad |\alpha| := \sum_{i=0}^{m-1} \alpha_i \text{ (Hamming weight)}.$$
For any probability distribution $p$ on $\{0, 1\}^m$, define its **Walsh–Fourier coefficient** (bias at parity mask $\alpha$) by
$$\widehat{p}(\alpha) := \mathbb{E}_{Y \sim p}\big[(-1)^{\langle \alpha, Y \rangle}\big] = \sum_{y \in \{0, 1\}^m} p(y)\,(-1)^{\langle \alpha, y \rangle} \in [-1, 1].$$
Then $\widehat{p}(0) = 1$, $\widehat{u}_m(\alpha) = \mathbf{1}_{\alpha = 0}$, and the orthogonality of the characters $\chi_\alpha(y) := (-1)^{\langle \alpha, y \rangle}$ yields two exact identities:

1. **Walsh–Fourier inversion:**
   $$p(y) = 2^{-m} \sum_{\alpha \in \{0, 1\}^m} \widehat{p}(\alpha)\,(-1)^{\langle \alpha, y \rangle}, \qquad p(y) - 2^{-m} = 2^{-m} \sum_{\alpha \neq 0} \widehat{p}(\alpha)\,(-1)^{\langle \alpha, y \rangle}.$$

2. **Plancherel / Parseval identity:**
   $$\sum_{y \in \{0, 1\}^m} p(y)^2 = 2^{-m} \sum_{\alpha \in \{0, 1\}^m} \widehat{p}(\alpha)^2, \qquad \chi^2(p \| U_m) := 2^m \sum_{y \in \{0, 1\}^m} \big(p(y) - 2^{-m}\big)^2 = \sum_{\alpha \neq 0} \widehat{p}(\alpha)^2.$$

3. **Cauchy–Schwarz / Vazirani $\ell_2$-to-$\ell_1$ upper bound:**
   $$4\,\mathrm{TV}(p, U_m)^2 = \left(\sum_{y \in \{0, 1\}^m} |p(y) - 2^{-m}|\right)^2 \le 2^m \sum_{y \in \{0, 1\}^m} \big(p(y) - 2^{-m}\big)^2 = \sum_{\alpha \neq 0} \widehat{p}(\alpha)^2.$$

4. **Characterization of $k$-wise independence:** A distribution $p$ on $\{0, 1\}^m$ is **$k$-wise independent** (every projection onto $k$ distinct coordinates is distributed as $U_k$, equivalently every $k$-bit word at every $k$-tuple of positions has exact probability $2^{-k}$) if and only if $\widehat{p}(\alpha) = 0$ for every mask $\alpha \in \{0, 1\}^m$ with $1 \le |\alpha| \le k$.

---

## 2. Main Theorems (Paper Proofs)

### Theorem 1 — Efficient-Test Implication Theorem (`Paper proof`)

Let $G_n : \{0, 1\}^n \to \{0, 1\}^{\ell(n)}$ be a seeded generator with output distribution $p_n = G_n(U_n)$, and let $\varepsilon(n) > 0$.

1. **(Fixed-word bias $\Rightarrow$ $O(\ell(n))$-time distinguisher.)** Suppose $I = (i_1, \dots, i_k)$ is a list of $k \le \ell(n)$ distinct coordinate indices and $w \in \{0, 1\}^k$ is a fixed word such that the projection $W_I(y) := (y_{i_1}, \dots, y_{i_k})$ satisfies
   $$\left| \Pr_{s \leftarrow U_n}[W_I(G_n(s)) = w] - 2^{-k} \right| \ge \varepsilon(n).$$
   Then the deterministic distinguisher $\mathcal{A}_{I, w}(y) := \mathbf{1}[W_I(y) = w]$ runs in $O(k) \subseteq O(\ell(n))$ bit operations (given $I, w$) and satisfies
   $$\mathrm{TV}(G_n(U_n), U_{\ell(n)}) \ge \mathrm{Adv}_{\mathcal{A}_{I, w}}(G_n) = \left| \Pr_{s \leftarrow U_n}[W_I(G_n(s)) = w] - 2^{-k} \right| \ge \varepsilon(n).$$

2. **(Walsh–Fourier bias $\Rightarrow$ $O(\ell(n))$-time parity distinguisher with sharp constant $1/2$.)** Suppose $\alpha_n \in \{0, 1\}^{\ell(n)} \setminus \{0\}$ is a nonzero mask computable in time $T_\alpha(n)$ such that
   $$\left| \widehat{p}_n(\alpha_n) \right| = \left| \mathbb{E}_{s \leftarrow U_n}\big[(-1)^{\langle \alpha_n, G_n(s) \rangle}\big] \right| \ge \varepsilon(n).$$
   Then the deterministic parity distinguisher $\mathcal{A}_{\alpha_n}(y) := \langle \alpha_n, y \rangle \in \{0, 1\}$ runs in time $T_\alpha(n) + O(\ell(n))$ (just $O(\ell(n))$ bit operations once $\alpha_n$ is fixed) and achieves **exact** distinguishing advantage
   $$\mathrm{Adv}_{\mathcal{A}_{\alpha_n}}(G_n) = \frac{1}{2}\left|\widehat{p}_n(\alpha_n)\right| \ge \frac{1}{2}\varepsilon(n).$$
   (In the $\{\pm 1\}$-valued distinguisher convention $\chi_{\alpha_n}(y) = (-1)^{\langle \alpha_n, y \rangle}$, $|\mathbb{E}[\chi_{\alpha_n}(G_n(U_n))] - \mathbb{E}[\chi_{\alpha_n}(U_{\ell(n)})]| = |\widehat{p}_n(\alpha_n)| \ge \varepsilon(n)$.) Furthermore,
   $$\mathrm{TV}(G_n(U_n), U_{\ell(n)}) \ge \frac{1}{2}\left|\widehat{p}_n(\alpha_n)\right| \ge \frac{1}{2}\varepsilon(n), \qquad \chi^2(p_n \| U_{\ell(n)}) \ge \widehat{p}_n(\alpha_n)^2 \ge \varepsilon(n)^2, \qquad D_{\mathrm{KL}}(p_n \| U_{\ell(n)}) \ge \frac{1}{2}\varepsilon(n)^2.$$
   The factor $1/2$ in $\mathrm{Adv}_{\mathcal{A}_\alpha} = \frac{1}{2}|\widehat{p}(\alpha)| \le \mathrm{TV}$ is **sharp** (attained with equality $\mathrm{Adv} = \mathrm{TV} = 1/2$ when $|\widehat{p}(\alpha)| = 1$ and $\ell(n) = n + 1$; see Construction 1B).

3. **(Disproof of PRG security.)** Whenever either (1) or (2) holds with $\varepsilon(n) \ge 1/\mathrm{poly}(n)$ for infinitely many $n$ (and efficiently computable $(I, w)$ or $\alpha_n$), both $\varepsilon(n)$ and $\frac{1}{2}\varepsilon(n)$ are non-negligible, so $\mathcal{A}$ is a PPT distinguisher with non-negligible advantage; hence $G$ is **not** computationally indistinguishable from $U_{\ell(n)}$ and is **not** a cryptographic PRG.

4. **(Word-count threshold distinguishers.)** For any fixed word $w \in \{0, 1\}^k$ and threshold $\tau_n$, let $N_w(y) := \#\{0 \le j \le \ell(n) - k : (y_j, \dots, y_{j+k-1}) = w\}$. The threshold distinguisher $\mathcal{A}_{w, \tau_n}(y) := \mathbf{1}[N_w(y) \ge \tau_n]$ runs in $O(\ell(n))$ time for fixed $k$ and satisfies $\mathrm{Adv}_{\mathcal{A}_{w, \tau_n}}(G_n) = |\Pr[N_w(G_n(U_n)) \ge \tau_n] - \Pr[N_w(U_{\ell(n)}) \ge \tau_n]| \le \mathrm{TV}(G_n(U_n), U_{\ell(n)})$.

#### Proof

- **Part 1.** Since the coordinates in $I$ are distinct, under $Y \sim U_{\ell(n)}$ the tuple $W_I(Y)$ is uniform on $\{0, 1\}^k$, so $\Pr[\mathcal{A}_{I,w}(U_{\ell(n)}) = 1] = 2^{-k}$. Meanwhile $\Pr[\mathcal{A}_{I,w}(G_n(U_n)) = 1] = \Pr[W_I(G_n(U_n)) = w]$. Taking absolute differences gives $\mathrm{Adv}_{\mathcal{A}_{I,w}}(G_n) = |\Pr[W_I(G_n(U_n)) = w] - 2^{-k}| \ge \varepsilon(n)$. Since $\mathrm{TV}(p, U_m) = \max_E |p(E) - U_m(E)|$, testing the event $E = \{y : W_I(y) = w\}$ gives $\mathrm{TV} \ge \mathrm{Adv}_{\mathcal{A}_{I,w}} \ge \varepsilon(n)$. Checking $k$ bits takes $O(k) \le O(\ell(n))$ operations.

- **Part 2.** Since $\alpha_n \neq 0$, pick any coordinate $j^*$ with $(\alpha_n)_{j^*} = 1$. Flipping bit $j^*$ of $y$ is a bijection on $\{0, 1\}^{\ell(n)}$ that flips $\langle \alpha_n, y \rangle$, so $\Pr_{Y \sim U_{\ell(n)}}[\langle \alpha_n, Y \rangle = 1] = \frac{1}{2}$. For $Y \sim p_n$,
  $$\widehat{p}_n(\alpha_n) = \Pr[\langle \alpha_n, Y \rangle = 0] - \Pr[\langle \alpha_n, Y \rangle = 1] = 1 - 2\Pr[\langle \alpha_n, Y \rangle = 1],$$
  so $\Pr[\mathcal{A}_{\alpha_n}(G_n(U_n)) = 1] - \frac{1}{2} = -\frac{1}{2}\widehat{p}_n(\alpha_n)$, giving the exact identity
  $$\mathrm{Adv}_{\mathcal{A}_{\alpha_n}}(G_n) = \frac{1}{2}|\widehat{p}_n(\alpha_n)| \ge \frac{1}{2}\varepsilon(n).$$
  Testing the event $E = \{y : \langle \alpha_n, y \rangle = 1\}$ yields $\mathrm{TV}(p_n, U_{\ell(n)}) \ge \mathrm{Adv}_{\mathcal{A}_{\alpha_n}}(G_n) = \frac{1}{2}|\widehat{p}_n(\alpha_n)|$ (alternatively, $2\mathrm{TV}(p_n, U_{\ell(n)}) = \sum_y |p_n(y) - 2^{-\ell(n)}| \ge |\sum_y (p_n(y) - 2^{-\ell(n)})(-1)^{\langle \alpha_n, y \rangle}| = |\widehat{p}_n(\alpha_n)|$). By Plancherel, $\chi^2(p_n \| U_{\ell(n)}) = \sum_{\beta \neq 0} \widehat{p}_n(\beta)^2 \ge \widehat{p}_n(\alpha_n)^2 \ge \varepsilon(n)^2$. By the data-processing inequality for KL divergence (applied to the deterministic map $y \mapsto \langle \alpha_n, y \rangle$) and Pinsker's inequality $D_{\mathrm{KL}}(Q \| R) \ge 2\,\mathrm{TV}(Q, R)^2$ (measured in nats),
  $$D_{\mathrm{KL}}(p_n \| U_{\ell(n)}) \ge D_{\mathrm{KL}}\big(\langle \alpha_n, G_n(U_n) \rangle \,\|\, U_1\big) \ge 2\left(\frac{1}{2}|\widehat{p}_n(\alpha_n)|\right)^2 = \frac{1}{2}\widehat{p}_n(\alpha_n)^2 \ge \frac{1}{2}\varepsilon(n)^2.$$
  Evaluating $\langle \alpha_n, y \rangle = \bigoplus_{i : (\alpha_n)_i = 1} y_i$ takes at most $\ell(n)$ bit operations once $\alpha_n$ is produced.

- **Parts 3 and 4** follow immediately from Parts 1–2 and the definition of negligible functions and $\mathrm{TV}$. $\square$

---

### Theorem 2 — Converse Limitation Theorem (`Paper proof`)

Finite-order statistical balance and even perfect output uniformity ($\mathrm{TV} = 0$) **never** imply cryptographic security:

1. **($k$-wise independence $\not\Rightarrow$ PRG security.)** For every integer $k \ge 1$ and every $n \ge k$, the explicit $O(n)$-time expanding generator $G^{(k)} : \{0, 1\}^n \to \{0, 1\}^{n+1}$ defined by
   $$G^{(k)}(s_0, \dots, s_{n-1}) := \big(s_0, \dots, s_{n-1},\; s_0 \oplus s_1 \oplus \cdots \oplus s_{k-1}\big)$$
   is **exact $k$-wise independent**: every fixed-word test of length $r \le k$ at every $r$-tuple of coordinates has identically zero bias, and $\widehat{p}(\alpha) = 0$ for every mask $\alpha$ of Hamming weight $1 \le |\alpha| \le k$. Yet the $(k+1)$-bit parity distinguisher $\mathcal{A}(y) := y_0 \oplus \cdots \oplus y_{k-1} \oplus y_n$ runs in $O(k)$ time and achieves exact distinguishing advantage $\mathrm{Adv}_{\mathcal{A}}(G^{(k)}) = \mathrm{TV}(G^{(k)}(U_n), U_{n+1}) = \frac{1}{2}$ (with $|\widehat{p}(\alpha^*)| = 1$). More generally, any $\mathbb{F}_2$-linear generator with arbitrary polynomial stretch $\ell(n) > n$ whose generator matrix is the parity-check matrix of a code of minimum distance $k + 1$ (for instance, evaluation of a degree-$(k-1)$ polynomial over $\mathbb{F}_{2^r}$ at $\ell/r$ distinct points) is $k$-wise independent yet broken with advantage $1/2$ by a single parity check and with advantage $1 - 2^{n - \ell(n)}$ in polynomial time ($O(\ell(\ell - n))$ bit operations via dense parity-check syndrome testing) by linear-subspace membership testing.

2. **(Perfect output uniformity $\mathrm{TV} = 0$ $\not\Rightarrow$ collision resistance, preimage resistance, or second-preimage resistance.)** For every $n > m \ge 1$ and every full-rank matrix $A \in \mathbb{F}_2^{m \times n}$ ($\mathrm{rank}_{\mathbb{F}_2}(A) = m$), the linear compression function $h_A : \{0, 1\}^n \to \{0, 1\}^m$, $h_A(x) := A x \bmod 2$, satisfies:
   - $h_A(U_n) = U_m$ identically: $\mathrm{TV}(h_A(U_n), U_m) = 0$, $\widehat{p}_{h_A}(\alpha) = 0$ for every $\alpha \in \{0, 1\}^m \setminus \{0\}$, and every word of every length $1 \le L \le m$ has exact probability $2^{-L}$;
   - yet $\dim_{\mathbb{F}_2} \ker(A) = n - m \ge 1$, so for any fixed nonzero $e \in \ker(A)$ (found once by Gaussian elimination in $O(m^2 n)$ time, or read off directly in $O(1)$ time when $A = [I_m \mid B]$), **every** input $x \in \{0, 1\}^n$ yields a collision $(x, x \oplus e)$ with $x \neq x \oplus e$ and $h_A(x \oplus e) = h_A(x)$ in $O(1)$ time with probability $1$. Likewise, preimages $A x = y$ are found in polynomial time (and in $O(1)$ time when $A = [I_m \mid B]$ via $x = (y, 0^{n-m})$).

#### Proof

- **Part 1.** Pick any $k$-element subset $I \subseteq \{0, \dots, n\}$. If $n \notin I$, then $(y_i)_{i \in I} = (s_i)_{i \in I} \sim U_k$. If $n \in I$, write $I = J \cup \{n\}$ with $|J| = k - 1$. Since $|\{0, \dots, k - 1\}| = k > |J|$, there exists an index $j^* \in \{0, \dots, k - 1\} \setminus J$. Conditioning on all seed bits $s_r$ with $r \neq j^*$, the bit $y_n = s_{j^*} \oplus \bigoplus_{r < k, r \neq j^*} s_r$ is uniform on $\{0, 1\}$ and independent of $(s_i)_{i \in J}$; hence $(y_i)_{i \in I} \sim U_k$. Thus $G^{(k)}(U_n)$ is $k$-wise independent. Yet for $\alpha^* := e_0 + \cdots + e_{k-1} + e_n$, $\langle \alpha^*, G^{(k)}(s) \rangle = 0$ for every $s \in \{0, 1\}^n$, so $\widehat{p}(\alpha^*) = 1$ and $\mathrm{Adv}_{\mathcal{A}_{\alpha^*}}(G^{(k)}) = \frac{1}{2}$ by Theorem 1(2). Since $G^{(k)}$ is injective with image size $2^n$ inside $\{0, 1\}^{n+1}$, $\mathrm{TV} = 1 - 2^n / 2^{n+1} = \frac{1}{2}$.

- **Part 2.** Since $A : \mathbb{F}_2^n \to \mathbb{F}_2^m$ is a surjective linear map, every fiber $h_A^{-1}(y)$ is an affine coset $x_0 \oplus \ker(A)$ of exact cardinality $|\ker(A)| = 2^{n - m}$, so $\Pr_{x \leftarrow U_n}[h_A(x) = y] = 2^{n-m}/2^n = 2^{-m}$ for every $y \in \{0, 1\}^m$. Thus $h_A(U_n) = U_m$ identically ($\mathrm{TV} = 0$, all nonzero $\widehat{p}(\alpha) = 0$). Since $n - m \ge 1$, $\ker(A)$ contains $2^{n-m} - 1 \ge 1$ nonzero vectors $e$, and linearity gives $h_A(x \oplus e) = Ax \oplus Ae = Ax = h_A(x)$ for all $x \in \{0, 1\}^n$. $\square$

---

### Theorem 3 — Walsh–Plancherel Collision-Bias Identity for Compression Functions (`Paper proof`)

Let $h : \{0, 1\}^n \to \{0, 1\}^m$ be any function with output distribution $p(y) := \Pr_{x \leftarrow U_n}[h(x) = y]$. Define the with-replacement collision probability $\mathrm{Coll}(h) := \Pr_{x, x' \leftarrow U_n}[h(x) = h(x')]$ and the distinct-pair collision probability $\mathrm{Coll}_{\neq}(h) := \Pr_{x \neq x'}[h(x) = h(x')]$ (for uniform distinct $x, x' \in \{0, 1\}^n$). Then:
$$\mathrm{Coll}(h) = \sum_{y \in \{0, 1\}^m} p(y)^2 = 2^{-m} \sum_{\alpha \in \{0, 1\}^m} \widehat{p}(\alpha)^2 = 2^{-m} + 2^{-m} \sum_{\alpha \neq 0} \widehat{p}(\alpha)^2 \ge 2^{-m},$$
and
$$\mathrm{Coll}_{\neq}(h) = \frac{2^n\,\mathrm{Coll}(h) - 1}{2^n - 1} = \frac{2^{n-m} - 1}{2^n - 1} + \frac{2^{n-m}}{2^n - 1} \sum_{\alpha \neq 0} \widehat{p}(\alpha)^2 \ge \frac{2^{n-m} - 1}{2^n - 1}.$$
In both inequalities, equality holds **if and only if** $p = U_m$ (every nonzero Walsh coefficient vanishes). In particular, any nonzero output bias strictly increases collision probability above the uniform floor $2^{-m}$ (resp. $(2^{n-m} - 1)/(2^n - 1)$).

#### Proof

By independence of $x, x' \leftarrow U_n$, $\mathrm{Coll}(h) = \sum_{y} \Pr[h(x) = y]\Pr[h(x') = y] = \sum_y p(y)^2$. Applying Plancherel's identity $\sum_y p(y)^2 = 2^{-m}\sum_\alpha \widehat{p}(\alpha)^2$ and splitting off $\widehat{p}(0)^2 = 1$ gives the exact excess $2^{-m}\sum_{\alpha \neq 0}\widehat{p}(\alpha)^2 \ge 0$, which vanishes if and only if $\widehat{p}(\alpha) = 0$ for all $\alpha \neq 0$, i.e. $p = U_m$ by Walsh inversion. (Cauchy–Schwarz directly gives $\sum_y p(y)^2 \ge (\sum_y p(y))^2 / 2^m = 2^{-m}$.) Finally, among all $2^{2n}$ ordered pairs $(x, x')$, exactly $2^n$ have $x = x'$ (always colliding), so $2^{2n}\mathrm{Coll}(h) = 2^n + 2^n(2^n - 1)\mathrm{Coll}_{\neq}(h)$, yielding the exact formula for $\mathrm{Coll}_{\neq}(h)$. $\square$

---

## 3. Exact Toy Constructions and Certified Counterexamples (`Finite certificate` + `Paper proof`)

All computations below are certified over the **entire** seed space $\{0, 1\}^n$ and **entire** output space $\{0, 1\}^\ell$ (or $\{0, 1\}^m$) using exact integer and `Fraction` arithmetic in [`scripts/phase29_toy_crypto_distinguishers.py`](../../scripts/phase29_toy_crypto_distinguishers.py), with zero floating-point operations anywhere in the script (AST self-audited). Bit masks are written bit-0-first as $(b_0 b_1 \cdots b_{m-1})$.

### 3.1 Toy Seeded Generator 1 — Linear / LFSR / Parity-Augmented Toy PRGs (`C1A`, `C1B`)

- **Construction 1A (`C1A`, 4-to-8 primitive LFSR $G_{\mathrm{LFSR}} : \{0, 1\}^4 \to \{0, 1\}^8$).** Seed $s = (s_0, s_1, s_2, s_3) \in \{0, 1\}^4$. Output $y_t = s_t$ for $0 \le t \le 3$ and $y_t = y_{t-4} \oplus y_{t-3}$ for $4 \le t \le 7$ (primitive feedback polynomial $x^4 + x + 1$ over $\mathbb{F}_2$).
  - The 8 generator-matrix columns in $\mathbb{F}_2^4$ are $(1,0,0,0), (0,1,0,0), (0,0,1,0), (0,0,0,1), (1,1,0,0), (0,1,1,0), (0,0,1,1), (1,1,0,1)$: all 8 are nonzero and pairwise distinct, so every pair of columns is linearly independent over $\mathbb{F}_2$.
  - **Certified properties:** Exact marginal balance ($\Pr[y_i = 1] = 1/2$ for all $8$ bits) and **exact pairwise independence** across all $\binom{8}{2} = 28$ bit pairs ($\widehat{p}(\alpha) = 0$ for all weight-1 and weight-2 masks).
  - **Exact linear break:** The weight-3 mask $\alpha = (1,1,0,0,1,0,0,0)$ checks $y_0 \oplus y_1 \oplus y_4 = 0$, achieving $\widehat{p}(\alpha) = 1$ and exact parity distinguishing advantage $\mathrm{Adv}_{\mathcal{A}_\alpha} = 1/2$ in $O(1)$ operations. Exactly $2^{8-4} - 1 = 15$ dual parity-check masks satisfy $\widehat{p}(\alpha) = 1$, while all other $240$ nonzero masks vanish. Checking the 4 recurrence equations in $O(\ell)$ time achieves the full statistical distance $\mathrm{Adv}_{\mathrm{sub}} = \mathrm{TV}(G_{\mathrm{LFSR}}(U_4), U_8) = 15/16$.

- **Construction 1B (`C1B`, $k$-wise independent parity family $G^{(k)} : \{0, 1\}^6 \to \{0, 1\}^7$, $k \in \{2,3,4,5,6\}$).** Exact certification of Theorem 2(1) for $n = 6$: for every $k \in \{2, 3, 4, 5, 6\}$, all $\binom{7}{k}$ coordinate $k$-tuples and all Walsh masks of weight $1 \le |\alpha| \le k$ have identically zero bias, while the single weight-$(k+1)$ mask $\alpha_k = (1^k, 0^{6-k}, 1)$ achieves $\widehat{p}(\alpha_k) = 1$ and **exact sharp equality** $\mathrm{Adv}_{\mathcal{A}_{\alpha_k}} = \mathrm{TV} = \frac{1}{2} = \frac{1}{2}|\widehat{p}(\alpha_k)|$.

### 3.2 Toy Seeded Generator 2 — Truncated LCG / Modular-Bias Toy PRGs (`C2A`, `C2B`)

- **Construction 2A (`C2A`, odd-prime modular truncated LCG $G_{\mathrm{mod}} : \{0, 1\}^8 \to \{0, 1\}^{10}$).** Identify seed $s \in \{0, 1\}^8$ with $s \in \{0, \dots, 255\}$, set $x_0 = s \bmod 251$ ($M = 251$, the largest prime $< 2^8$), iterate $x_{t+1} = (5 x_t + 1) \bmod 251$, and output 10 MSB-truncated bits $y_t = \lfloor x_t / 128 \rfloor = (x_t \gg 7) \ \& \ 1$ for $t = 0, \dots, 9$.
  - **Exact 1-bit modular bias:** At $t = 0$, the states $x_0 \in \{128, \dots, 250\}$ ($123$ residues) each have multiplicity $1$, while $\{0, \dots, 4\}$ have multiplicity $2$ and $\{5, \dots, 127\}$ have multiplicity $1$, giving
    $$\Pr[y_0 = 0] = \frac{133}{256}, \qquad \Pr[y_0 = 1] = \frac{123}{256}, \qquad \text{1-bit bias} = \frac{5}{256}, \qquad \widehat{p}(e_0) = \frac{5}{128}.$$
  - **Exact $k$-word biases ($k = 2, 3$):** Maximum contiguous 2-bit bias occurs at position $0$, word `00`, with $\Pr[(y_0, y_1) = 00] = 41/128$ (bias $9/128 = 0.0703125$). Maximum contiguous 3-bit bias occurs at position $0$, word `000`, with $\Pr[(y_0, y_1, y_2) = 000] = 13/64$ (bias $5/64 = 0.078125$).
  - **Explicit word-count distinguishers (exact over all $2^{10} = 1024$ strings):**
    - 1-bit zero-count test $\mathcal{A}_{\#0 \ge 7}(y) = \mathbf{1}[\#\{t : y_t = 0\} \ge 7]$: $\Pr[\mathcal{A}(G_{\mathrm{mod}}(U_8)) = 1] = 67/256$, $\Pr[\mathcal{A}(U_{10}) = 1] = 11/64$, exact $\mathrm{Adv} = 23/256$ ($\approx 0.089844$).
    - 2-word `00`-count test $\mathcal{A}_{\#00 \ge 4}(y) = \mathbf{1}[\#\{t \le 8 : (y_t, y_{t+1}) = 00\} \ge 4]$: $\Pr[\mathcal{A}(G_{\mathrm{mod}}(U_8)) = 1] = 93/256$, $\Pr[\mathcal{A}(U_{10}) = 1] = 217/1024$, exact $\mathrm{Adv} = 155/1024$ ($\approx 0.151367$).
  - **Exact Walsh peak and TV distance:** Maximum nonzero Walsh coefficient occurs at weight-3 mask `0010000011` (bits $2, 8, 9$) with $|\widehat{p}(\alpha)| = 75/128$, giving exact parity advantage $\mathrm{Adv} = 75/256$ ($\approx 0.292969$). Exact full-space TV distance is $\mathrm{TV}(G_{\mathrm{mod}}(U_8), U_{10}) = 891/1024$ ($\approx 0.870117$).

- **Construction 2B (`C2B`, power-of-two truncated LCG $G_{\mathrm{lcg2}} : \{0, 1\}^8 \to \{0, 1\}^{10}$).** Same recurrence modulo $2^8 = 256$: $x_0 = s$, $x_{t+1} = (5 x_t + 1) \bmod 256$, outputting $y_t = (x_t \gg 7) \ \& \ 1$ for $t = 0, \dots, 9$.
  - Because $x \mapsto (5x + 1) \bmod 256$ is a full-period bijection of $\{0, \dots, 255\}$, **every 1-bit marginal is identically balanced** ($\Pr[y_t = 1] = 1/2$, $\widehat{p}(e_t) = 0$ for all $t$).
  - Yet $(y_0, y_1) = 00$ holds for $26 + 26 + 25 = 77$ of the $256$ seeds, giving exact 2-word probability $77/256$, exact 2-word bias $13/256$ ($\approx 0.050781$), exact weight-2 Walsh coefficient $\widehat{p}(1100000000) = 13/64$ (parity $\mathrm{Adv} = 13/128$), exact `00`-count distinguisher (`#00 >= 4`) advantage $119/1024$ ($\approx 0.116211$), maximum Walsh bias $|\widehat{p}(1001000011)| = 15/32$, and exact $\mathrm{TV} = 395/512$ ($\approx 0.771484$).

### 3.3 Toy Seeded Generator 3 — 2-Round Unbalanced Feistel / Pairwise-Balanced Nonlinear Expansion (`C3A`, `C3B`)

Unlike Construction 1 (which is $\mathbb{F}_2$-linear and satisfies exact parity equations $|\widehat{p}(\alpha)| = 1$), Construction 3 is **genuinely nonlinear** (no affine parity equation holds anywhere: $\max_{\alpha \neq 0} |\widehat{p}(\alpha)| = 1/2 < 1$), yet cleanly separates marginal and 2-word balance from higher-order ($k = 3$ or $k = 4$) Walsh–Fourier correlation.

- **Construction 3A (`C3A`, 2-round unbalanced Feistel nonlinear expander $G_{\mathrm{Feistel}} : \{0, 1\}^6 \to \{0, 1\}^8$).** Seed $s = (a, b, c, d, e, f) \in \{0, 1\}^6$.
  $$\text{Round 1: } u = a \oplus b \oplus (c \wedge d), \qquad \text{Round 2: } v = e \oplus f \oplus (u \wedge c), \qquad G_{\mathrm{Feistel}}(s) := (a, b, c, d, e, f, u, v).$$
  - **Exact marginal and pairwise (2-word) balance:** Every single bit is masked by an independent uniform seed bit, and every pair $(y_i, y_j)$ retains at least one uncancelled independent uniform bit ($a$, $b$, $e$, or $f$), so $\widehat{p}(\alpha) = 0$ for all $8$ weight-1 masks and all $\binom{8}{2} = 28$ weight-2 masks (certified both algebraically and exhaustively over all 64 seeds).
  - **Complete closed-form Walsh–Fourier spectrum (`Paper proof` + `Finite certificate`):** Since the 2-variable AND gate $x \wedge y$ has exact Walsh transform $(1/2, 1/2, 1/2, -1/2)$ on $\{0, 1\}^2$, the entire nonzero Walsh spectrum of $G_{\mathrm{Feistel}}(U_6)$ consists of **exactly 12 masks**, every one of exact magnitude $|\widehat{p}(\alpha)| = 1/2$ (no affine parity equation holds):
    1. *Round-1 family* ($4$ masks, $(a \oplus b \oplus u) \oplus \beta(c, d)$): weights $3, 4, 4, 5$, with signs $+1/2, +1/2, +1/2, -1/2$.
    2. *Round-2 family* ($4$ masks, $(e \oplus f \oplus v) \oplus \gamma(u, c)$, using that $(u, c) \sim U_2$): weights $3, 4, 4, 5$, with signs $+1/2, +1/2, +1/2, -1/2$.
    3. *Coupled-rounds family* ($4$ masks, $(a \oplus b \oplus u) \oplus (e \oplus f \oplus v) \oplus \delta(c, d \oplus u)$, using $cd \oplus uc = c(d \oplus u)$ and $(c, d \oplus u) \sim U_2$): weights $6, 7, 6, 7$, with signs $+1/2, +1/2, +1/2, -1/2$.
    Plancherel check: $\sum_{\alpha \neq 0} \widehat{p}(\alpha)^2 = 12 \cdot (1/2)^2 = 3$, matching $2^8 \sum_y p(y)^2 - 1 = 256 / 64 - 1 = 3$.
  - **Higher-order break at weight $k = 3$:** The weight-3 masks $\alpha_{R1} = (1,1,0,0,0,0,1,0)$ (testing $a \oplus b \oplus u = c \wedge d$) and $\alpha_{R2} = (0,0,0,0,1,1,0,1)$ (testing $e \oplus f \oplus v = u \wedge c$) each satisfy $\widehat{p}(\alpha) = 1/2$, yielding $O(1)$-time parity distinguishers with exact advantage $\mathrm{Adv} = 1/4$ (and exact full-space $\mathrm{TV} = 3/4$).

- **Construction 3B (`C3B`, 3-wise independent nonlinear expander $G_{\mathrm{nl},3} : \{0, 1\}^7 \to \{0, 1\}^8$).** Set $y_7 = x_0 \oplus x_1 \oplus x_2 \oplus (x_3 \wedge x_4)$ and output $(x_0, \dots, x_6, y_7)$. Certified exact 1-, 2-, and 3-wise independence across all $\binom{8}{3} = 56$ triples (all Walsh masks of weights $1, 2, 3$ vanish identically), genuinely nonlinear ($\max_{\alpha \neq 0}|\widehat{p}(\alpha)| = 1/2 < 1$), with exactly $4$ nonzero Walsh masks (weights $4, 5, 5, 6$), led by the weight-4 mask `11100001` with $\widehat{p} = 1/2$ and exact parity advantage $\mathrm{Adv} = 1/4$ ($\mathrm{TV} = 1/2$).

### 3.4 Toy Hash Function 1 — Exact Linear / Universal Compression $h_A(x) = A x \bmod 2$ (`C4`)

Define $h_A : \{0, 1\}^8 \to \{0, 1\}^4$ by $h_A(x) = A x \bmod 2$ with the full-rank systematic matrix $A = [I_4 \mid B] \in \mathbb{F}_2^{4 \times 8}$:
$$A = \begin{pmatrix}
1 & 0 & 0 & 0 & 1 & 1 & 0 & 1 \\
0 & 1 & 0 & 0 & 1 & 0 & 1 & 1 \\
0 & 0 & 1 & 0 & 0 & 1 & 1 & 1 \\
0 & 0 & 0 & 1 & 1 & 1 & 1 & 0
\end{pmatrix}.$$

- **Certified perfect output uniformity:** Every digest $y \in \{0, 1\}^4$ has exact fiber size $16$:
  $$\mathrm{TV}(h_A(U_8), U_4) = 0, \qquad \widehat{p}_{h_A}(\alpha) = 0 \ \forall \alpha \neq 0, \qquad \mathrm{Coll}(h_A) = \frac{1}{16} = 2^{-4}, \qquad \mathrm{Coll}_{\neq}(h_A) = \frac{1}{17}.$$
  Every word of every length $k \in \{1, 2, 3, 4\}$ on every coordinate subset has identically zero bias.
- **Trivial $O(1)$ cryptographic break:** The kernel $\ker(A)$ has exact dimension $4$ ($15$ nonzero vectors), with explicit basis read directly from the columns of $B$, e.g. $e^{(1)} = (1, 1, 0, 1, 1, 0, 0, 0)$. For **every** $x \in \{0, 1\}^8$, $x \oplus e^{(1)} \neq x$ and $h_A(x \oplus e^{(1)}) = h_A(x)$ in $O(1)$ bit operations (probability $1$). Moreover, $h_A((y_0, y_1, y_2, y_3, 0, 0, 0, 0)) = y$ gives $O(1)$ preimage recovery for every $y \in \{0, 1\}^4$.
- **Lesson (Theorem 2(2)):** Even **exact $\mathrm{TV} = 0$** (the strongest possible distributional uniformity on $\{0, 1\}^m$, and the exact property enjoyed by $2$-universal hash families in non-adversarial applications) provides **zero** cryptographic collision resistance or preimage resistance.

### 3.5 Toy Hash Function 2 — Biased Modular and Parity-Leakage Toy Hashes (`C5A`, `C5B`)

- **Construction 5A (`C5A`, modular-reduction toy hash $h_{\mathrm{mod}} : \{0, 1\}^8 \to \{0, 1\}^4$, $h_{\mathrm{mod}}(x) = x \bmod 13$).**
  - Since $256 = 19 \cdot 13 + 9$, residues $0 \dots 8$ occur $20$ times ($p = 20/256$), residues $9 \dots 12$ occur $19$ times ($p = 19/256$), and digests $13, 14, 15$ never occur ($p = 0$).
  - **Certified exact metrics:**
    $$\mathrm{TV} = \frac{3}{16}, \qquad \mathrm{Coll}(h_{\mathrm{mod}}) = \frac{1261}{16384} = \frac{1}{16} + \frac{237}{16384}, \qquad \chi^2 = \sum_{\alpha \neq 0} \widehat{p}(\alpha)^2 = \frac{237}{1024},$$
    $$\mathrm{Coll}_{\neq}(h_{\mathrm{mod}}) = \frac{399}{5440} > \frac{320}{5440} = \frac{1}{17}.$$
  - The Plancherel collision excess $2^{-4} \sum_{\alpha \neq 0} \widehat{p}(\alpha)^2 = \frac{1}{16} \cdot \frac{237}{1024} = \frac{237}{16384} > 0$ matches $\sum_y p(y)^2 - 2^{-4}$ identically.

- **Construction 5B (`C5B`, full-support, 3-wise-independent parity-leakage toy hash $h_{\mathrm{par}} : \{0, 1\}^8 \to \{0, 1\}^4$).**
  Set $u_0 = x_0 \oplus x_4$, $u_1 = x_1 \oplus x_5$, $u_2 = x_2 \oplus x_6$, $z = x_3 \wedge x_7$, and
  $$h_{\mathrm{par}}(x) := \big(u_0,\; u_1,\; u_2,\; u_0 \oplus u_1 \oplus u_2 \oplus z\big).$$
  - Every single digest $y \in \{0, 1\}^4$ is hit (full support: $8$ even-parity digests have $p = 3/32$; $8$ odd-parity digests have $p = 1/32$), and $h_{\mathrm{par}}(U_8)$ is **exact 3-wise independent** (all 1-, 2-, and 3-bit words are perfectly uniform).
  - The **only** nonzero Walsh–Fourier coefficient is the full 4-bit parity mask $\alpha = (1,1,1,1)$ with $\widehat{p}(1111) = 1/2$.
  - By Theorem 3, that single high-order parity bias strictly raises collision probability:
    $$\mathrm{TV} = \frac{1}{4} = \frac{1}{2}|\widehat{p}(1111)|, \qquad \mathrm{Coll}(h_{\mathrm{par}}) = 2^{-4}\left(1 + \left(\frac{1}{2}\right)^2\right) = \frac{5}{64} = \frac{1}{16} + \frac{1}{64}, \qquad \mathrm{Coll}_{\neq}(h_{\mathrm{par}}) = \frac{19}{255} > \frac{15}{255} = \frac{1}{17}.$$

### 3.6 Summary Table of Certified Toy Constructions

| ID | Map $n \to \text{out}$ | Highest exact $k$-wise ind. | Max $\|\widehat{p}(\alpha)\|$ ($\alpha \neq 0$) | Explicit efficient distinguisher / attack | Exact $\mathrm{TV}$ | Exact $\mathrm{Coll}$ / $\mathrm{Coll}_{\neq}$ |
| --- | --- | --- | --- | --- | --- | --- |
| `C1A` ($G_{\mathrm{LFSR}}$) | $4 \to 8$ | $k = 2$ | $1$ (wt 3, linear) | Weight-3 parity: $\mathrm{Adv} = 1/2$; subspace: $15/16$ | $15/16$ | $1/16$ / $0$ |
| `C1B` ($G^{(k)}$, $k=2..6$) | $6 \to 7$ | $k = 2..6$ | $1$ (wt $k{+}1$, linear) | Weight-$(k{+}1)$ parity: $\mathrm{Adv} = 1/2$ | $1/2$ | $1/64$ / $0$ |
| `C2A` ($G_{\mathrm{mod}}$, mod 251) | $8 \to 10$ | $k = 0$ | $75/128$ (wt 3) | `#0>=7`: $23/256$; `#00>=4`: $155/1024$; parity: $75/256$ | $891/1024$ | — |
| `C2B` ($G_{\mathrm{lcg2}}$, mod 256) | $8 \to 10$ | $k = 1$ | $15/32$ (wt 4) | `(y0,y1)=00`: $13/256$; `#00>=4`: $119/1024$; $y_0{\oplus}y_1$: $13/128$ | $395/512$ | — |
| `C3A` ($G_{\mathrm{Feistel}}$, NL) | $6 \to 8$ | $k = 2$ | $1/2$ ($<1$, wt 3) | Weight-3 parity $(a,b,u)$ or $(e,f,v)$: $\mathrm{Adv} = 1/4$ | $3/4$ | $1/64$ / $0$ |
| `C3B` ($G_{\mathrm{nl},3}$, NL) | $7 \to 8$ | $k = 3$ | $1/2$ ($<1$, wt 4) | Weight-4 parity `11100001`: $\mathrm{Adv} = 1/4$ | $1/2$ | $1/128$ / $0$ |
| `C4` ($h_A = Ax \bmod 2$) | $8 \to 4$ | $k = 4$ (exact $U_4$) | $0$ | $O(1)$ collision $x \oplus e$ ($e \in \ker A$, $\Pr = 1$) | $0$ | $1/16$ / $1/17$ |
| `C5A` ($h_{\mathrm{mod}}$, mod 13) | $8 \to 4$ | $k = 0$ | $>0$ ($\chi^2 = 237/1024$) | Non-uniform digests + raised collision rate | $3/16$ | $1261/16384$ / $399/5440$ |
| `C5B` ($h_{\mathrm{par}}$, parity) | $8 \to 4$ | $k = 3$ | $1/2$ (only wt 4) | Weight-4 parity $\mathrm{Adv} = 1/4$ + raised collision rate | $1/4$ | $5/64$ / $19/255$ |

---

## 4. Formal Lean 4 Bridge Specification (Blueprint for Track D `ConstraintSynthesis.lean`)

> The interface below records the original design. The compiled declarations, including their actual parameter types, are in [ConstraintSynthesis.lean](../../NormalityChecker/ConstraintSynthesis.lean). Section 4 illustrates the design; the source is the reference for theorem names.

The finite-seed probability space over `Fin (2 ^ n)` and the exact word/Walsh distinguisher advantage and Plancherel collision lemmas require only elementary `Finset` sums over `ℚ`, avoiding any measure-theoretic overhead:

```lean
import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fin.Basic
import Mathlib.Data.Nat.Bitwise

namespace NormalityChecker.ToyCryptoBridge

open Finset

/-- Uniform probability of a Boolean test `A` on `Fin N` (exact rational). -/
def unifProb {N : ℕ} (A : Fin N → Bool) : ℚ :=
  ((Finset.univ.filter fun y : Fin N => A y = true).card : ℚ) / (N : ℚ)

/-- Induced probability that a test `A` accepts `G s` for uniform `s : Fin (2 ^ n)`. -/
def genProb {n ℓ : ℕ} (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) (A : Fin (2 ^ ℓ) → Bool) : ℚ :=
  unifProb (fun s : Fin (2 ^ n) => A (G s))

/-- Exact distinguishing advantage of `A` between `G(U_n)` and `U_ℓ`. -/
def distAdv {n ℓ : ℕ} (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) (A : Fin (2 ^ ℓ) → Bool) : ℚ :=
  |genProb G A - unifProb A|

/-- Exact point-mass probability `p_G(y) = Pr[G(U_n) = y]`. -/
def pointProb {n ℓ : ℕ} (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) (y : Fin (2 ^ ℓ)) : ℚ :=
  ((Finset.univ.filter fun s : Fin (2 ^ n) => G s = y).card : ℚ) / (2 ^ n : ℚ)

/-- Exact total variation distance `TV(G(U_n), U_ℓ)`. -/
def tvDist {n ℓ : ℕ} (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) : ℚ :=
  (∑ y : Fin (2 ^ ℓ), |pointProb G y - (1 : ℚ) / (2 ^ ℓ : ℚ)|) / 2

/-- Bitwise parity `<α, y> mod 2` for `α, y : Fin (2 ^ ℓ)`. -/
def parityBit {ℓ : ℕ} (α y : Fin (2 ^ ℓ)) : Bool :=
  (((Finset.range ℓ).filter fun i => ((α.val >>> i) &&& (y.val >>> i) &&& 1) == 1).card % 2) == 1

/-- Exact Walsh–Fourier coefficient `p_hat(α) = E[(-1)^<α, G(U_n)>]`. -/
def walshCoeff {n ℓ : ℕ} (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) (α : Fin (2 ^ ℓ)) : ℚ :=
  (∑ s : Fin (2 ^ n), if parityBit α (G s) then (-1 : ℚ) else 1) / (2 ^ n : ℚ)

/-- Exact with-replacement collision probability `∑_y p_h(y)^2`. -/
def collisionProb {n m : ℕ} (h : Fin (2 ^ n) → Fin (2 ^ m)) : ℚ :=
  ∑ y : Fin (2 ^ m), (pointProb h y) ^ 2

/-! ### Target Bridge Lemmas (Signatures for Track D Inclusion) -/

/-- Universal TV upper bound on any Boolean distinguisher. -/
theorem distAdv_le_tvDist {n ℓ : ℕ} (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) (A : Fin (2 ^ ℓ) → Bool) :
    distAdv G A ≤ tvDist G := sorry

/-- Fixed-word bias yields a direct distinguisher with identical advantage. -/
theorem wordBias_gives_distAdv {n ℓ k : ℕ}
    (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) (W : Fin (2 ^ ℓ) → Fin (2 ^ k)) (w : Fin (2 ^ k))
    (hW : unifProb (fun y => decide (W y = w)) = (1 : ℚ) / (2 ^ k : ℚ)) :
    distAdv G (fun y => decide (W y = w)) =
      |genProb G (fun y => decide (W y = w)) - (1 : ℚ) / (2 ^ k : ℚ)| := sorry

/-- Exact uniform parity balance for every nonzero Walsh mask `α`. -/
theorem unifProb_parityBit_eq_half {ℓ : ℕ} (α : Fin (2 ^ ℓ)) (hα : α.val ≠ 0) :
    unifProb (parityBit α) = (1 : ℚ) / 2 := sorry

/-- Exact Walsh–Fourier parity distinguisher identity: `Adv = |p_hat(α)| / 2`. -/
theorem walshBias_gives_distAdv {n ℓ : ℕ}
    (G : Fin (2 ^ n) → Fin (2 ^ ℓ)) (α : Fin (2 ^ ℓ)) (hα : α.val ≠ 0) :
    distAdv G (parityBit α) = |walshCoeff G α| / 2 := sorry

/-- Plancherel collision-probability identity and uniform lower bound. -/
theorem collisionProb_eq_walsh_sum {n m : ℕ} (h : Fin (2 ^ n) → Fin (2 ^ m)) :
    collisionProb h =
      ((1 : ℚ) / (2 ^ m : ℚ)) * ∑ α : Fin (2 ^ m), (walshCoeff h α) ^ 2 := sorry

theorem collisionProb_ge_inv_card {n m : ℕ} (h : Fin (2 ^ n) → Fin (2 ^ m)) :
    (1 : ℚ) / (2 ^ m : ℚ) ≤ collisionProb h := sorry

end NormalityChecker.ToyCryptoBridge
```

---

## 5. Captured Exact Windows Verification Transcript (`Finite certificate`)

Run directly on Windows (CPython 3.13.13, standard library only, zero floats across all 31 top-level functions) via:

```powershell
python -B scripts/phase29_toy_crypto_distinguishers.py
python -B scripts/phase29_toy_crypto_distinguishers.py --check-note
```

```text
[exact] C1A LFSR(4->8, x^4+x+1): marginals=balanced, 2-wise=exact(28/28), mask=11001000 p_hat=1 Adv_parity=1/2 Adv_subspace=15/16 TV=15/16
[exact] C1B Parity(6->7, k=2): 2-wise=exact, mask=1100001 wt=3 p_hat=1 Adv_parity=1/2 TV=1/2
[exact] C1B Parity(6->7, k=3): 3-wise=exact, mask=1110001 wt=4 p_hat=1 Adv_parity=1/2 TV=1/2
[exact] C1B Parity(6->7, k=4): 4-wise=exact, mask=1111001 wt=5 p_hat=1 Adv_parity=1/2 TV=1/2
[exact] C1B Parity(6->7, k=5): 5-wise=exact, mask=1111101 wt=6 p_hat=1 Adv_parity=1/2 TV=1/2
[exact] C1B Parity(6->7, k=6): 6-wise=exact, mask=1111111 wt=7 p_hat=1 Adv_parity=1/2 TV=1/2
[exact] C2A ModLCG251(8->10, MSB): TV=891/1024 (0.870117), max1bit(pos=0,w=0)=133/256 bias=5/256 (0.019531), max2word(pos=0,w=00)=41/128 bias=9/128 (0.070312), max3word(pos=0,w=000)=13/64 bias=5/64 (0.078125)
[exact] C2A ModLCG251 distinguishers: zero-count(#0>=7) p_gen=67/256 p_unif=11/64 Adv=23/256 (0.089844); 00-count(#00>=4) p_gen=93/256 p_unif=217/1024 Adv=155/1024 (0.151367); maxWalsh(mask=0010000011) |p_hat|=75/128 Adv_parity=75/256 (0.292969)
[exact] C2B Pow2LCG256(8->10, MSB): 1-bit=balanced, TV=395/512 (0.771484), max2word(pos=0,w=00)=77/256 bias=13/256 (0.050781), 00-count(#00>=4) p_gen=21/64 p_unif=217/1024 Adv=119/1024 (0.116211), maxWalsh(mask=1001000011) |p_hat|=15/32
[exact] C3A FeistelNL(6->8): 1-wise=exact, 2-wise=exact(28/28), max|p_hat|=1/2 (<1 nonlinear), masks=11000010,00001101 Adv_parity=1/4 TV=3/4 nz_by_wt={3: 2, 4: 4, 5: 2, 6: 2, 7: 2}
[exact] C3B NL3wise(7->8): 1-,2-,3-wise=exact(56/56 triples), max|p_hat|=1/2 (<1 nonlinear), wt4_mask=11100001 Adv_parity=1/4 TV=1/2
[exact] C4 LinearHash(8->4): TV=0, max|p_hat|=0, all k=1..4 word bias=0, coll=1/16, distinct_coll=1/17, |ker A|=16 (O(1) collision & preimage break, Pr=1)
[exact] C5A Mod13Hash(8->4): TV=3/16 (0.187500), coll=1261/16384 (0.076965) > 1/16 (0.062500), excess=237/16384 (0.014465), distinct_coll=399/5440 (0.073346) > 1/17 (0.058824), chi2=237/1024 (0.231445)
[exact] C5B ParityLeakHash(8->4): full_support=True, 3-wise=exact, only_nonzero_mask=1111 p_hat=1/2, TV=1/4, coll=5/64 (0.078125) > 1/16, excess=1/64, distinct_coll=19/255 (0.074510) > 1/17
```

Totals: `C1=2270, C2=77, C3=740, C4=370, C5=107, AST=1 (31 functions, 0 excluded, ZERO floats), TOTAL [exact] checks=3565`.
