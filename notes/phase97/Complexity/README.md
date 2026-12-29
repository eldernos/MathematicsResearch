# Complexity Audit of `GF-697` and a Two-Gap Sufficient Condition for $\mathrm{P} \ne \mathrm{NP}$

**Phase 97 Package C · Paper proof & complexity audit (backed by Phase 96 Lean scheduling core and finite zero-float certificate).**

* **Ordinary-language guide:** See [`PlainExplainer.md`](PlainExplainer.md) for a self-contained one-page explanation at horizon $N = 100$ of what is computable, what is checkable in polynomial time, what might be difficult to find, and what does and does not follow for $\mathrm{P}$ versus $\mathrm{NP}$.
* **C1 Audit Verdict (`GF-697` from primary definitions):** Every mathematical theorem in [`notes/phase96/BinarySearch/README.md`](../../phase96/BinarySearch/README.md) (§§1–7) holds as proved when audited directly against Cook's Millennium formulation of $\mathrm{P}$ versus $\mathrm{NP}$ and Megiddo–Papadimitriou's definition of $\mathrm{TFNP}$, in full agreement with [`reviews/phase96/C1-review.md`](../../../reviews/phase96/C1-review.md) and the frozen blind reconstruction [`reviews/phase97/C0-blind.md`](../../../reviews/phase97/C0-blind.md). One registry shorthand phrase requires precision: the input to `GF-697` §4's list-to-order compiler is a deterministic generator running in time polynomial in the **value** $N$ ($N^{O(1)}$, equivalently **unary polynomial time** in $|1^N| = N$ even if $N$ is supplied in binary, with binary-time $(\log(2N))^{O(1)}$ lists as a strict special case), whereas the **compiled bijection** $\pi : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 2}$ ($j \mapsto b \ge 2$) and its inverse $\pi^{-1}(b)$ run in **binary polynomial time** ($\ell(j)^{O(1)}$ and $\ell(b)^{O(1)}$). Restricting §4 to $(\log(2N))^{O(1)}$-time generators would be too narrow to accept §5's $N^{O(1)}$-time $\mathrm{P} = \mathrm{NP}$ prefix-search generator.
* **C2 Two-Gap Simplification Verdict (`Paper proof` reduction; `Conditional` separation premise):** **Proved.** Fix one polynomial-time approximable real $x$. Suppose:
  1. **(H1 · Infinitely-often $> 1/2$ extreme availability in $[2, 2^N]$):** For infinitely many integers $N \ge 1$, at least one integer base $2 \le b \le 2^N$ has instantaneous extreme discrepancy $D_N(x; b) > 1/2$; and
  2. **(H2 · Positive lower exponential rate at $1/4$):** For every deterministic binary polynomial-time permutation $\pi : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 2}$ with binary polynomial-time inverse, the instantaneous extreme first-failure trial index at tolerance $1/4$ satisfies $\liminf_{N \to \infty} N^{-1} \ln J_{\mathrm{E},\pi}(x; N, 1/4) > 0$.

  Then $\mathrm{P} \ne \mathrm{NP}$. Specifically, the explicit two-gap prefix-completion language $L_x^{\mathrm{gap}}$ (width $N + 1$ bits, quadratic precision $p(N) = N(N - 1) + 5$, strict rational threshold $3/8$, **zero Diophantine separation promise**) satisfies $L_x^{\mathrm{gap}} \in \mathrm{NP} \setminus \mathrm{P}$, and every deterministic $N^{O(1)}$-time list generator hits an accepted base on at most finitely many horizons. If (H1) holds eventually (for instance whenever $\limsup_{N \to \infty} N^{-1} \ln J_{\mathrm{E},\mathrm{nat}}(x; N, 1/2) \le I(1/2) \le D_{\mathrm{KL}}(5/6 \Vert 1/3) = \tfrac{1}{6}\ln(5^5 / 2^7) < \tfrac{1}{2}\ln 3 < \ln 2$), fixing one finite existential cutoff $N_0$ produces a genuine $\mathrm{TFNP}$ relation $R_{x, N_0}^{\mathrm{gap}}$ on $\{0, 1\}^*$ outside $\mathrm{FP}$ (succeeding on only finitely many unary lengths $1^N$ for every deterministic polynomial-time list machine).
* **Open & Non-Implication Boundary (`Open`):** No unconditional separation between $\mathrm{P}$ and $\mathrm{NP}$ (or between $\mathrm{TFNP}$ and $\mathrm{FP}$) is claimed. Neither a resistant polynomial-time real satisfying (H1)–(H2) nor an unconditional polynomial-time defeating order for named constants is proved here. Conversely, $\mathrm{P} \ne \mathrm{NP}$ implies neither resistance of any polynomial-time real nor hardness of $L_x^{\mathrm{gap}}$, nor "exponential time at every length," nor any fixed-base normality verdict.

> **Standing Disclaimers.** Evidence labels are strictly separated: **`Lean-supported paper proof`** for the §4 stateless sparse-swap permutation and §2 trial-tail transfer (`NormalityChecker/Phase96SlotScheduler.lean`, `NormalityChecker/Phase96DescriptionCost.lean`), **`Paper proof`** for the Turing bit-complexity accounting and unconditional two-gap perturbation and prefix-reduction theorems, **`Conditional`** for conclusions assuming $\mathrm{P} = \mathrm{NP}$ or assuming a resistant polynomial-time real, **`Finite certificate`** for [`verify.py`](verify.py) (which certifies only its explicitly tested finite inputs), and **`Open`** for unconditional complexity separations and fixed-base normality of classical constants. All 50 classical-constant benchmark statuses (`BC-01`…`BC-50`) and arithmetic-family statuses remain unchanged. Cross-model review is not independent human peer review.

---

## 1. Full Complexity Audit of `GF-697` from Primary Definitions (C1)

### 1.1 Primary Complexity Clauses

We anchor every complexity-class assertion directly to primary definitions over the binary alphabet $\Sigma = \{0, 1\}$, writing $|u|$ for the bit-length of a string $u \in \{0, 1\}^*$ and $\ell(n) = 1 + \lfloor \log_2 n \rfloor$ for the canonical MSB-first binary length of a positive integer $n \ge 1$:

1. **Deterministic and nondeterministic decision languages (Cook 2000, §§1–2):**
   * A language $L \subseteq \{0, 1\}^*$ belongs to $\mathrm{P}$ iff there exist a deterministic multitape Turing machine $M$ and constants $C, c \ge 1$ such that for every $u \in \{0, 1\}^*$, $M(u)$ halts within $C(|u| + 1)^c$ steps and accepts iff $u \in L$. (Fixed finite alphabets $|\Gamma| \ge 2$ reduce to $\{0, 1\}^*$ in linear string length and polynomial step overhead via fixed-width block codes.)
   * A language $L \subseteq \{0, 1\}^*$ belongs to $\mathrm{NP}$ iff there exist a polynomial $q$ and a deterministic polynomial-time checking relation $R \subseteq \{0, 1\}^* \times \{0, 1\}^*$ (meaning $(u, y) \in R$ is decidable in time $(|u| + |y| + 1)^{O(1)}$) such that

~~~math
u \in L \iff \exists y \in \{0, 1\}^*\ \bigl(|y| \le q(|u|) \land (u, y) \in R\bigr).
~~~

   Both the witness width $|y|$ and the deterministic verification time are measured strictly in the **physical input string length** $|u|$. An infinite limit statement about a real number $x$ (such as $\lim_{N \to \infty} D_N(x; 10) = 0$ or $\lim_{N \to \infty} N^{-1} \ln J_\pi(x; N, \epsilon) = I(\epsilon)$) is a single truth value in the arithmetic hierarchy, **never** a language in $\mathrm{P}$ or $\mathrm{NP}$.

2. **Search relations, $\mathrm{FNP}$, $\mathrm{FP}$, and $\mathrm{TFNP}$ (Megiddo & Papadimitriou 1991, §§1–2):**
   * A binary relation $R \subseteq \{0, 1\}^* \times \{0, 1\}^*$ is in $\mathrm{FNP}$ iff it is **polynomially balanced** ($\exists$ polynomial $q$ with $(u, y) \in R \implies |y| \le q(|u|)$) and **polynomial-time decidable** ($R \in \mathrm{P}$). A deterministic machine solves the $\mathrm{FNP}$ search problem for $R$ if on every $u \in \{0, 1\}^*$ it outputs some $y$ with $(u, y) \in R$ whenever one exists, and outputs a distinguished failure symbol otherwise; $\mathrm{FP}$ denotes the $\mathrm{FNP}$ search problems solvable in deterministic polynomial time.
   * $\mathrm{TFNP} \subseteq \mathrm{FNP}$ consists of those $\mathrm{FNP}$ relations $R$ that are **total** across **every** string in $\{0, 1\}^*$:

~~~math
\forall u \in \{0, 1\}^*,\ \exists y \in \{0, 1\}^*\ \bigl(|y| \le q(|u|) \land (u, y) \in R\bigr).
~~~

   * **Existence projection vs. prefix-completion language:** For any $R \in \mathrm{TFNP}$, its bare existence language $\{u \in \{0, 1\}^* : \exists y\, (u, y) \in R\}$ equals $\{0, 1\}^*$ and is trivially in $\mathrm{P}$. Even before totalization on non-unary inputs, an eventually non-empty unary projection $\{1^N : N \ge N_0\}$ is cofinite among tally strings, hence regular and in $\mathrm{P}$ (consistent with Berman 1978 and Mahaney 1982: no tally or sparse language can be $\mathrm{NP}$-complete unless $\mathrm{P} = \mathrm{NP}$). The $\mathrm{NP}$ decision problem governing witness search is the **prefix-completion language**

~~~math
L_{\mathrm{pref}}(R) = \bigl\{\langle u, z \rangle : |z| \le q(|u|) \land \exists s \in \{0, 1\}^{\le q(|u|) - |z|},\ (u, zs) \in R\bigr\}.
~~~

   Note that sparsity counts **YES strings**, not syntactically valid query strings: at unary $u = 1^N$ and fixed witness width $m(N) \ge N + 1$, the ambient query domain of $L_{\mathrm{pref}}(R)$ contains $\sum_{r = 0}^{m(N)} 2^r = 2^{m(N) + 1} - 1$ binary prefixes, yet a partial unary relation whose sole winner at horizon $N$ is a single $(N + 1)$-bit word (e.g. $0^{N + 1}$) accepts only $N + 2$ prefixes per horizon (and is therefore sparse, whereas totalizing $R$ over all non-unary inputs $u \in \{0, 1\}^*$ changes the domain). Regardless of YES-string density, $L_{\mathrm{pref}}(R) \in \mathrm{NP}$ unconditionally and $\mathrm{P} = \mathrm{NP} \implies L_{\mathrm{pref}}(R) \in \mathrm{P} \implies R \in \mathrm{FP}$ by $q(|u|) + 1$ adaptive prefix queries, hence $\mathrm{P} = \mathrm{NP} \iff \mathrm{FNP} = \mathrm{FP} \implies \mathrm{TFNP} \subseteq \mathrm{FP}$. Conversely, exhibiting any $R \in \mathrm{TFNP} \setminus \mathrm{FP}$ (or any $R \in \mathrm{FNP} \setminus \mathrm{FP}$) proves $\mathrm{P} \ne \mathrm{NP}$.
   * **Search reductions to $\mathrm{TFNP}$ vs. $\mathrm{NP} = \mathrm{coNP}$:** Megiddo–Papadimitriou (1991, Theorem 2.1) prove an obstruction concerning **search reductions to a total search problem** $R \in \mathrm{TFNP}$ (not reductions to its prefix decision language): if SAT search reduced in polynomial time to $R \in \mathrm{TFNP}$ via instance map $f$ and solution pull-back $g$, then because every target instance $f(\varphi)$ possesses at least one valid $R$-solution $y$, guessing $y$ with $(f(\varphi), y) \in R$ and checking that $g(\varphi, y)$ fails to satisfy $\varphi$ would give an $\mathrm{NP}$ certificate of unsatisfiability of $\varphi$, implying $\mathrm{NP} = \mathrm{coNP}$. (Semantic totality across all inputs explains why $\mathrm{TFNP}$ has no known syntactic enumeration or complete problem, while the $\mathrm{NP} = \mathrm{coNP}$ consequence uses the invalid-pullback certificate above.)

---

### 1.2 Six-Object Architecture Diagram and Separation Table

To prevent conflating real-number computability, finite verification, decision languages, total search, permutation compilation, and logical scope, the six objects of `GF-697` and C2 must be kept strictly distinct:

~~~text
  (i) FIXED REAL x VIA ONE POLY-TIME NAME M_x
      Input: integer precision p >= 1  --->  dyadic x_hat = A_p / 2^p, |x_hat - x| <= 2^(-p)
      Clock: poly(p) bit steps (fixed constants C_x, d_x; x is NOT an input string!)
                          |
                          v
  (ii) BOUNDED-BASE VERIFIER V_x (UNARY 1^N, WIDTH m(N), POLY(N) BIT STEPS)
       GF-697 star verifier V_x*:   m = N^2 + 1, p = 8 B^2 + B + 6 = O(N^6), exact for N >= N_0(x)
                                    ONLY under Diophantine separation ||q x|| > 2^(-8 ell(q)^2 - 4).
       C2 two-gap verifier V_x^gap: m = N + 1,   p = N(N - 1) + 5 = O(N^2), threshold > 3/8,
                                    unconditional at EVERY N >= 1 (> 1/2 ==> > 3/8 ==> > 1/4).
                          |
             +------------+------------+
             |                         |
             v                         v
  (iii) PREFIX DECISION LANGUAGE     (iv) UNARY SEARCH RELATION
        L_x in NP (UNCONDITIONAL)         Partial FNP on 1^N (infinitely many feasible N)
        Tuple 1^N 0 z (or with k),        vs. Totalized TFNP R_{x, N_0} on ALL u in {0,1}*
        |z| <= m(N), malformed -> 0.      (eventual hits N >= N_0; empty witness off {1^N : N >= N_0}).
        NOT persistent M >= N,            Bare existence {1^N : exists w} is trivial/cofinite;
        NOT plain C_x, NOT normality!     hardness lives in FINDING w (via prefix completion).
             |
             |  [Assume P = NP (or merely L_x in P): 1 + m(N) adaptive prefix queries]
             v
  (v) UNIFORM POLY(N)-TIME LIST GENERATOR G(N)  ==[GF-697 §4 Stateless Compiler]==>  PERMUTATION pi
      Generator clock: poly(N) = poly(|1^N|) [may be exponential in ell(N)!]
      Compiled pi(j):  stateless poly(ell(j)) bit time, local cutoff V = 4 j, horizons <= ell(V)^2
      Inverse pi^-1(b): stateless poly(ell(b)) bit time, local cutoff V = 2(b - 1), pos <= 2(b - 1)
      Request deadline: every emitted base at horizon N appears by trial <= 2^(ceil(sqrt(N))) N^{O(1)}
                          |
                          v
  (vi) SUPPORTED CONDITIONAL ARROWS  vs.  FORBIDDEN NON-IMPLICATIONS
       Supported:   (Poly-time x) & (Availability) & (Resistance across invertible binary-P pi) ==> P != NP
       Contrapos.:  P = NP ==> every poly-time irrational x has an invertible binary-P defeating pi
       FORBIDDEN:   P != NP  =/=>  resistance of x,  =/=>  L_x not in P,  =/=>  exponential time forever,
                             =/=>  NP-hardness,      =/=>  FP/poly or BPP bounds,  =/=>  fixed-base normality!
~~~

| # | Object | Exact Input & Representation | Cost / Complexity Model | What Holds Unconditionally vs. Under Extra Hypotheses | Common Conflation Excluded |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **(i)** | **Fixed real $x$ via one approximation name $M_x$** | Integer precision $p \ge 1$ (unary $1^p$, or binary $p$ with clock polynomial in the **value** $p$). | Deterministic time $T_x(p) \le C_x(p + 1)^{d_x}$ outputting integer $A_p$ with $\lvert A_p / 2^p - x \rvert \le 2^{-p}$ and $\lvert\mathrm{bin}(A_p)\rvert \le T_x(p)$. | Fixing one $M_x$ fixes constants $(C_x, d_x)$ for the language $L_x$. Irrationality or statistical rates are **not** automatic from computability. | Supplying an arbitrary machine code $e$ for $x$ *as input* is a different uniform problem requiring step-clock cutoffs and total handling of non-convergent codes. |
| **(ii)** | **Bounded-base verifier ($V_x^\star$ vs. $V_x^{\mathrm{gap}}$)** | Unary horizon $1^N$, optional binary $k \in [2, N]$, fixed-width padded binary candidate $w \in \{0, 1\}^{m(N)}$. | Deterministic time $N^{O(1)}$ charging $M_x(p(N))$, powers $b^i$ ($0 \le i < N$), modular reduction, $O(N \log N)$ rational/integer sorting, and strict inequality check. | Boolean predicate runs in $\mathrm{poly}(N)$ time at **all** $N$ unconditionally. $V_x^{\mathrm{gap}}$ agrees with $> 1/2 \Rightarrow > 3/8 \Rightarrow > 1/4$ at **every** $N \ge 1$; $V_x^\star$ agrees with exact $D_N^\star > 1 - 1/k$ only for $N \ge N_0(x)$ under Diophantine separation. | With **binary** $N$ (input size $\ell(N)$ at empty prefix), *this* verifier's witness width $m(N) \ge N + 1$ and precision $p(N) \ge N(N - 1) + 5$ are exponential in $\ell(N)$, defeating *this* verifier's polynomial balance (without proving $\mathrm{NP}$ nonmembership for all $x$; e.g. for $x = 0$ with exact zero name every base in $[2, 2^N]$ passes). `GF-667`'s doubly exponential ceiling likewise needs $2^{\Omega(N)}$ bits. |
| **(iii)** | **Prefix-completion decision language ($L_x$, $L_x^{\mathrm{gap}}$)** | Self-delimiting binary string $u = \mathtt{1}^N \mathtt{0} z$ (C2, $\lvert z \rvert \le N + 1$) or $\mathtt{1}^N \mathtt{0} \mathtt{1}^{\ell(k)} \mathtt{0} \mathrm{bin}(k) z$ (`GF-697`, $2 \le k \le N$, $\lvert z \rvert \le N^2 + 1$). | Certificate is suffix $s \in \{0, 1\}^{m(N) - \lvert z \rvert}$ of length $\le m(N) = \mathrm{poly}(\lvert u \rvert)$; verifier runs in $\mathrm{poly}(\lvert u \rvert)$ steps; all malformed strings reject in $O(\lvert u \rvert)$ steps. | **$L_x \in \mathrm{NP}$ and $L_x^{\mathrm{gap}} \in \mathrm{NP}$ unconditionally** for every polynomial-time real $x$ (no statistical promise needed for $\mathrm{NP}$ membership). | Does **not** place persistent discrepancy ($\exists M \ge N$), plain description cost $C_x(N, \epsilon) \le L$, exact unseparated real comparisons, or infinite normality laws into $\mathrm{NP}$. |
| **(iv)** | **Unary search relation ($R_x$ vs. $R_{x, N_0}$)** | Instance $1^N$ (partial $\mathrm{FNP}$), or arbitrary $u \in \{0, 1\}^*$ with syntactic dummy $w = \varepsilon$ off $\{1^N : N \ge N_0\}$ ($\mathrm{TFNP}$). | Witness length $\le m(\lvert u \rvert)$, deterministic check in $\mathrm{poly}(\lvert u \rvert)$ steps. | Always in $\mathrm{FNP}$. Infinitely-often hits give an infinite (not necessarily cofinite) feasible set $\mathcal{H} \subseteq \{1^N\}$, which is hard outside $\mathrm{FP}$ **only when paired with (H2)** (for $x = 0$, (H1) holds everywhere and $b = 2$ wins). Eventual hits ($N \ge N_0$) make $R_{x, N_0} \in \mathrm{TFNP}$ with existential constant $N_0$. | Bare existence $\{u : \exists w\}$ is trivial ($\{0, 1\}^*$) in $\mathrm{TFNP}$; non-unary inputs are solved trivially by $\varepsilon$; an unchecked fallback accepting $\varepsilon$ upon a *claim* of emptiness would destroy $\mathrm{TFNP}$ hardness. |
| **(v)** | **Prefix self-reduction + `GF-697` §4 list-to-order compiler** | Generator $G$ reads $N$ ($N^{O(1)}$ steps); compiled order $\pi$ reads canonical binary $j$ ($\ell(j)^{O(1)}$ steps); inverse $\pi^{-1}$ reads binary $b$ ($\ell(b)^{O(1)}$ steps). | $G(N)$ makes $\le N + 2$ (C2) or $\le N + N^2$ (`GF-697`) oracle calls. $\pi(j)$ regenerates $G(1), \dots, G(\ell(4j)^2)$ in $\ell(j)^{O(1)}$ bit steps; $\pi^{-1}(b)$ uses cutoff $V = 2(b - 1)$. | **Unconditional:** Lean `streamLocalPerm_master` verifies bijection, $\pi^{-1}(b) \le 2(b - 1)$, off-active $\pi(j) \le 2j$, local cutoffs, and deadline $\le s_u = 2u \cdot 2^{\lceil\sqrt{N}\rceil}$; paper proof verifies binary poly-time runtime. **Conditional on $\mathrm{P} = \mathrm{NP}$:** $G$ succeeds on every feasible horizon. | $G$'s budget is $\mathrm{poly}(N)$, **not** $\mathrm{poly}(\ell(N))$. Scanning $1 \dots j$, shrinking forward cutoff $4j$ to $2j$, or using fresh random bits across calls breaks runtime or bijectivity. |
| **(vi)** | **Logical implications and non-implications** | Pointwise quantifiers over $(x, \pi, N, \epsilon)$. | Relates deterministic uniform $\mathrm{P}$ vs. $\mathrm{NP}$ and $\mathrm{TFNP}$ vs. $\mathrm{FP}$ to trial-index rates $\ln J_\pi / N$. | Resistant poly-time $x \implies L_x^{\mathrm{gap}} \in \mathrm{NP} \setminus \mathrm{P} \implies \mathrm{P} \ne \mathrm{NP}$ (and eventual availability $\implies \mathrm{TFNP} \not\subseteq \mathrm{FP}$). | No converse from $\mathrm{P} \ne \mathrm{NP}$; $\mathrm{NP}$-completeness/intermediacy of $L_x^{\mathrm{gap}}$ left open; $\mathrm{FP/poly}$ solves unary $R_x^{\mathrm{gap}}$ via $N + 1$ advice bits per length (using $0^{N+1}$ for infeasibility); no fixed-base normality or ZFC independence follows. |

---

### 1.3 Detailed Audit Findings on `GF-697` (§§1–7 of `BinarySearch/README.md`)

Cross-checking every step of [`notes/phase96/BinarySearch/README.md`](../../phase96/BinarySearch/README.md) against [`reviews/phase96/C1-review.md`](../../../reviews/phase96/C1-review.md) and [`reviews/phase97/C0-blind.md`](../../../reviews/phase97/C0-blind.md) establishes the following audit record:

1. **Cost-convention reconciliation (`GF.toml` vs. `BinarySearch/README.md` §4):**
   * In `BinarySearch/README.md` §4 (`line 85`), the hypothesis on the list machine is explicitly *"Let a fixed generator on $N \ge 1$ take polynomial time in $N$ to output a finite list of canonical bases, possibly empty"* (and `docs/registry/GF.toml` abbreviates this in two places). Because $N = |1^N|$ while $\ell(N) = 1 + \lfloor \log_2 N \rfloor$, time $N^{O(1)}$ is polynomial in the **value** $N$, equivalently **unary polynomial time** in $1^N$ (even if $N$ is passed in binary; binary-time $(\log(2N))^{O(1)}$ lists are a strict special case). The compiler maps each emitted base $b \ge 2$ to positive target index $t = b - 1 \ge 1$ and constructs a bijection $\pi : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 2}$ ($j \mapsto b \ge 2$).
   * Why §4 still produces a **binary** polynomial-time permutation $\pi(j)$: slot numbers satisfy $s_u = 2u \cdot 2^{\lceil\sqrt{N}\rceil} \ge 2^{\lceil\sqrt{N}\rceil + 1}$, so $s_u \le V < 2^{\ell(V)}$ forces $\lceil\sqrt{N}\rceil + 1 \le \ell(V) - 1$, hence $N \le (\ell(V) - 2)^2 < \ell(V)^2$ for every $V \ge 1$ (with empty retained table for $V \le 3$ since $s_u \ge 4$). Evaluating $\pi(j)$ sets $V = 4j$ ($\ell(V) = \ell(j) + 2$) and runs the $N^{O(1)}$-time generator only for $1 \le N \le \ell(4j)^2$, which costs $\sum_{N = 1}^{\ell(4j)^2} N^{O(1)} = \ell(j)^{O(1)}$ bit operations! Thus the superpolynomial stretch $2^{\lceil\sqrt{N}\rceil}$ in the slot schedule is the exact bridge converting **unary-time** list generation ($N^{O(1)}$) into **binary-time** random-access permutation evaluation ($\ell(j)^{O(1)}$).
   * By contrast, `BinarySearch/README.md` §6's unary exhaustive scan up to $4^N$ takes $2^{\Omega(N)}$ steps at horizon $N$ (polynomial in the trial *value* $j \approx 2^{N/L}$, not in $N$), so it does **not** feed §4.

2. **Exactness onset and Diophantine separation in `GF-697` §5 (`V_x^\star`):**
   * The Phase 96 star verifier $V_x^\star(1^N, k, w)$ ($2 \le k \le N$, $|w| = N^2 + 1$, $2 \le \mathrm{val}(w) \le 2^{N^2}$, $e_k = 1 - 1/k$, $B = \ell(N) + \ell(k) + N\ell(b)$, precision $p = 8B^2 + B + 6$) is a total deterministic $\mathrm{poly}(N)$-time Boolean computation at **all** horizons $N \ge 2$. Therefore $L_x \in \mathrm{NP}$ holds unconditionally without any statistical or irrationality hypothesis on $x$.
   * Agreement between $V_x^\star$ and true star failure $D_N^\star(x; b) > 1 - 1/k$ uses two ingredients: (a) irrationality of $x$ (so the finite set of small positive integers $1 \le q < q_0$, explicitly including $q = 1$ for the zeroth sample $b^0 = 1$, has positive minimum distance $\min_{1 \le q < q_0} \|qx\| > 0$), and (b) the natural instantaneous extreme lower rate $\liminf_{M \to \infty} M^{-1} \ln J_{\mathrm{E},\mathrm{nat}}(x; M, 1/2) > (\ln 2)/8$ (supplied by Pinsker's lower bound $I(1/2) \ge 2(1/2)^2 = 1/2 > (\ln 2)/8$), which forces $\|qx\| > 2^{-8\ell(q)^2 - 4}$ for all $q \ge q_0$. Because $B > 2N$ grows uniformly with $N$ independently of $(k, b)$, one single existential onset $N_0(x)$ makes $V_x^\star$ exact across all $2 \le k \le N$ and all $2 \le b \le 2^{N^2}$ for every $N \ge N_0(x)$.
   * As noted independently in `C0-blind.md` §6 (`lines 90–101`), one can also eliminate the Diophantine separation hypothesis for star discrepancy itself: for rational $e = u/v \in (0, 1)$, candidate cap $2 \le b \le 2^{P(N)}$, $N \ge 2$, $q_i = N v b^i$, $B = \ell(N) + \ell(v) + N\ell(b)$, and $p = (N + 1)B + \ell(N) + 4$, add a branch testing whether $\|q_i \hat{x}\| \le 2^{B - p}$ and decoding near-integer hits directly to base $q_i$. This clusters $q_i^j x$ near $\mathbb{Z}$ for $1 \le j < N$, forcing $D_N^\star(x; q_i) \ge 1 - 5/(4N) > e$ for all **sufficiently large $N$** at fixed $e$, or uniformly across $e_k = 1 - 1/k$ when restricted to **$2 \le k \le \lfloor N / 2 \rfloor$** (at $k = N$, $1 - 5/(4N) < 1 - 1/N$ would fail); note that in this branch the decoded base $q_i$ can exceed the original cap $2^{P(N)}$ (while keeping polynomial bit-length $\le B$) and need not preserve least winners or the sharp polynomial-cap rate. C2 (§2 below) achieves a simpler single-branch verifier without decoding to larger bases by switching to extreme discrepancy with a two-sided rational gap.

3. **Existential case split under $\mathrm{P} = \mathrm{NP}$ (`GF-697` §5):**
   * For any polynomial-time approximable irrational $x$, classical logic splits into two exhaustive cases:
     * **Case A ($x$ violates the full natural law):** Natural order $\pi_{\mathrm{nat}}(j) = j + 1$ already violates the full typical law on $x$ (either by an early hit $\liminf < I(\epsilon)$ or by a **late** deviation $\limsup > I(\epsilon)$ at some scan and tolerance). No zero-rate permutation is asserted in Case A, and $\mathrm{P} = \mathrm{NP}$ is not invoked on this branch.
     * **Case B ($x$ satisfies the full natural law):** Under $\mathrm{P} = \mathrm{NP}$, one fixed polynomial-time decider for $L_x$ drives one uniform deterministic $N^{O(1)}$-time generator scanning $k = N, N - 1, \dots, 2$ for the largest feasible $k^*(N)$ and completing a winning $(N^2 + 1)$-bit word bit by bit ($N - 1 + N^2 + 1 = N^2 + N$ queries). Because the natural star rate $I(1 - 1/k)$ is finite for each fixed $k \ge 2$, eventually $F_{\mathrm{S}}(x; N, 1 - 1/k) \le 2^{N^2}$ and exactness holds, so $k^*(N) \to \infty$ (without claiming uniform onset across all $k$ simultaneously!). Compiling this single generator via §4 produces **one** stateless binary polynomial-time permutation (with binary polynomial-time inverse) achieving $\lim_{N \to \infty} N^{-1} \ln J_\pi(x; N, \epsilon) = 0$ across all four scans and every fixed $\epsilon \in (0, 1)$.
   * The branch between Case A and Case B need not be algorithmically decidable from $M_x$, and the resulting defeating permutation depends on $x$ (no universal $x$-independent permutation is claimed).

4. **Lean boundary and minor Phase 96 cleanups (`C1-m1`–`C1-m3`):**
   * **Kernel-verified core vs. paper bit-time layer:** In [`NormalityChecker/Phase96SlotScheduler.lean`](../../../NormalityChecker/Phase96SlotScheduler.lean), `localPerm_master` and `streamLocalPerm_master` machine-check the exact rank/selection identities ($Q_A(R_A(v)) = v$ for $v \notin A$, $R_A(Q_A(r)) = r$), free-count bounds ($R_S(2r) \ge r$, $R_T(2r - 1) \ge r$), full bijection $\mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 2}$, inverse bound $\pi^{-1}(b) \le 2(b - 1)$, off-active cap $\pi(j) \le 2j$, cutoff invariance ($V = 4j$ forward, $V = 2(b - 1)$ inverse), and request-deadline compliance ($\pi^{-1}(t_u + 1) \le s_u$ across active, inactive/boundary $2t_u \le s_u$, and duplicate requests). In [`NormalityChecker/Phase96DescriptionCost.lean`](../../../NormalityChecker/Phase96DescriptionCost.lean), `order_to_descCost_transfer` machine-checks the leading-one-stripped description bound $C_x^t(N, \epsilon) \le \lfloor \log_2 J \rfloor + c_{\mathrm{ord}}$. Because Lean's `localActivePairs` scans $1 \le u \le \lfloor V / 4 \rfloor$ and `freeSelect` takes a `Finset.min'`, the $\ell(V)^2$ horizon regeneration and binary search over $[1, 2j]$ establishing multitape binary polynomial runtime remain explicit **paper proofs**. (A finite sequence of $R \ge 0$ sparse requests with last slot $S$, taking $S = 0$ when $R = 0$, embeds into a total `IsSparseRequestStream` by setting $\mathrm{reqs}(u) = (S + 4(u - R), 1)$ for all $u > R$: this preserves evenness, strict slot growth $S + 4 > S$, sparsity $S + 4(u - R) \ge 4u$, target positivity, and inactivity $2 \cdot 1 < 4u \le S + 4(u - R)$ per `Phase96SlotScheduler.lean:1530–1534`, whereas $(4u, 1)$ alone would decrease slots after e.g. a sole request at $N = 9$ with $s_1 = 16$.)
   * **Forward $4j$ cutoff sharpness (`C1-m1`):** On `dense(1) = (3, 5, 7, 9, 11, 13)` (empty for $N > 1$), active pairs are $(4, 3), (8, 5), (12, 7), (16, 9), (20, 11), (24, 13)$. At trial $j = 7$, $R_S(7) = 6$ and $Q_T(6) = 10$ (yielding $\pi(7) = 11$) because target $9$ is removed by slot $s_4 = 16 \in (2j, 4j]$. Truncating the forward cutoff from $4j = 28$ to $2j = 14$ misses $(16, 9)$ and outputs $10 = \pi(16)$, violating injectivity. [`verify.py`](verify.py) enforces this exact negative control.
   * **Total generator symbol in sharp magnitude (`C1-m2`) & padded-word pretest (`C1-m3a`):** In `BinarySearch/README.md` §5's sharp-cap recurrence $s_N = 2\max\{s_{N-1}/2 + 1, N 2^{\lceil\sqrt{N}\rceil}, \lceil g_N^{1/d}\rceil\}$, one uses the total generator's integer output $g_N \ge 2$ (which equals the mathematical least winner $f_N$ eventually, whereas $f_N$ can be $\infty$ at small $N$). In §3's padded description $z = 1^m 0 w 0^k 1 p$, rejecting $m > 2\ell(|z|) + 1$ (or directly comparing the $m$-bit integer $N$ against $|z|^2$) takes $O(|z|)$ bit steps before any loop up to $N$.

---

## 2. Two-Gap Simplification Without Diophantine Separation (C2)

We now prove that **exact star separation is completely unnecessary** for the conditional $\mathrm{P} \ne \mathrm{NP}$ implication. Replacing star discrepancy at $1 - 1/k$ by instantaneous extreme discrepancy with a two-sided rational buffer ($1/2 \to 3/8 \to 1/4$) drops the witness width from $N^2 + 1$ to $N + 1$ bits, drops precision from $O(N^6)$ to $N(N - 1) + 5$ bits, removes irrationality and Diophantine lower bounds from verification altogether, and makes the surrogate verifier sound and complete at **every** horizon $N \ge 1$.

### 2.1 Precision Budget $p(N) = N(N - 1) + 5$, Circular Movement, and Perturbation Geometry

For real $u, v \in [0, 1)$, denote circular distance on $\mathbb{R} / \mathbb{Z}$ by

~~~math
d_{\mathbb{T}}(u, v) = \min\bigl(|u - v|,\ 1 - |u - v|\bigr) = \min_{m \in \mathbb{Z}} |u - v - m|.
~~~

**Lemma 2.1 (Quadratic precision and uniform $1/32$ circular movement).** *Let $N \ge 1$, $p(N) = N(N - 1) + 5$, and $x, \hat{x} \in \mathbb{R}$ satisfy $|\hat{x} - x| \le 2^{-p(N)}$. Then for every integer base $2 \le b \le 2^N$ and every observation index $0 \le i < N$ (including the zeroth observation $i = 0$),*

~~~math
|b^i \hat{x} - b^i x| \le \frac{1}{32} \qquad \text{and} \qquad d_{\mathbb{T}}\bigl(\{b^i x\}, \{b^i \hat{x}\}\bigr) \le \frac{1}{32}.
~~~

*Proof.* Since $0 \le i \le N - 1$ and $2 \le b \le 2^N$, we have $1 = b^0 \le b^i \le b^{N - 1} \le (2^N)^{N - 1} = 2^{N(N - 1)}$ (including $N = 1$, where $i = 0$, $N(N - 1) = 0$, and $p(1) = 5$). Multiplying $|\hat{x} - x| \le 2^{-N(N - 1) - 5}$ by $b^i$ yields

~~~math
|b^i \hat{x} - b^i x| = b^i |\hat{x} - x| \le 2^{N(N - 1)} \cdot 2^{-N(N - 1) - 5} = 2^{-5} = \frac{1}{32}.
~~~

Write $b^i x = \lfloor b^i x \rfloor + \{b^i x\}$ and $b^i \hat{x} = \lfloor b^i \hat{x} \rfloor + \{b^i \hat{x}\}$. Setting $m_i = \lfloor b^i \hat{x} \rfloor - \lfloor b^i x \rfloor \in \mathbb{Z}$ gives $|\{b^i x\} - \{b^i \hat{x}\} - m_i| = |b^i x - b^i \hat{x}| \le 1/32$, even when $b^i x$ and $b^i \hat{x}$ straddle an integer and $\{b^i x\}, \{b^i \hat{x}\}$ lie on opposite sides of the cut $0 \equiv 1$. $\square$

*Sharpness & regression controls:* At the top base $b = 2^N$ and last observation $i = N - 1$, $b^{N - 1} \cdot 2^{-p(N)} = 1/32$ holds with equality (including at $N = 1, i = 0, p(1) = 5$), while losing one precision bit ($p(N) - 1$) permits movement $1/16 > 1/32$. At $N = 16$:
* For `GF-697` §6's quadratic base ceiling $b = 4^{16} = 2^{32}$, the naive linear precision $2N + 5 = 37$ permits $\delta = 1 / (2 b^{15}) = 2^{-481} \le 2^{-37}$, producing a full **half-turn** $b^{15} \delta = 1/2$, whereas $2N(N - 1) + 5 = 485$ achieves $1/32$ sharply.
* For C2's linear base ceiling $b = 2^{16}$, naive linear precision $N + 5 = 21$ likewise permits $\delta = 2^{-241} \le 2^{-21}$ with half-turn $b^{15} \delta = 1/2$, whereas $p(16) = 16 \cdot 15 + 5 = 245$ achieves $1/32$ sharply.

---

**Lemma 2.2 (Extreme perturbation $\le 1/16$, tie-exact oscillation formula, and two-gap threshold $3/8$).** *Let $N \ge 1$ and let $u = (u_0, \dots, u_{N - 1})$ and $v = (v_0, \dots, v_{N - 1})$ belong to $[0, 1)^N$.*

1. **Circular stability:** *If $d_{\mathbb{T}}(u_i, v_i) \le \delta$ for all $0 \le i < N$ ($\delta \ge 0$), then $|D_N(u) - D_N(v)| \le 2\delta$.*
2. **Exact sorted formula with arbitrary ties:** *If $z_1 \le z_2 \le \cdots \le z_N$ is the nondecreasing sort of $u$, then*

~~~math
D_N(u) = \max_{1 \le k \le N}\Bigl(\frac{k}{N} - z_k\Bigr) + \max_{1 \le k \le N}\Bigl(z_k - \frac{k - 1}{N}\Bigr).
~~~

3. **Two-gap separation at $3/8$:** *Under the hypotheses of Lemma 2.1, put $\widehat{D}_N(b) = D_N\bigl((\{b^i \hat{x}\})_{0 \le i < N}\bigr)$. Then for **every** $N \ge 1$ and **every** $2 \le b \le 2^N$:*
   * $|D_N(x; b) - \widehat{D}_N(b)| \le 1/16$;
   * **Completeness:** $D_N(x; b) > 1/2 \implies \widehat{D}_N(b) > 7/16 > 3/8$;
   * **Soundness:** $\widehat{D}_N(b) > 3/8 \implies D_N(x; b) > 5/16 > 1/4$.

*Proof.*
(1) For $s \in [0, 1)$ and $\ell \in [0, 1]$, define the half-open circular arc $A(s, \ell) = \{y \in [0, 1) : \exists k \in \mathbb{Z},\ s \le y + k < s + \ell\}$, which equals $[s, s + \ell)$ when $s + \ell \le 1$ and $[0, s + \ell - 1) \cup [s, 1) = [0, 1) \setminus [s + \ell - 1, s)$ when $s + \ell > 1$. Because every half-open interval $[a, c) \subseteq [0, 1)$ ($0 \le a < c \le 1$) has empirical excess $F_N(u; [a, c)) - (c - a) = -\bigl(F_N(u; [0, 1) \setminus [a, c)) - (1 - (c - a))\bigr)$, taking complements converts absolute interval deviations into signed circular-arc excesses (`Phase93RangeCore.seqDiscrepancy_eq_sSup_arcExcess`):

~~~math
D_N(u) = \sup_{\substack{0 \le s < 1 \\ 0 \le \ell \le 1}} \bigl(F_N(u; A(s, \ell)) - \ell\bigr).
~~~

Fix any $(s, \ell) \in [0, 1) \times [0, 1]$. If $\ell + 2\delta \ge 1$ (full-circle wrap saturation), then $F_N(u; A(s, \ell)) - \ell \le 1 - \ell \le 2\delta \le D_N(v) + 2\delta$ since $F_N \le 1$ and $D_N(v) \ge 0$. If $\ell + 2\delta < 1$, set $s' = \{s - \delta\} \in [0, 1)$ and $\ell' = \ell + 2\delta \in [0, 1)$. For each $u_i \in A(s, \ell)$, choose $k \in \mathbb{Z}$ with $s \le u_i + k < s + \ell$ and $m_i \in \mathbb{Z}$ with $|u_i - v_i - m_i| \le \delta$; then $s - \delta \le v_i + (k + m_i) < s + \ell + \delta$, so subtracting $\lfloor s - \delta \rfloor$ witnesses $v_i \in A(s', \ell')$. Consequently $F_N(u; A(s, \ell)) \le F_N(v; A(s', \ell'))$, whence

~~~math
F_N(u; A(s, \ell)) - \ell \le F_N(v; A(s', \ell')) - \ell' + 2\delta \le D_N(v) + 2\delta.
~~~

Taking the supremum over $(s, \ell)$ yields $D_N(u) \le D_N(v) + 2\delta$, and symmetry of $d_{\mathbb{T}}$ gives $|D_N(u) - D_N(v)| \le 2\delta$.

(2) Put $g(c) = F_N(u; [0, c)) - c$ on $[0, 1]$. Since $F_N(u; [a, c)) - (c - a) = g(c) - g(a)$ for $0 \le a < c \le 1$ and $g(0) = g(1) = 0$, $D_N(u) = \sup_{c \in [0, 1]} g(c) - \inf_{c \in [0, 1]} g(c)$ with $\sup g \ge 0 \ge \inf g$. Group equal sorted values into maximal tie blocks $z_{r_1} = \cdots = z_{s_1} < z_{r_2} = \cdots = z_{s_2} < \cdots < z_{r_m} = \cdots = z_{s_m}$ ($1 = r_1 \le s_1$, $r_{t + 1} = s_t + 1$, $s_m = N$). On each open gap between distinct values (and on $(z_N, 1]$, nonempty because $z_N < 1$), $g(c)$ decreases linearly with slope $-1$:
* Its right-hand limit at $z_{s_t}^+$ equals $s_t / N - z_{s_t}$, while within block $t$ ($r_t \le k \le s_t$) the expression $k / N - z_k$ attains its block maximum $s_t / N - z_{s_t}$ at the **last rank** $k = s_t$. Since $N / N - z_N = 1 - z_N > 0$, $\sup_{c \in [0, 1]} g(c) = \max_{1 \le k \le N} (k / N - z_k) > 0$.
* Its value at $z_{r_t}$ equals $(r_t - 1) / N - z_{r_t}$, while within block $t$ the expression $z_k - (k - 1) / N$ attains its block maximum $z_{r_t} - (r_t - 1) / N = -g(z_{r_t})$ at the **first rank** $k = r_t$. Since $z_1 - 0 = z_1 \ge 0$, $-\inf_{c \in [0, 1]} g(c) = \max_{1 \le k \le N} (z_k - (k - 1) / N) \ge 0$. Adding both maxima yields the stated formula identically across arbitrary ties.

(3) Combine Lemma 2.1 ($\delta = 1/32$) with (1) ($2\delta = 1/16$): $D_N(x; b) > 1/2 \implies \widehat{D}_N(b) \ge D_N(x; b) - 1/16 > 7/16 > 3/8$, and $\widehat{D}_N(b) > 3/8 \implies D_N(x; b) \ge \widehat{D}_N(b) - 1/16 > 5/16 > 1/4$. $\square$

*Why star discrepancy fails circular perturbation & differs from extreme:*
* **Cut instability of $D_N^\star$:** At $N = 3$, let $u = (1/3, 1/3, 63/64)$ and matched after-vector $v = (1/3, 1/3, 1/64)$, moving the third sample across $0 \equiv 1$ by circular distance $d_{\mathbb{T}}(63/64, 1/64) = 1/32$ and fixing the first two ($d_{\mathbb{T}}(1/3, 1/3) = 0$). Then $D_3^\star(u) = 1/3$ while $D_3^\star(v) = 2/3$, a jump of $1/3 \gg 1/16$ (indeed replacing $63/64 \mapsto 1/64$ by $1 - t \mapsto t$ for arbitrarily small $t \in (0, 1/3]$ preserves the $1/3$ jump as circular movement $2t \to 0$), whereas $D_3(u) = 2/3$ and $D_3(v) = 131/192$ differ by $|D_3(u) - D_3(v)| = |2/3 - 131/192| = 1/64 \le 1/16$.
* **Exact orbit separation between $D_N^\star$ and $D_N$:** At $x = 3/8$, base $b = 7$, and $N = 4$, the shifted orbit $\{7^i \cdot 3/8\} = (3/8, 5/8, 3/8, 5/8)$ has true star discrepancy $D_4^\star(3/8; 7) = 3/8 < 1/2$ (failing both $> 1/2$ and $> 3/8$ star tests) yet true extreme discrepancy $D_4(3/8; 7) = 3/4 > 1/2$ (accepted by C2's two-gap verifier).

---

### 2.2 Explicit Binary Prefix Language $L_x^{\mathrm{gap}} \in \mathrm{NP}$ and Polynomial Bit Cost

Fix a polynomial-time approximable real $x$ with dyadic approximation machine $M_x$ running in deterministic time $T_x(p) \le C_x(p + 1)^{d_x}$.

* **Padded candidate codec:** At horizon $N \ge 1$, every integer $b \in [0, 2^{N + 1} - 1]$ corresponds bijectively to its fixed-width $(N + 1)$-bit MSB-first binary string $\mathrm{pad}_{N + 1}(b) \in \{0, 1\}^{N + 1}$ (leading zeros permitted; e.g. $\mathrm{pad}_5(2) = \mathtt{00010}$ and $\mathrm{pad}_5(16) = \mathtt{10000}$ at $N = 4$). Note that $N + 1$ bits are mandatory to represent the top endpoint $b = 2^N = 10^N_2$; words decoding to $0, 1$, or $> 2^N$ are rejected by the range test $2 \le \mathrm{val}(w) \le 2^N$.
* **Exact integer verifier $V_x^{\mathrm{gap}}(1^N, w)$:** Given $N \ge 1$ and $w \in \{0, 1\}^{N + 1}$:
  1. Decode $b = \mathrm{val}(w)$ and reject unless $2 \le b \le 2^N$.
  2. Set $p = N(N - 1) + 5$ and call $M_x(p)$ to obtain integer $A_p$ with $|A_p / 2^p - x| \le 2^{-p}$.
  3. Compute the $N$ scaled fractional numerators $u_i = (b^i A_p) \bmod 2^p \in \{0, \dots, 2^p - 1\}$ for $0 \le i < N$ via the modular recurrence $u_0 = A_p \bmod 2^p$, $u_i = (b \cdot u_{i - 1}) \bmod 2^p$.
  4. Sort $(u_0, \dots, u_{N - 1})$ nondecreasingly into $v_1 \le \cdots \le v_N$ and accept iff the strict cleared-denominator integer inequality holds:

~~~math
8\Bigl(\max_{1 \le k \le N}\bigl(k \cdot 2^p - N v_k\bigr) + \max_{1 \le k \le N}\bigl(N v_k - (k - 1) 2^p\bigr)\Bigr) > 3 N \cdot 2^p.
~~~

  Dividing both sides by $8 N \cdot 2^p > 0$ shows that this integer test is algebraically identical to $\widehat{D}_N(b) > 3/8$ (strictly rejecting equality $\widehat{D}_N(b) = 3/8$).

* **Self-delimiting prefix language $L_x^{\mathrm{gap}} \subseteq \{0, 1\}^*$:**

~~~math
L_x^{\mathrm{gap}} = \bigl\{\mathtt{1}^N \mathtt{0} z : N \ge 1,\ z \in \{0, 1\}^*,\ |z| \le N + 1,\ \exists s \in \{0, 1\}^{(N + 1) - |z|}\ V_x^{\mathrm{gap}}(1^N, zs) = 1\bigr\}.
~~~

  Every string $u \in \{0, 1\}^*$ lacking a `0` delimiter (`""`, `"1"^N`), starting with `0` ($N = 0$), or having suffix length $|z| > N + 1$ after its first `0` is malformed and rejected in $O(|u|)$ steps.

**Lemma 2.3 (Unconditional $\mathrm{NP}$ membership and bit-operation bound).** *For every polynomial-time approximable real $x$, $L_x^{\mathrm{gap}} \in \mathrm{NP}$ unconditionally, with witness length at most $N + 1 \le |u|$ and deterministic verification time $O(N^{2 d_x} + N^4)$ bit operations on $u = \mathtt{1}^N \mathtt{0} z$.*

*Proof.* Parsing $u = \mathtt{1}^N \mathtt{0} z$ and checking $N \ge 1$, $|z| \le N + 1$, and $|s| = N + 1 - |z|$ costs $O(|u|)$ steps, with $|u| = N + 1 + |z| \in [N + 1, 2N + 2]$. Decoding $b = \mathrm{val}(zs)$ and testing $2 \le b \le 2^N$ costs $O(N)$ steps. Since $p = N(N - 1) + 5 = \Theta(N^2)$, running $M_x(p)$ takes $T_x(p) = O(N^{2 d_x})$ steps and outputs $A_p$ of at most $O(N^{2 d_x})$ bits; reducing $u_0 = A_p \bmod 2^p$ masks the low $p$ bits in linear time. Each of the $N - 1$ modular steps $u_i = (b \cdot u_{i - 1}) \bmod 2^p$ multiplies an $(N + 1)$-bit integer by a $p$-bit integer and masks $p$ bits, costing $O(N p) = O(N^3)$ schoolbook bit operations ($O(N^4)$ total; forming $b^i$ explicitly first also uses $\le N(N - 1) + 1 < p$ bits). Merge-sorting $N$ integers of $p$ bits takes $O(N \log N \cdot p) = O(N^3 \log N)$ bit steps, and the cleared-denominator check uses $O(N)$ additions and comparisons of $(p + \ell(N) + 4)$-bit integers ($O(N^3)$ steps). Total runtime is $O(N^{2 d_x} + N^4) = |u|^{O(1)}$. $\square$

---

### 2.3 Prefix-Completion Search Under $\mathrm{P} = \mathrm{NP}$, Compilation, and Partial $\mathrm{FNP}$ vs. $\mathrm{TFNP}$

**Theorem 2.4 (Two-Gap Conditional Separation).** *Let $x$ be polynomial-time approximable and satisfy **(H1)** and **(H2)**. Then $L_x^{\mathrm{gap}} \in \mathrm{NP} \setminus \mathrm{P}$, every deterministic $N^{O(1)}$-time list generator outputs a base passing $V_x^{\mathrm{gap}}(1^N, \cdot)$ on at most finitely many horizons $N$, and consequently $\mathrm{P} \ne \mathrm{NP}$.*

*Proof.* By Lemma 2.3, $L_x^{\mathrm{gap}} \in \mathrm{NP}$. Suppose for contradiction that $L_x^{\mathrm{gap}} \in \mathrm{P}$ (which holds in particular if $\mathrm{P} = \mathrm{NP}$), decided by one fixed deterministic machine $D$ in time $O(|u|^c)$. Define the uniform deterministic list generator $G_{\mathrm{gap}}(N)$ ($N \ge 1$):
1. **Nonemptiness query (`1` call):** Query $D(\mathtt{1}^N \mathtt{0})$. If `False`, output the empty list `[]` and halt.
2. **Bit-by-bit prefix completion (`N + 1` calls):** Set $z \leftarrow \varepsilon$. For $r = 1, \dots, N + 1$, query $D(\mathtt{1}^N \mathtt{0} z \mathtt{0})$; if `True`, set $z \leftarrow z \mathtt{0}$, else set $z \leftarrow z \mathtt{1}$.
3. **Decode (`0` extra oracle calls):** Output `[val(z)]`.

At horizon $N$, $G_{\mathrm{gap}}(N)$ makes at most $N + 2$ calls to $D$ on strings of length $\le 2N + 2$, running in deterministic time $O(N^{c + 1}) = N^{O(1)}$ (with zero advice or state carried across horizons). Whenever the feasible horizon set $\mathcal{H}_{3/8} = \{N \ge 1 : \exists b \in [2, 2^N],\ \widehat{D}_N(b) > 3/8\}$ contains $N$, step 1 sees `True`, the loop maintains $\mathtt{1}^N \mathtt{0} z \in L_x^{\mathrm{gap}}$ at every $r$ (since an accepting suffix begins with either `0` or `1`), and at $r = N + 1$ the empty suffix certifies $2 \le b_N := \mathrm{val}(z) \le 2^N$ and $\widehat{D}_N(b_N) > 3/8$ (in fact $b_N$ is the numerically least such base in $[2, 2^N]$). Whenever $N \notin \mathcal{H}_{3/8}$, $G_{\mathrm{gap}}(N)$ outputs `[]` cleanly after 1 query.

Now let $G$ be **any** deterministic $N^{O(1)}$-time list generator (such as $G_{\mathrm{gap}}$) that emits an accepted base on an infinite set of horizons $\mathcal{H}_G \subseteq \mathcal{H}_{3/8}$ (after discarding any malformed list entries $< 2$ in linear bit time). Under $L_x^{\mathrm{gap}} \in \mathrm{P}$, $\mathcal{H}_{G_{\mathrm{gap}}} = \mathcal{H}_{3/8}$, and by Lemma 2.2 completeness, every horizon $N$ witnessing **(H1)** satisfies $N \in \mathcal{H}_{3/8}$, so $\mathcal{H}_{3/8}$ is **infinite**. Compile $G$ via `GF-697` §4 (`Phase96SlotScheduler.streamLocalPerm`) into one stateless binary polynomial-time permutation $\pi : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 2}$ with binary polynomial-time inverse $\pi^{-1}$. Through horizon $N$, $G$ has emitted $u(N) \le N^{O(1)}$ total requests (indeed $u(N) \le N$ for $G_{\mathrm{gap}}$ since $|G_{\mathrm{gap}}(M)| \le 1$). For every $N \in \mathcal{H}_G$, let $b_N \in G(N)$ pass $V_x^{\mathrm{gap}}(1^N, \mathrm{pad}_{N + 1}(b_N)) = 1$:
* By Lemma 2.2 soundness, $\widehat{D}_N(b_N) > 3/8 \implies D_N(x; b_N) > 5/16 > 1/4$;
* By `streamLocalPerm_master` clause 7, $\pi^{-1}(b_N) \le s_{u(N)} = 2 u(N) \cdot 2^{\lceil\sqrt{N}\rceil} = 2^{\lceil\sqrt{N}\rceil} N^{O(1)}$.

Therefore $J_{\mathrm{E},\pi}(x; N, 1/4) \le \pi^{-1}(b_N) \le 2^{\lceil\sqrt{N}\rceil} N^{O(1)}$ for **every** $N \in \mathcal{H}_G$. Enumerating the infinite set $\mathcal{H}_G$ as $N_1 < N_2 < \cdots$ forces the lower limit along all horizons to vanish:

~~~math
0 \le \liminf_{N \to \infty} \frac{\ln J_{\mathrm{E},\pi}(x; N, 1/4)}{N} \le \lim_{m \to \infty} \frac{\lceil\sqrt{N_m}\rceil \ln 2 + O(\ln(2 N_m))}{N_m} = 0,
~~~

contradicting **(H2)** ($\liminf_{N \to \infty} N^{-1} \ln J_{\mathrm{E},\pi}(x; N, 1/4) > 0$). Hence no deterministic $N^{O(1)}$-time list generator succeeds infinitely often on $\mathcal{H}_{3/8}$, $L_x^{\mathrm{gap}} \notin \mathrm{P}$, and $\mathrm{P} \ne \mathrm{NP}$. $\square$

**Distinguishing infinitely-often partial search from eventual-totality $\mathrm{TFNP}$:**
* **Partial $\mathrm{FNP}$ regime (infinitely-often (H1) paired with (H2), without eventual (H1)):** The unary search relation $R_x^{\mathrm{gap}}(1^N, w) \iff |w| = N + 1 \land V_x^{\mathrm{gap}}(1^N, w) = 1$ belongs to $\mathrm{FNP}$ and under **(H1)** has infinitely many feasible unary inputs $\mathcal{H}_{3/8}$, while infinitely many other unary lengths $1^N$ could be empty. Note that **(H1)** alone gives neither a cofinite unary projection nor search hardness (for $x = 0$ with exact zero name, **(H1)** holds at every $N \ge 1$ and base $b = 2$ always wins). Moreover, a fixed finite cutoff $N_0$ **cannot** totalize a sporadic infinite set $\mathcal{H}_{3/8}$ without either missing empty horizons $N \ge N_0$ or permitting an unchecked dummy answer (which would let a trivial solver output the dummy everywhere). When infinitely-often **(H1)** is combined with **(H2)**, however, Theorem 2.4 already proves $R_x^{\mathrm{gap}} \in \mathrm{FNP} \setminus \mathrm{FP}$ and $L_x^{\mathrm{gap}} \in \mathrm{NP} \setminus \mathrm{P} \implies \mathrm{P} \ne \mathrm{NP}$ without requiring eventual availability.
* **Eventual-totality $\mathrm{TFNP}$ regime (under eventual (H1)):** Suppose instead that for **all** $N \ge N_0$ (for some finite integer $N_0 \ge 1$), some $b \in [2, 2^N]$ satisfies $D_N(x; b) > 1/2$ (hence $N \in \mathcal{H}_{3/8}$ for all $N \ge N_0$). Define $R_{x, N_0}^{\mathrm{gap}} \subseteq \{0, 1\}^* \times \{0, 1\}^*$ on **all binary strings** $u \in \{0, 1\}^*$ by two syntactically disjoint rules:
  1. If $u = \mathtt{1}^N$ with $N \ge N_0$: require $|w| = N + 1$ and $V_x^{\mathrm{gap}}(1^N, w) = 1$;
  2. Otherwise ($u$ contains at least one `0`, or $u = \mathtt{1}^N$ with $0 \le N < N_0$): require $w = \varepsilon$.

  Then $R_{x, N_0}^{\mathrm{gap}} \in \mathrm{TFNP}$: $|w| \le |u| + 1$, rule dispatch takes $O(|u|)$ steps, and every $u \in \{0, 1\}^*$ has a valid witness. Under **(H2)**, Theorem 2.4 proves that every deterministic polynomial-time list machine solves $R_{x, N_0}^{\mathrm{gap}}$ on at most finitely many unary inputs $1^N$ (whereas non-unary inputs are trivially solved by $\varepsilon$). Even if **(H2)** is weakened from $\liminf > 0$ to **positive upper rate** $\limsup_{N \to \infty} N^{-1} \ln J_{\mathrm{E},\pi}(x; N, 1/4) > 0$ across all invertible binary polynomial-time $\pi$, $R_{x, N_0}^{\mathrm{gap}} \notin \mathrm{FP}$ (and $\mathrm{P} \ne \mathrm{NP}$) still follows, because an everywhere-correct $\mathrm{FP}$ solver on $N \ge N_0$ compiles to $\lim_{N \to \infty} N^{-1} \ln J_{\mathrm{E},\pi}(x; N, 1/4) = 0$. Note that $N_0$ is a single finite integer constant in an **existential** $\mathrm{TFNP}$ construction; its value need not be effectively computable from the code of $M_x$.

---

### 2.4 Deriving (H1) from the Natural Upper Law, Parameterized Tradeoffs, and Comparison with `GF-697` §5

**Proposition 2.5 (Asymmetric KL bounds, entropy slack at $1/2$, and parameterized regimes).**
1. **Why midpoint $(1 - \epsilon)/2$ is not the KL minimizer, and why cap $2^N$ suffices at $1/2$:** For $0 < \epsilon < 1$, put $f(p) = D_{\mathrm{KL}}(p + \epsilon \Vert p)$ on $(0, 1 - \epsilon)$, so $I(\epsilon) = \inf_{0 < p < 1 - \epsilon} f(p) \ge 2\epsilon^2$. Reflection $p \mapsto 1 - \epsilon - p$ maps $f(p)$ to $D_{\mathrm{KL}}(p \Vert p + \epsilon)$, swapping the asymmetric arguments of $D_{\mathrm{KL}}$. At the midpoint $p_m = (1 - \epsilon)/2$,

~~~math
f'\Bigl(\frac{1 - \epsilon}{2}\Bigr) = 2\ln\frac{1 + \epsilon}{1 - \epsilon} - \frac{4\epsilon}{1 - \epsilon^2} = 4\int_0^\epsilon \Bigl(\frac{1}{1 - t^2} - \frac{1}{1 - \epsilon^2}\Bigr)\,dt < 0,
~~~

   so the unique convex minimizer of $f$ lies strictly in $((1 - \epsilon)/2, 1 - \epsilon)$. At $\epsilon = 1/2$, evaluating $f$ at $p = 1/3$ (and comparing with midpoint $p = 1/4$) gives

~~~math
\frac{1}{2} = 2\Bigl(\frac{1}{2}\Bigr)^2 \le I(1/2) \le f(1/3) = D_{\mathrm{KL}}\Bigl(\frac{5}{6} \,\Big\Vert\, \frac{1}{3}\Bigr) = \frac{1}{6}\ln\frac{5^5}{2^7} < f(1/4) = \frac{1}{2}\ln 3 < \ln 2,
~~~

   since $5^5 = 3125 < 3456 = 27 \cdot 2^7$ and $3 < 4 = 2^2$. Furthermore, $5^{500} < 2^{1174}$ yields $a(1/2) = I(1/2) / \ln 2 \le f(1/3) / \ln 2 < 79/100 < 1$, while $36 \ln 2 < 25$ yields $a(1/2) \ge 1 / (2 \ln 2) > 18/25 = 72/100$, hence $a(1/2) \in (72/100, 79/100)$. Recall $F_{\mathrm{E}}(x; N, 1/2) = J_{\mathrm{E},\mathrm{nat}}(x; N, 1/2) + 1$. Because of the strict rate slack below $\ln 2$:
   * If $\liminf_{N \to \infty} N^{-1} \ln J_{\mathrm{E},\mathrm{nat}}(x; N, 1/2) < \ln 2$ (in particular if $\liminf \le I(1/2)$), then $J_{\mathrm{E},\mathrm{nat}}(x; N, 1/2) \le 2^N - 1$ and hence $F_{\mathrm{E}}(x; N, 1/2) \le 2^N$ holds infinitely often, implying **(H1)**.
   * If $\limsup_{N \to \infty} N^{-1} \ln J_{\mathrm{E},\mathrm{nat}}(x; N, 1/2) < \ln 2$ (in particular under the natural upper law at $\epsilon = 1/2$ alone), then $F_{\mathrm{E}}(x; N, 1/2) \le 2^N$ holds for all $N \ge N_0$, implying **eventual (H1)**.

2. **Parameterized tolerances $(\epsilon_{\mathrm{lo}}, \tau, \epsilon_{\mathrm{hi}})$ and polynomial bit caps $b \le 2^{P(N)}$:**
   For any rational $0 < \epsilon_{\mathrm{lo}} < \epsilon_{\mathrm{hi}} < 1$ with gap $\Delta = \epsilon_{\mathrm{hi}} - \epsilon_{\mathrm{lo}}$, integer polynomial $P(N) \ge 1$, witness width $m(N) = P(N) + 1$, midpoint $\tau = (\epsilon_{\mathrm{lo}} + \epsilon_{\mathrm{hi}}) / 2$, and precision $p(N) = P(N)(N - 1) + g + 1$, pointwise circular movement is $\le \delta = 2^{-g - 1}$ and generic extreme discrepancy perturbation is $\le 2\delta = 2^{-g}$. Because both target thresholds ($> \epsilon_{\mathrm{hi}}$, $> \epsilon_{\mathrm{lo}}$) and the midpoint test ($> \tau$) are **strict**, the sufficient condition **$2^{-g} \le \Delta / 2$** already guarantees that $> \epsilon_{\mathrm{hi}}$ implies $\widehat{D}_N > \tau$ and $\widehat{D}_N > \tau$ implies $D_N > \epsilon_{\mathrm{lo}}$ in $\mathrm{poly}(N)$ bit time (taking $2^{-g} \le \Delta / 4$, e.g. $g \ge 5$ at $\Delta = 1/8$, merely adds an interior $\Delta / 4$ margin):
   * *Small-tolerance regime $(\epsilon_{\mathrm{lo}}, \tau, \epsilon_{\mathrm{hi}}) = (1/8, 3/16, 1/4)$:* $\Delta = 1/8$ satisfies $2^{-g} \le \Delta / 2$ at $g = 4$ ($p(N) = N(N - 1) + 5$, perturbation $1/16$: $> 1/4 \implies > 3/16$ strictly, and $> 3/16 \implies > 1/8$ strictly), with linear cap $b \le 2^N$ since the midpoint upper bound gives $1/8 \le I(1/4) \le D_{\mathrm{KL}}(5/8 \Vert 3/8) = \tfrac{1}{4}\ln(5/3) < \ln 2$ ($5 < 3 \cdot 2^4$). For $\Delta = 1/16$ (e.g. $(1/8, 5/32, 3/16)$), adding 1 precision bit to $g = 5$ ($p(N) = N(N - 1) + 6$, $2\delta = 1/32 = \Delta / 2$) is **sufficient** under the generic independent-sample bound, though not proved necessary on the coupled radix orbit: since all signed errors $b^i(\hat{x} - x)$ ($0 \le i < N$) share the sign of $\hat{x} - x$ and lie in one interval of width $\le 1/32$, rotating the approximate configuration by minus that interval's midpoint ($\mp 1/64$) and using rotation invariance of $D_N$ already halves the coupled-orbit discrepancy shift to $\le 1/32$ at $g = 4$.
   * *High-tolerance regime $(\epsilon_{\mathrm{lo}}, \tau, \epsilon_{\mathrm{hi}}) = (1/2, 5/8, 3/4)$:* Pinsker's lower bound gives $I(3/4) \ge 2(3/4)^2 = 9/8 > \ln 2$, while evaluating $f(p) = D_{\mathrm{KL}}(p + 3/4 \Vert p)$ at $p = 1/5$ yields $20 f(1/5) = \ln(19^{19} / 2^{42}) < 40 \ln 2$ because $19^{19} < 2^{82}$, so

~~~math
\ln 2 < \frac{9}{8} \le I(3/4) \le f(1/5) = \frac{1}{20}\ln\frac{19^{19}}{2^{42}} < 2\ln 2 < f(1/8) = \frac{3}{4}\ln 7 < 3\ln 2.
~~~

     Thus under the natural law, linear cap $2^N$ fails eventually, whereas **quadratic cap $b \le 2^{2N}$ already succeeds eventually** ($2N + 1$ witness bits, $p(N) = 2N(N - 1) + 5$), as does cubic cap $2^{3N}$ (which is all the coarser midpoint upper bound $f(1/8) = \tfrac{3}{4}\ln 7$ certified). For any fixed tolerance $\epsilon_{\mathrm{hi}} \in (0, 1)$, quadratic exponent $P(N) = N^2$ supplies infinitely many capped hits whenever $\liminf_{N \to \infty} N^{-1} \ln F_{\mathrm{E}}(x; N, \epsilon_{\mathrm{hi}}) < \infty$, and eventual capped hits at that fixed tolerance whenever $\limsup_{N \to \infty} N^{-1} \ln F_{\mathrm{E}}(x; N, \epsilon_{\mathrm{hi}}) < \infty$.

3. **Relaxed subexponential resistance and windowed $\mathrm{TFNP}$ schedules:**
   * *Zero lower logarithmic rate permitted:* Fixing any integer $h \ge 2$ and replacing $\lceil\sqrt{N}\rceil$ in §4 by $\lceil N^{1/h}\rceil$ (regenerating horizons up to $\ell(V)^h = \ell(V)^{O(1)}$) lowers the request deadline to $2 u \cdot 2^{\lceil N^{1/h}\rceil} = 2^{N^{1/h} + O(\ln(2N))}$. Hence **(H2)** can be weakened to: *there exists $\alpha > 0$ such that every invertible binary polynomial-time permutation $\pi$ eventually satisfies $J_{\mathrm{E},\pi}(x; N, 1/4) > 2^{N^\alpha}$* (choosing $h > 1/\alpha$).
   * *Polynomial-window $\mathrm{TFNP}$ (`C0-blind.md` §6):* If instead of every $N \ge N_0$, every polynomial interval $[n, n^d]$ ($n \ge n_0$) contains at least one $N$ with $N \in \mathcal{H}_{3/8}$, asking on $1^n$ for $(N \in [n, n^d], w)$ yields a genuine reindexed $\mathrm{TFNP}$ problem whose $n^{O(1)}$-time list compilation at horizon $n$ forces $\ln J_{\mathrm{E},\pi}(x; N, 1/4) = O(\sqrt{n} + \ln(2n)) = o(N)$ along infinitely many $N \ge n$, contradicting **(H2)**.

| Feature | `GF-697` §5 (`BinarySearch/README.md`) | C2 Two-Gap Theorem (Here) | Scope & Strength Comparison |
| :--- | :--- | :--- | :--- |
| **Statistical premises for $\mathrm{P} \ne \mathrm{NP}$** | Full law across all 4 scans & all $\epsilon \in (0, 1)$ across invertible binary-P $\pi$. | **(H1)** i.o. extreme $> 1/2$ in $[2, 2^N]$ + **(H2)** $\liminf N^{-1}\ln J_{\mathrm{E},\pi}(1/4) > 0$. | **Weaker sufficient premises** in C2 (1 scan, 2 fixed tolerances, i.o. availability, no lower law at $1/2$). |
| **Diophantine separation / irrationality** | Required ($\|qx\| > 2^{-8\ell(q)^2 - 4}$ + irrationality) for $V_x^\star$ exactness past unknown $N_0(x)$. | **None** ($V_x^{\mathrm{gap}}$ holds at **every** $N \ge 1$, even on rationals or grid hits). | **Simpler verifier & weaker premise** in C2 (no separation onset needed for soundness). |
| **Witness width & precision** | $N^2 + 1$ bits; $p = 8B^2 + B + 6 = O(N^6)$ bits; $N^2 + N$ prefix queries. | $N + 1$ bits; $p = N(N - 1) + 5 = O(N^2)$ bits; $N + 2$ prefix queries. | **Smaller sufficient budgets** in C2 (enabled by $I(1/2) \le f(1/3) < \tfrac{1}{2}\ln 3 < \ln 2$ and circular stability of $D_N$). |
| **Simultaneous zero limits under $\mathrm{P} = \mathrm{NP}$** | Proves $\lim_{N \to \infty} N^{-1} \ln J_\pi(N, \epsilon) = 0$ for **all 4 scans** and **every** $\epsilon < 1$ under full natural law. | Yields $\liminf_{N \to \infty} N^{-1} \ln J_{\mathrm{E},\pi}(N, 1/4) = 0$ (or $\lim = 0$ under eventual (H1)) for **extreme at $1/4$**. | **`GF-697` §5 establishes a broader conclusion** from its stronger premise (all 4 scans across all $\epsilon < 1$ via cap $2^{N^2}$ and descending $e_k = 1 - 1/k$, vs. a single scan and tolerance in C2). |
| **Sharp polynomial cap $b_j \le 2j^d$** | Attains $\lim N^{-1}\ln J = I(\epsilon)/d$ using exact least star winner $f_N$. | Surrogate $> 3/8$ can pick smaller bases with $D_N \in (5/16, 1/2]$, not tracking exact $f_N$. | **`GF-697` §5 supplies sharp $I(\epsilon)/d$ matching** via exact least-winner tracking, which C2's relaxed surrogate does not track. |

---

### 2.5 Exact Scope: Advice, Randomization, Completeness Status, and Why $\mathrm{P} \ne \mathrm{NP}$ Does Not Mean "Exponential Time Forever"

1. **Existential hard family at fixed $x$ vs. open completeness status:** Theorem 2.4 constructs (conditionally on (H1)–(H2)) a fixed language $L_x^{\mathrm{gap}} \in \mathrm{NP} \setminus \mathrm{P}$ witnessing $\mathrm{P} \ne \mathrm{NP}$. Neither a reduction from 3-SAT to $L_x^{\mathrm{gap}}$ nor a proof of non-completeness is given here: whether $L_x^{\mathrm{gap}}$ could be $\mathrm{NP}$-complete or $\mathrm{NP}$-intermediate under $\mathrm{P} \ne \mathrm{NP}$ remains **open** (Ladner 1975 shows in general that $\mathrm{P} \ne \mathrm{NP}$ implies the existence of intermediate degrees in $\mathrm{NP} \setminus \mathrm{P}$, without classifying this specific language).
2. **Polynomial advice ($\mathrm{FP/poly}$ and $\mathrm{P/poly}$), bounded Kolmogorov description vs. uniform regeneration, & preprocessing clocks:**
   * On the **unary search relation** $R_x^{\mathrm{gap}}(1^N, w)$, there is only one unary input $1^N$ of length $N$. An advice string $\alpha_N \in \{0, 1\}^{N + 1}$ of **$N + 1$ bits** suffices (storing one $(N + 1)$-bit winning base $w_N^* \in [2, 2^N]$ when feasible, or the invalid all-zero word $0^{N + 1}$ to signal infeasibility; $N + 2$ bits with an explicit flag bit also works), solving $R_x^{\mathrm{gap}}$ in deterministic linear time $O(N)$. Hence **$R_x^{\mathrm{gap}} \in \mathrm{FP/poly}$ unconditionally** for every real $x$. Likewise, any preprocessing model restricted to **polynomially many supplied bits** ($\le N^{O(1)}$ bits at horizon $N$, charging explicit tape or random-access read cost per query) embeds into $\mathrm{FP/poly}$ (or $\mathrm{P/poly}$).
   * Why this causes no contradiction with **(H2)**: at a fixed computable name $M_x$, one single finite Turing program can, given $N$, exhaustively test all $w \in \{0, 1\}^{N + 1}$ and output the lexicographically first valid advice string $\alpha_N$, so $\alpha_N$ has **bounded conditional Kolmogorov complexity** $K(\alpha_N \mid N) = O(1)$. The obstacle is **not** noncomputability or description length, but **efficient uniform regeneration**: $\pi(j)$ must regenerate the request lists for $1 \le N \le \ell(4j)^2$ inside a single uniform deterministic clock $\ell(j)^{O(1)}$ without externally supplied per-horizon advice strings.
   * Subtlety on $L_x^{\mathrm{gap}}$ vs. $R_x^{\mathrm{gap}}$: one selected witness $w_N^*$ per horizon does **not** generally decide $L_x^{\mathrm{gap}}(\mathtt{1}^N \mathtt{0} z)$ on arbitrary prefixes $z \in \{0, 1\}^{\le N + 1}$ that diverge from $w_N^*$ (another base $w' \ne w_N^*$ might extend $z$ unless $w_N^*$ is unique; across $0 \le |z| \le N + 1$ there are $2^{N + 2} - 1$ syntactically valid prefix tuples, including $2^{N + 1}$ full-width tuples of length $2N + 2$). Even if $L_x^{\mathrm{gap}} \in \mathrm{P/poly}$, the resulting circuit family only yields a nonuniform $\mathrm{FP/poly}$ search solver, not a uniform deterministic $N^{O(1)}$-time generator.
3. **Randomization ($\mathrm{BPP}$ decision vs. bounded-error and expected-time search) & average-case complexity:**
   * Consider an explicit **worst-case polynomial-time randomized search model**: a probabilistic Turing machine $G(1^N; r)$ running in worst-case time $N^{O(1)}$ that, on every feasible unary horizon $N \in \mathcal{H}_{3/8}$, outputs with probability $\ge 2/3$ over its coin string $r$ a witness $w \in \{0, 1\}^{N + 1}$ passing $V_x^{\mathrm{gap}}(1^N, w) = 1$ (filtering outputs through $V_x^{\mathrm{gap}}$ eliminates false positives, whereas expected-polynomial-time Las Vegas search allows unbounded worst-case clocks on rare coin strings, and $\mathrm{BPP}$ is a two-sided-error decision class on languages). If $L_x^{\mathrm{gap}} \in \mathrm{BPP}$, majority amplification using $O(\log N)$ independent repetitions per call reduces per-query error to $\le \tfrac{1}{3(N + 2)}$, so a union bound over the $\le N + 2$ adaptive prefix queries yields worst-case $\mathrm{poly}(N)$-time randomized search succeeding with probability $\ge 2/3$ on every feasible horizon.
   * Why this yields neither an automatic deterministic reversible order $\pi$ nor a randomized lower bound from **(H2)**: inside the stateless §4 compiler, independent calls to $\pi(j)$, $\pi(j')$, and $\pi^{-1}(b)$ must see the **same** `localActive` table; drawing fresh coins per call can change or miss witnesses across calls and break bijectivity, while fixing one infinite coin tape $r$ does not by itself make the required segment of $r$ uniformly computable in deterministic $\ell(j)^{O(1)}$ time (though neither observation rules out compilation under derandomization hypotheses such as $\mathrm{P} = \mathrm{BPP}$). Consequently, **(H2)** implies no automatic lower bound against $\mathrm{BPP}$ or randomized search, approximate tests below $1/4$, or average-case inputs over random $x$.
4. **Interface to native-constant search (Package F / C3):** A deterministic source-specific generator for a named constant ($\sqrt{2}, \varphi, \pi, \ln 2, e$) that runs in time $N^{O(1)}$—charging approximation of $x$, all rejected candidates, and all emitted bits rather than leaving an exponential witness space unsearched—compiles via `GF-697` §4 into a binary polynomial-time permutation placing its emitted entries by trial $\le 2^{\lceil\sqrt{N}\rceil} N^{O(1)}$. Runtime compliance **alone** does not defeat any rate (the empty generator $G(N) = []$ runs in $O(1)$ time); obtaining an **unconditional** zero-liminf (respectively zero-limit) permutation at a fixed tolerance $\epsilon \in (0, 1)$ additionally requires proving that the emitted lists contain **actual $> \epsilon$ failing bases** on infinitely many horizons $N$ (respectively all sufficiently large $N$).
5. **Concrete examples showing why "$\mathrm{P} \ne \mathrm{NP}$" does NOT mean "this task takes exponential time forever":**
   * **Example A (Easy polynomial-time irrational regardless of $\mathrm{P}$ vs. $\mathrm{NP}$):** Let $x_{\mathrm{sparse}} = \sum_{m = 1}^\infty 2^{-4^m}$, which is irrational (non-periodic binary expansion) and computable to $p$ bits in $O(p)$ time. At every horizon $N = 3 \cdot 4^{k - 1}$ ($k \ge 2$) and fixed base $b = 2$, the first three fractional bits of $\{2^i x_{\mathrm{sparse}}\}$ ($0 \le i < N$) inspect binary positions $\{i + 1, i + 2, i + 3\} \subseteq \{1, \dots, N + 2\}$ with $N + 2 < 4^k$. Only the $k - 1$ isolated positions $4^1, \dots, 4^{k - 1}$ equal `1`, and each isolated `1` spoils three starting shifts, so exactly $N - 3(k - 1)$ shifts ($9$ of $12$ shifts at $k = 2$) begin with `000` and lie in $[0, 1/8)$. Since $3(k - 1) / N = (k - 1) / 4^{k - 1} \le 1/4$, we obtain $D_N(x_{\mathrm{sparse}}; 2) \ge (N - 3(k - 1)) / N - 1/8 \ge 5/8 > 1/2$. Emitting the canonical binary list `[2]` takes **$O(1)$ time** (while reading $1^N$ and writing the $(N + 1)$-bit padded $\mathrm{FNP}$ witness $\mathrm{pad}_{N + 1}(2) = \mathtt{0}^{N - 1}\mathtt{10}$ takes $\Theta(N)$ time), regardless of whether $\mathrm{P} \ne \mathrm{NP}$.
   * **Example B (Easy subsequences under the weakened upper-rate $\mathrm{TFNP}$ premise):** Infinitely many polynomial-time-solvable feasible horizons are **excluded by (H2)** (since compiling an infinitely-often winning list forces $\liminf N^{-1}\ln J_{\mathrm{E},\pi}(x; N, 1/4) = 0$), and are contemplated **only** in §2.3's weakened eventual-totality $\mathrm{TFNP}$ variant replacing **(H2)** by positive **upper** rate $\limsup_{N \to \infty} N^{-1} \ln J_{\mathrm{E},\pi}(x; N, 1/4) > 0$. In that weakened quantifier regime (illustrated as a logical scenario; no polynomial-time real $x$ realizing both planted easy horizons and universal $\limsup > 0$ is constructed here), $R_{x, N_0}^{\mathrm{gap}} \notin \mathrm{FP}$ holds even if an infinite subsequence of horizons admits $\Theta(N)$-time padded witnesses, because $\notin \mathrm{FP}$ only forbids a single polynomial bound valid across *all* lengths.
   * **Example C (Padded 3-SAT in quasipolynomial time $2^{O((\log N)^2)} \ll 2^N$):** Keep an $m$-bit 3-SAT formula $\varphi$ ($|\varphi| = m \ge 1$) inside the input and append recognizable deterministic padding:

~~~math
L_{\mathrm{pad}} = \bigl\{\mathtt{1}^m \mathtt{0} \varphi \mathtt{1}^{2^{\lceil\sqrt{m}\rceil}} : |\varphi| = m \ge 1 \text{ and } \varphi \in \text{3-SAT}\bigr\},
~~~

     which has physical length $N = 2m + 1 + 2^{\lceil\sqrt{m}\rceil} > 2^{\lceil\sqrt{m}\rceil}$ (so $m < (\log_2 N)^2$) and lies in $\mathrm{NP}$. Enumerating at most $2^m$ truth assignments and checking $\varphi$ solves $L_{\mathrm{pad}}$ in deterministic quasipolynomial time $2^m m^{O(1)} = 2^{O((\log N)^2)} \ll 2^N$ (as a pure scale comparison at $N = 1{,}000$, $N^{\log_2 N} \approx 7.90 \times 10^{29}$ versus $2^{1000} \approx 1.07 \times 10^{301}$). Under an **explicit no-$2^{o(m)}$-time assumption** for $m$-bit 3-SAT (stronger than $\mathrm{P} \ne \mathrm{NP}$, since $\mathrm{P} \ne \mathrm{NP}$ alone supplies no superpolynomial lower bound at this padded scale or for $L_x^{\mathrm{gap}}$), $L_{\mathrm{pad}} \notin \mathrm{P}$ because an $N^c$-time decider would decide $\varphi$ in $O((2m + 1 + 2^{\lceil\sqrt{m}\rceil})^c) = 2^{O(\sqrt{m})} = 2^{o(m)}$ steps including writing the padding.

---

## 3. Dependency, Prior-Art, and Failed-Variants Ledger

### 3.1 Primary Sources and Repository Dependencies

| Source / Artifact | Exact Role in Package C | Scope / Status |
| :--- | :--- | :--- |
| Cook (2000), *The P versus NP Problem* (Clay Math. Inst.) | Primary definitions of $\mathrm{P}$, $\mathrm{NP}$ verifier relation $R(u, y)$, and polynomial balance in physical input string length $|u|$. | Classical primary definition. |
| Megiddo & Papadimitriou (1991), *Theor. Comput. Sci.* 81(2), 317–324 | Primary definitions of $\mathrm{FNP}$, $\mathrm{FP}$, $\mathrm{TFNP}$ totality across $\{0, 1\}^*$, triviality of $\mathrm{TFNP}$ existence projection vs. prefix completion, and the $\mathrm{NP} = \mathrm{coNP}$ obstruction to reducing SAT search to a $\mathrm{TFNP}$ search problem via invalid-pullback certificates (Thm. 2.1). | Classical primary theorem. |
| Berman (1978), *SIAM J. Comput.* 7(1); Mahaney (1982), *J. Comput. Syst. Sci.* 25(2); Ladner (1975), *J. ACM* 22(1) | Tally/sparse non-$\mathrm{NP}$-completeness (explaining why cofinite unary existence lies in $\mathrm{P}$, while prefix self-reduction operates on binary prefix tuples $\mathtt{1}^N\mathtt{0}z$) and general existence of intermediate degrees in $\mathrm{NP} \setminus \mathrm{P}$ (without classifying $L_x^{\mathrm{gap}}$). | Classical context (no benchmark dependency). |
| [`NormalityChecker/Phase93RangeCore.lean`](../../../NormalityChecker/Phase93RangeCore.lean) | Kernel-verified `seqDiscrepancy`, `radixDiscrepancy`, `starDiscrepancy`, `inCircularArc`, `arcExcess_complement`, and `seqDiscrepancy_eq_sSup_arcExcess`. | **Kernel-verified** prerequisite. |
| [`NormalityChecker/Phase95OrderIndex.lean`](../../../NormalityChecker/Phase95OrderIndex.lean) | Kernel-verified `trialIndex`, `extremeTrialIndex`, `starTrialIndex`, and four-scan dominance `four_trialIndices_chain`. | **Kernel-verified** prerequisite. |
| [`NormalityChecker/Phase96SlotScheduler.lean`](../../../NormalityChecker/Phase96SlotScheduler.lean) & [`Phase96DescriptionCost.lean`](../../../NormalityChecker/Phase96DescriptionCost.lean) | Kernel-verified `natToBits`/`bitsToNat`, `stripUnaryOnes`, `localPerm_master`, `streamLocalPerm_master`, and `order_to_descCost_transfer`. | **Kernel-verified** scheduling core. |
| [`notes/phase96/BinarySearch/README.md`](../../phase96/BinarySearch/README.md) (`GF-697`), [`reviews/phase96/C1-review.md`](../../../reviews/phase96/C1-review.md), [`reviews/phase97/C0-blind.md`](../../../reviews/phase97/C0-blind.md) | Audited Phase 96 theorem text, minor review items `C1-m1`–`C1-m3`, and independent blind Phase 97 complexity reconstruction. | Reconciled in §§1–2 above. |

### 3.2 Preserved Failed and Obstructed Variants

| Variant Tested | Failure Mechanism / Exact Counterexample | Surviving Valid Formulation |
| :--- | :--- | :--- |
| **Binary horizon input $\mathrm{bin}(N)$ in $L_x$** | Input length at empty prefix $z = \varepsilon$ is $O(\log N)$, making witness width $N + 1$ and precision $N(N - 1) + 5$ exponential in input length; defeats *this* verifier's polynomial balance and verification budget (without proving $\mathrm{NP}$ nonmembership for all $x$; e.g. for $x = 0$ with exact zero name every base in $[2, 2^N]$ passes). | Unary horizon $\mathtt{1}^N \mathtt{0} z$ ($|u| \ge N + 1$). |
| **Using `GF-667` unconditional base bound as $\mathrm{NP}$ witness range** | Iterated squaring in `GF-667` yields a base ceiling $2^{2^{\Omega(N)}}$ requiring $2^{\Omega(N)}$ witness bits; fails polynomial balance on $1^N$. | Explicit cap $b \le 2^N$ (C2) or $b \le 2^{N^2}$ (`GF-697`), supplied by (H1) or natural upper rate. |
| **Two-gap circular perturbation on star discrepancy $D_N^\star$** | Moving one point by $1/32$ across $0 \equiv 1$ in $u = (1/3, 1/3, 63/64) \mapsto (1/3, 1/3, 1/64)$ jumps $D_3^\star$ by $1/3 \gg 1/16$ (while $D_3$ shifts from $2/3$ to $131/192$ by $1/64$). | Use extreme discrepancy $D_N$ (`|ΔD_N| ≤ 1/16`), or `C0-blind` §6's two-branch factor-decoding star verifier ($2 \le k \le \lfloor N/2 \rfloor$). |
| **$N$-bit candidate padding instead of $N + 1$ bits** | Maximum $N$-bit unsigned integer is $2^N - 1$, omitting top candidate $b = 2^N = 10^N_2$. | Fixed width $N + 1$ bits with explicit range filter $2 \le \mathrm{val}(w) \le 2^N$. |
| **Linear precision $p = N + 5$ (or $2N + 5$) at $N = 16$** | $\delta = 1 / (2 b^{15})$ satisfies $\delta \le 2^{-p}$ yet shifts $i = 15$ by exact half-turn $b^{15}\delta = 1/2 \gg 1/32$. | Quadratic precision $p(N) = N(N - 1) + 5$ ($245$ bits for $2^{16}$; $485$ bits for $2^{32}$). |
| **Linear base cap $b \le 2^N$ at tolerance $\epsilon_{\mathrm{hi}} = 3/4$** | $I(3/4) \ge 2(3/4)^2 = 9/8 > \ln 2$, so under the natural lower law $2^N$ has no $> 3/4$ hits eventually (finitely, $x = 985/1393$ at $N = 5$ has zero $> 11/16$ hits in $[2, 32]$). | Raise cap to **$b \le 2^{2N}$** (or $2^{3N}$), since $I(3/4) \le D_{\mathrm{KL}}(19/20 \Vert 1/5) = \tfrac{1}{20}\ln(19^{19}/2^{42}) < 2\ln 2$ ($19^{19} < 2^{82}$). |
| **Halving forward §4 cutoff from $4j$ to $2j$** | On `dense(1) = (3, 5, 7, 9, 11, 13)` at $j = 7$, misses active pair $(16, 9)$ and outputs $10 = \pi(16)$ (non-injective). | Retain full forward cutoff $V = 4j$ (`u <= j`). |
| **Unchecked dummy witness on claimed empty unary horizons** | Accepting $w = \varepsilon$ on $1^N$ without verifying emptiness lets a trivial $\mathrm{FP}$ machine output $\varepsilon$ everywhere. | Syntactically disjoint $\mathrm{TFNP}$ fallback ($w = \varepsilon$ allowed **only** off $\{1^N : N \ge N_0\}$). |

---

## 4. Reusable Lean 4.36 Interface Specification (for Package I)

The specification below is designed for a standalone Wave 2/3 formalization module `NormalityChecker/Phase97TwoGapSearch.lean` in unit `NormalityLogSeries`, importing only `NormalityChecker.Phase96DescriptionCost` (zero edits to existing modules during parallel work). It cleanly separates **finite mathematical and algorithmic correctness** (kernel-verifiable in Lean 4) from multitape Turing polynomial runtime and complexity-class separations (which remain paper proofs).

### 4.1 Part A — Two-Gap Circular Perturbation, Dyadic Threshold $3/8$, and Rank Consequence

~~~lean
module

public import NormalityChecker.Phase96DescriptionCost

@[expose] public section
set_option autoImplicit false

open Filter Finset
open scoped Topology
open NormalityChecker NormalityChecker.Phase93Range NormalityChecker.Phase95Order
open NormalityChecker.Phase96Cost

namespace NormalityChecker.Phase97Complexity

/-- Circular distance on `ℝ / ℤ`: `min (Int.fract (u - v)) (1 - Int.fract (u - v))`,
satisfying `circleDist u v = circleDist v u`, `circleDist (Int.fract y) (Int.fract z) ≤ |y - z|`
for all `y z : ℝ`, and `circleDist u v = min |u - v| (1 - |u - v|)` on `[0, 1)`. -/
noncomputable def circleDist (u v : ℝ) : ℝ :=
  min (Int.fract (u - v)) (1 - Int.fract (u - v))

/-- General circular-perturbation bound for extreme discrepancy (`Lemma 2.2(1)`, `1 ≤ N`):
pointwise circular movement `≤ δ` (`0 ≤ δ`) shifts `seqDiscrepancy` by at most `2 * δ` via
`Phase93RangeCore.seqDiscrepancy_eq_sSup_arcExcess` (note that at `N = 0`, both empty frequencies
vanish identically so `seqDiscrepancy u 0 = seqDiscrepancy v 0` holds trivially without
`seqDiscrepancy_eq_sSup_arcExcess`). -/
theorem abs_seqDiscrepancy_sub_le_two_mul_of_circleDist
    {u v : ℕ → ℝ} {N : ℕ} {δ : ℝ} (hN : 1 ≤ N) (hδ : 0 ≤ δ)
    (hu : ∀ i < N, u i ∈ Set.Ico (0 : ℝ) 1)
    (hv : ∀ i < N, v i ∈ Set.Ico (0 : ℝ) 1)
    (hdist : ∀ i < N, circleDist (u i) (v i) ≤ δ) :
    |seqDiscrepancy u N - seqDiscrepancy v N| ≤ 2 * δ

/-- C2 quadratic precision schedule `p(N) = N * (N - 1) + 5` for bases `b ≤ 2 ^ N`. -/
def twoGapPrecision (N : ℕ) : ℕ :=
  N * (N - 1) + 5

/-- Per-observation real and circular movement bound `≤ 1 / 32` across all `0 ≤ i < N`
(including `i = 0`, `Lemma 2.1`). -/
theorem twoGap_sample_error_and_circleDist_le
    {N b i : ℕ} {x xHat : ℝ} (hi : i < N) (hb : b ≤ 2 ^ N)
    (hx : |x - xHat| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N) :
    |(b : ℝ) ^ i * x - (b : ℝ) ^ i * xHat| ≤ 1 / 32 ∧
    circleDist (shift b x i) (shift b xHat i) ≤ 1 / 32

/-- Real-valued C2 surrogate acceptance predicate at strict rational threshold `3 / 8`. -/
def AcceptsTwoGap (N b : ℕ) (xHat : ℝ) : Prop :=
  2 ≤ b ∧ b ≤ 2 ^ N ∧ (3 / 8 : ℝ) < radixDiscrepancy b xHat N

/-- Structural helper computing `(max_{k} ((k + 1) * M - N * v_k), max_{k} (N * v_k - k * M))`
on a sorted numerator list `sorted : List ℤ` at 0-based index `idx`. -/
def oscNumeratorsAux (N : ℕ) (M : ℤ) : ℕ → List ℤ → ℤ × ℤ
  | _, [] => (0, 0)
  | idx, v :: tl =>
      let (hiRest, loRest) := oscNumeratorsAux N M (idx + 1) tl
      let hiCur : ℤ := ((idx + 1 : ℕ) : ℤ) * M - (N : ℤ) * v
      let loCur : ℤ := (N : ℤ) * v - (idx : ℤ) * M
      (max hiCur hiRest, max loCur loRest)

/-- Executable cleared-denominator integer verifier for `xHat = (A : ℝ) / 2 ^ twoGapPrecision N`:
tests `1 ≤ N`, `2 ≤ b ≤ 2 ^ N`, and `3 * N * 2^p < 8 * (hiMax + loMax)`. -/
def execTwoGapAccept (N b : ℕ) (A : ℤ) : Bool :=
  if N = 0 ∨ b < 2 ∨ 2 ^ N < b then false
  else
    let p := twoGapPrecision N
    let M : ℤ := (2 : ℤ) ^ p
    let samples : List ℤ := (List.range N).map (fun i => (((b : ℤ) ^ i) * A) % M)
    let sorted : List ℤ := samples.mergeSort (· ≤ ·)
    let (hiMax, loMax) := oscNumeratorsAux N M 0 sorted
    decide (3 * (N : ℤ) * M < 8 * (hiMax + loMax))

/-- **C2 Two-Gap Perturbation & Threshold Separation Master Theorem (`Lemma 2.2(3)`):**
For every `1 ≤ N` and `|x - xHat| ≤ (1 / 2) ^ twoGapPrecision N`:
1. `b ≤ 2 ^ N → |radixDiscrepancy b x N - radixDiscrepancy b xHat N| ≤ 1 / 16`;
2. **Completeness:** `2 ≤ b ≤ 2 ^ N` and `1 / 2 < radixDiscrepancy b x N` imply
   `7 / 16 < radixDiscrepancy b xHat N` and `AcceptsTwoGap N b xHat`;
3. **Soundness:** `AcceptsTwoGap N b xHat` implies `5 / 16 < radixDiscrepancy b x N` and
   `1 / 4 < radixDiscrepancy b x N`;
4. **Executable equivalence:** when `xHat = (A : ℝ) / (2 : ℝ) ^ twoGapPrecision N`,
   `execTwoGapAccept N b A = true ↔ AcceptsTwoGap N b xHat`. -/
theorem twoGap_perturbation_and_separation
    {N b : ℕ} {x xHat : ℝ} (hN : 1 ≤ N)
    (hx : |x - xHat| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N) :
    (b ≤ 2 ^ N → |radixDiscrepancy b x N - radixDiscrepancy b xHat N| ≤ 1 / 16) ∧
    (2 ≤ b → b ≤ 2 ^ N → (1 / 2 : ℝ) < radixDiscrepancy b x N →
      (7 / 16 : ℝ) < radixDiscrepancy b xHat N ∧ AcceptsTwoGap N b xHat) ∧
    (AcceptsTwoGap N b xHat →
      (5 / 16 : ℝ) < radixDiscrepancy b x N ∧ (1 / 4 : ℝ) < radixDiscrepancy b x N) ∧
    (∀ A : ℤ, xHat = (A : ℝ) / (2 : ℝ) ^ twoGapPrecision N →
      (execTwoGapAccept N b A = true ↔ AcceptsTwoGap N b xHat))

/-- Monotone inactive tail padding of a finite 0-based sparse request list `init : List (ℕ × ℕ)`
(`R = init.length`, last slot `S = 0` when `init = []` and `(init.getLast _).1` otherwise) into a
1-based total stream `ℕ → ℕ × ℕ` using `(S + 4 * (u - R), 1)` for `u > R`, preserving evenness,
strict slot monotonicity, `4 * u ≤ slot`, target positivity, and inactivity (`2 * 1 ≤ slot`). -/
def padFiniteRequests (init : List (ℕ × ℕ)) (u : ℕ) : ℕ × ℕ :=
  if h : 1 ≤ u ∧ u ≤ init.length then
    init[u - 1]'(by omega)
  else
    let lastSlot : ℕ := match init.getLast? with | none => 0 | some p => p.1
    (lastSlot + 4 * (u - init.length), 1)

theorem isSparseRequestStream_padFiniteRequests (init : List (ℕ × ℕ))
    (heven : ∀ p ∈ init, p.1 % 2 = 0)
    (hsparse : ∀ idx (h : idx < init.length), 4 * (idx + 1) ≤ (init[idx]'h).1)
    (hmono : init.Pairwise (fun p q => p.1 < q.1))
    (hpos : ∀ p ∈ init, 1 ≤ p.2) :
    IsSparseRequestStream (padFiniteRequests init)

/-- **Rank consequence of an accepted C2 request (`Theorem 2.4` finite core):**
if request `u ≥ 1` of `IsSparseRequestStream reqs` emits `b = (reqs u).2 + 1` passing
`AcceptsTwoGap N b xHat` with `|x - xHat| ≤ (1 / 2) ^ twoGapPrecision N` (`1 ≤ N`), then
`extremeTrialIndex (streamLocalPerm reqs hreqs) x N (1 / 4) ≤ ((reqs u).1 : ℕ∞)`. -/
theorem extremeTrialIndex_streamLocalPerm_le_of_acceptsTwoGap
    {reqs : ℕ → ℕ × ℕ} (hreqs : IsSparseRequestStream reqs)
    {N u : ℕ} {x xHat : ℝ} (hN : 1 ≤ N) (hu : 1 ≤ u)
    (hx : |x - xHat| ≤ (1 / 2 : ℝ) ^ twoGapPrecision N)
    (hacc : AcceptsTwoGap N ((reqs u).2 + 1) xHat) :
    extremeTrialIndex (streamLocalPerm reqs hreqs) x N (1 / 4) ≤ ((reqs u).1 : ℕ∞)
~~~

### 4.2 Part B — Finite Prefix-Completion Search from a Decision Oracle (`N + 2` Queries)

~~~lean
/-- Fixed-width MSB-first left-zero padding of `b : ℕ` to `width` bits (`Phase96Cost.natToBits`). -/
def padBits (width b : ℕ) : Program :=
  List.replicate (width - (natToBits b).length) false ++ natToBits b

/-- Strict `(N + 1)`-bit candidate decoder returning `some b` iff `w.length = N + 1` and
`2 ≤ bitsToNat w ≤ 2 ^ N` (`none` on wrong width or `b ∈ {0, 1}` or `b > 2 ^ N`). -/
def decodePaddedBase (N : ℕ) (w : Program) : Option ℕ :=
  if w.length = N + 1 then
    let b := bitsToNat w
    if 2 ≤ b ∧ b ≤ 2 ^ N then some b else none
  else none

/-- Exact fixed-width `(N + 1)`-bit codec bijection onto `[2, 2 ^ N]`. -/
theorem padBits_decodePaddedBase_bijection {N : ℕ} (hN : 1 ≤ N) :
    (∀ b : ℕ, 2 ≤ b → b ≤ 2 ^ N →
      (padBits (N + 1) b).length = N + 1 ∧
      decodePaddedBase N (padBits (N + 1) b) = some b) ∧
    (∀ w : Program, ∀ b : ℕ, decodePaddedBase N w = some b →
      w.length = N + 1 ∧ 2 ≤ b ∧ b ≤ 2 ^ N ∧ padBits (N + 1) b = w)

/-- Lifts a base predicate `basePred : ℕ → Bool` to `(N + 1)`-bit words (`false` off `[2, 2 ^ N]`). -/
def acceptsPaddedWord (N : ℕ) (basePred : ℕ → Bool) (w : Program) : Bool :=
  match decodePaddedBase N w with
  | some b => basePred b
  | none => false

/-- Mathematical prefix-completion decision predicate for `(N, basePred)` on prefix `z`:
`true` iff `z.length ≤ N + 1` and some suffix `s` of length `N + 1 - z.length` passes. -/
def prefixCompletionDecider (N : ℕ) (basePred : ℕ → Bool) (z : Program) : Bool :=
  decide (z.length ≤ N + 1 ∧
    ∃ s ∈ programsOfLen (N + 1 - z.length),
      acceptsPaddedWord N basePred (z ++ s) = true)

/-- Adaptive bit-by-bit prefix extender preferring `false` (`0`) over `true` (`1`), making
`rem` queries to `oracle` and recording the exact transcript of queried prefixes. -/
def extendPrefixWithLog (oracle : Program → Bool) :
    ℕ → Program → List Program → Program × List Program
  | 0, z, log => (z, log)
  | rem + 1, z, log =>
      let z0 := z ++ [false]
      let zNext := if oracle z0 then z0 else z ++ [true]
      extendPrefixWithLog oracle rem zNext (log ++ [z0])

/-- Complete horizon-`N` prefix-completion search from `oracle : Program → Bool`:
queries `oracle []` first (`1` query, returning `(none, [[]])` on the no-hit branch), then makes
`N + 1` extension queries (`N + 2` total) and decodes via `decodePaddedBase N`. -/
def prefixSearchFromOracle (N : ℕ) (oracle : Program → Bool) :
    Option ℕ × List Program :=
  if oracle [] then
    let (w, log) := extendPrefixWithLog oracle (N + 1) [] [[]]
    (decodePaddedBase N w, log)
  else
    (none, [[]])

/-- Unconditional query-count (`1` on no-hit, `N + 2` on hit, always `≤ N + 2`) and query-width
(`≤ N + 1`) bounds for any `oracle`. -/
theorem prefixSearchFromOracle_query_bounds (N : ℕ) (oracle : Program → Bool) :
    let (_, log) := prefixSearchFromOracle N oracle
    log.length = (if oracle [] then N + 2 else 1) ∧
    log.length ≤ N + 2 ∧
    ∀ z ∈ log, z.length ≤ N + 1

/-- **Prefix-Completion Search Soundness, No-Hit & Least-Winner Theorem:**
Whenever `1 ≤ N` and `oracle z = prefixCompletionDecider N basePred z` for all `z.length ≤ N + 1`:
1. **No-hit branch:** `(prefixSearchFromOracle N oracle).1 = none` iff
   `∀ b ∈ Icc 2 (2 ^ N), basePred b = false` (using `1` query);
2. **Hit branch & numerical minimality:** `(prefixSearchFromOracle N oracle).1 = some bStar` iff
   `2 ≤ bStar ∧ bStar ≤ 2 ^ N ∧ basePred bStar = true ∧ ∀ b, 2 ≤ b → b < bStar → basePred b = false`
   (using `N + 2` queries). -/
theorem prefixSearchFromOracle_spec_and_least_winner
    {N : ℕ} (hN : 1 ≤ N) (basePred : ℕ → Bool) (oracle : Program → Bool)
    (horacle : ∀ z : Program, z.length ≤ N + 1 → oracle z = prefixCompletionDecider N basePred z) :
    ((prefixSearchFromOracle N oracle).1 = none ↔
      ∀ b ∈ Icc 2 (2 ^ N), basePred b = false) ∧
    (∀ bStar : ℕ, (prefixSearchFromOracle N oracle).1 = some bStar ↔
      2 ≤ bStar ∧ bStar ≤ 2 ^ N ∧ basePred bStar = true ∧
      ∀ b : ℕ, 2 ≤ b → b < bStar → basePred b = false)

/-- Total language decider on self-delimiting binary tuples `1^N 0 z` (`Phase96Cost.stripUnaryOnes`),
rejecting all malformed bitstrings (`[]`, `1^N`, `0...`, or `z.length > N + 1`). -/
def decideTwoGapTuple (approxNum : ℕ → ℤ) (u : Program) : Bool :=
  match stripUnaryOnes u with
  | none => false
  | some (N, z) =>
      if N = 0 ∨ N + 1 < z.length then false
      else prefixCompletionDecider N (fun b => execTwoGapAccept N b (approxNum N)) z

end NormalityChecker.Phase97Complexity
~~~

---

## 5. Exact Zero-Float Finite Certificate (`verify.py`)

[`verify.py`](verify.py) certifies all finite constants, rounding boundaries, wrap examples, prefix-search traces, compiler window cutoffs, and entropy inequalities using exact Python integers and `fractions.Fraction` only (`0` `float`/`complex` literals or calls, `0` `/` or `/=` operators, `0` `assert` statements, explicit `ValueError` rejections throughout):

1. **Two-gap precision & perturbation (`456` `(N, b, x, x_hat)` checks across $N = 1 \dots 5$ and $2 \le b \le 2^N$, zero skips):** Explicitly requires $|\hat{x} - x| \le 2^{-p(N)}$ on both floor and successor dyadic numerators, verifies sharp $1/32$ sample movement ceiling (including $i = 0$ at $N = 1, p = 5$), checks exact equivalence between the cleared-denominator integer verifier `exec_twogap_accept_int`, rational sorted oscillation, and brute-force four-regime interval supremum across **all `456` pairs** (`912` configurations), and verifies $|\widehat{D}_N - D_N| \le 1/16$, completeness on all `296` true $> 1/2$ hits ($\implies \widehat{D}_N > 7/16 > 3/8$), and soundness on all `398` accepted candidates ($\implies D_N > 5/16 > 1/4$).
2. **Marginal rounding, wrap-around-zero, and star vs. extreme separation:** Verifies single-ULP $\pm 2^{-p(8)}$ transitions across exact tie value $3/8$ (`3/8 - 2^(-61)` rejected, `3/8` rejected, `3/8 + 2^(-61)` accepted) plus executable strictness rejection on the exact $3/8$-tie radix orbit $(N = 4, b = 2, x = 3/8)$, exact $1/16$ extreme shift across $0 \equiv 1$ (`21/32 -> 19/32`), matched-order $1/3 > 1/16$ star discrepancy jump across $0 \equiv 1$ at $N = 3$ on $(1/3, 1/3, 63/64) \mapsto (1/3, 1/3, 1/64)$ (`D_3*`: `1/3 -> 2/3`; `D_3`: `2/3 -> 131/192`, diff `1/64`), and the exact base-$7$ arithmetic orbit at $x = 3/8, N = 4$ where $D_4^\star = 3/8 < 1/2$ while $D_4 = 3/4 > 1/2$.
3. **Phase 95 & Phase 97 precision regressions ($N = 16$):** Certifies half-turn failures (`1/2`) under linear precisions $2N + 5 = 37$ ($b = 2^{32}$) and $N + 5 = 21$ ($b = 2^{16}$), 1-bit loss rejections at $484$ and $244$ bits, and sharp $1/32$ ceilings at $485$ and $245$ bits.
4. **Counted prefix-completion search & stateless compiler (`C1-m1` and boundary/duplicate table included):** Certifies bijective $(N + 1)$-bit padding onto $[2, 2^N]$ ($N = 1 \dots 6$); runs every prefix search through a live call-counting oracle wrapper on the $N + 2 = 7$-call arithmetic hit trace ($x = 3/31, N = 5 \mapsto b = 5 = \mathtt{000101}$, rejecting dead prefix `"0000"`), the $1$-call genuine arithmetic no-hit trace ($x = 985/1393, N = 5$ under parameterized threshold $11/16 \mapsto []$), and two synthetic oracle fixtures (top-endpoint $b = 2^4$ recovery in $6$ calls at $N = 4$, and default-interface empty oracle in $1$ call at $N = 6$); checks `7` malformed-tuple rejections, `256`-position bijection and deadline compliance (`pos(5) = 4 <= 80`) of the compiled permutation, the horizon-$1$ active-table fixture on targets `(9, 9, 6, 10)` yielding precisely `((4, 9), (16, 10))` (exercising active repeat suppression at slot `8` and exact half-slot boundary inactivity `2 * 6 == 12` at slot `12`), and `C1-m1`'s `dense(1) = (3, 5, 7, 9, 11, 13)` control (`order(7) = 11` under $4j$, colliding with `order(16) = 10` under $2j$).
5. **Exact rational KL & asymmetric witness bounds:** Certifies exact rational series brackets for $\tfrac{1}{2}\ln 3$ and $\ln 2$ (with exact remainder $\tfrac{9}{44 \cdot 3^{11}} = \tfrac{1}{44 \cdot 3^9}$), negative midpoint derivative $f'(1/4) = 2\ln 3 - 8/3 < 0$, asymmetric witness upper bound $1/2 \le I(1/2) \le f(1/3) = \tfrac{1}{6}\ln(5^5/2^7) < \tfrac{1}{2}\ln 3 < \ln 2$ ($5^5 = 3125 < 3456 = 27 \cdot 2^7$), rate bracket $a(1/2) \in (72/100, 79/100)$ ($36\ln 2 < 25$ and $5^{500} < 2^{1174}$), $I(1/4) \le \tfrac{1}{4}\ln(5/3) < \ln 2$, and $\ln 2 < 9/8 \le I(3/4) \le f(1/5) = \tfrac{1}{20}\ln(19^{19}/2^{42}) < 2\ln 2$ ($19^{19} < 2^{82}$, certifying why $\epsilon_{\mathrm{hi}} = 3/4$ fails on $2^N$ and already succeeds on $2^{2N}$ as well as $2^{3N}$).
6. **Thirteen deliberate negative controls:** Rejects `sample-movement`, `base-range`, `strict-threshold`, `star-cut-instability`, `half-turn`, `missing-top-base`, `malformed-tuple`, `query-budget`, `unlogged-oracle-call`, `duplicate-target`, `halfslot-boundary`, `window-cutoff`, and `cap-too-small` with exact `ValueError` checks.

To replay independently, run [`verify.py`](verify.py) (either in place or copied alone into fresh isolated scratch directories outside the repository; `--check` verifies the transcript digest in standalone copies and compares byte-for-byte against [`expected.txt`](expected.txt) whenever present or passed explicitly, `557` bytes LF, SHA-256 `71c6c77cfefcf508b1e0f05a46b65d9da8a933af858d6d4920eb587eea014e6b`):

~~~sh
python -I -B verify.py --check
python -I -B -O verify.py --check
~~~
