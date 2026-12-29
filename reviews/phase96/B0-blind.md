# B0 · Time-bounded versus unrestricted plain description of failing bases (blind derivation)

**Evidence level: `Paper proof`.** Not formalized in Lean 4, not independently human peer-reviewed, and not yet cross-model reviewed (cross-model review is not independent human peer review). No finite computation certificate is claimed here, no literature priority claim is made, and **zero benchmark statuses (`BC-01`…`BC-50`, `BF`, `EOP`, `OB`) change**.

- **Base receipt verified:** `05d256be909cf3089cf84c827a5b905072cbd24a` (Phase 95 verification receipt).
- **Inputs used:** Only the Phase 95 and earlier repository record inside this worktree — specifically [Phase 95 Index (`GF-684`)](../../notes/phase95/Index/README.md), [Phase 95 Order (`GF-685`)](../../notes/phase95/Order/README.md), [Phase 95 Effective Order (`GF-686`)](../../notes/phase95/Order/Effective/README.md), [Phase 95 Fluctuations (`GF-690`)](../../notes/phase95/Fluctuations/README.md), [Phase 94 Fourier Lower (`GF-674`)](../../notes/phase94/Fourier/Lower/README.md), [Phase 94 Fourier Upper (`GF-674`)](../../notes/phase94/Fourier/Upper/README.md), [Phase 93 Effective Selection (`GF-664`)](../../notes/phase93/Effective/Selection.md), and [Phase 95 B0 blind derivation](../../reviews/phase95/B0-order-blind.md) — together with classical computability and Kolmogorov complexity conventions (Kleene 1936; Kolmogorov 1965; Hennie–Stearns 1966).

---

## 0. Headline Verdict and Summary Table

**Headline verdict.** In the conditional plain description problem with sample length $N$ given as auxiliary input, metric typicality and effective witnesses split sharply once time limits are removed, and reunite once any predetermined uniformly total computable family of clocks is imposed:

1. **Metric baseline (no computable point qualifies):** On a single full-measure Borel set (for Lebesgue measure and separately for every universal $\sqrt{\log H}$ Fourier-decay measure of `GF-674`/`GF-684`), **both** unrestricted plain description length $C_{\mathsf{T},x}(N,\varepsilon)$ and output-sufficient time-bounded plain description length $C_{\mathsf{T},x}^t(N,\varepsilon)$ grow linearly at the exact entropy rate $(I(\varepsilon)/\ln 2)\,N$ across all four tests $\mathsf{T}\in\{\mathrm{S},\mathrm{E},\mathrm{PS},\mathrm{PE}\}$ and all $\varepsilon\in(0,1)$.
2. **Unrestricted collapse on every computable real:** Because $N$ is available on the auxiliary input tape, **every** computable real $x$ (rational or irrational, normal or not) admits a **single constant-size program** $p_x$ (independent of $N$ and $\varepsilon$) and a total computable clock $t_x$ such that $C_{\mathsf{T},x}(N,\varepsilon)\le C_{\mathsf{T},x}^{t_x}(N,\varepsilon)\le |p_x|=O_x(1)$ for all $\varepsilon\in(0,1)$ and all $N\ge\lfloor 1/(1-\varepsilon)\rfloor+2$. Unlike the $N$-independent permutation index $\log_2 J_{\mathcal{L},x}(N,\varepsilon)$ (which must diverge on every absolutely normal $x$), conditional plain complexity stays bounded by $O_x(1)$. Consequently, no computable real avoids all total computable clocks.
3. **`GF-686` separation (bounded unrestricted cost vs. full linear clocked cost):** `GF-686` supports the strongest admissible effective quantifier order. Given any uniformly total computable array of clocks $\mathcal{T}=(t_e)_{e\ge 1}$ (and simultaneously **all primitive-recursive clocks**) and any nonempty open rational interval $(a,b)$, one oracle-free computable transcendental witness $x\in(a,b)$ satisfies $C_{\mathsf{T},x}(N,\varepsilon)=O_x(1)$ without a clock, while obeying the unconditional lower rate $\liminf_{N\to\infty} C_{\mathsf{T},x}^t(N,\varepsilon)/N\ge I(\varepsilon)/\ln 2$ under **every** clock $t\in\{t_e\}\cup\mathrm{PrimRec}$ (with computable individual onsets and no uniform onset across clocks), attaining the exact limit $(I(\varepsilon)/\ln 2)\,N$ whenever $t(N)$ suffices to write an $(I(\varepsilon)/\ln 2+\eta)N$-bit literal integer and collapsing to $+\infty$ when $t(N)<(I(\varepsilon)/\ln 2-\eta)N$.
4. **Lossless simulation-to-order reduction:** Flattening $(N,p)\mapsto U^{[t(N)]}(p,N)$ by symmetric Cantor quadratic pairing squares the trial rank to $\Theta(2^{2|p|})$ and loses a factor of $2$ in the exponent, while deleting timeouts and duplicates breaks totality on bounded-range clocks. Ordering pairs by dyadic-log shells $s(m,p)=|p|+2\lfloor\log_2 m\rfloor$ yields rank $j(N,p)<4N^2 2^{|p|}$, and interleaving odd filler slots with `GF-686` least-unused prefix repair produces a total surjective permutation (primitive recursive whenever $t$ is) with $J\le 2j(N,p)<8N^2 2^{|p|}$, losing zero exponential factor (at most $2\log_2 N+3$ additive bits).
5. **Cheap-witness counterexamples and the evaluation-vs.-deduplication barrier:** An even-multiple resonant branch $b=2q$ combined with a shifted van der Corput tent upgrades `GF-667` from extreme discrepancy to **all four tests** ($\mathrm{S},\mathrm{E},\mathrm{PS},\mathrm{PE}$): every primitive-recursive real collapses to $C_{\mathsf{T},x}^{t_x^{\mathrm{PR}}}(N,\varepsilon)=O_x(1)$ under a primitive-recursive clock, including an explicit primitive-recursive transcendental witness $x_{\mathrm{PR}}$ that satisfies the full natural-order law $\lim_{N\to\infty} N^{-1}\ln F_{\mathsf{T},x_{\mathrm{PR}}}(N,\varepsilon)=I(\varepsilon)$. Finally, while $O(\log N)$-bit $\mathrm{poly}(N)$-clocked programs convert into binary $\mathrm{poly}(\log j)$-time permutations with $\mathrm{poly}(\log b)$-time inverses via a sparse jump-scheduler, converting linear-length ($\alpha N$-bit) $\mathrm{poly}(N)$-clocked candidate streams into an injective order faces an unconditional $\Omega(R^{1/(d(d+1))})=2^{\Omega(n)}$ black-box query lower bound (specifically $\Omega(\sqrt{R})=2^{\Omega(n/2)}$ for linear delay $M(i)=Ci$) even with arbitrary future lookahead.

| Regime / Quantifier Setting | Unrestricted $C_{\mathsf{T},x}(N,\varepsilon)$ | Clocked $C_{\mathsf{T},x}^t(N,\varepsilon)$ (output-sufficient $t$) | Sub-output clock $t(N)<(\frac{I(\varepsilon)}{\ln 2}-\eta)N$ |
| --- | --- | --- | --- |
| Metric a.e. $x$ (Lebesgue or `GF-674` Fourier decay), one full-measure set for all $t,\varepsilon,\mathsf{T}$ | $\sim (I(\varepsilon)/\ln 2)\,N$ (§2, Thm. 1) | $\sim (I(\varepsilon)/\ln 2)\,N$ (§2, Thm. 1) | $+\infty$ eventually (§1.4) |
| Any computable real $x$ first, then adversary chooses total computable $t_x$ | $O_x(1)$ uniformly in $\varepsilon$ for $N\ge\lfloor 1/(1-\varepsilon)\rfloor+2$ (§4, Thm. 4) | $O_x(1)$ under $t=t_x$ (§4, Thm. 4) | $+\infty$ eventually if $F_{\mathrm{PE},x}\ge e^{(I-\eta)N}$ (rational $x$ gives $O_x(1)$) |
| Uniformly total clock array $\mathcal{T}$ + all $t\in\mathrm{PrimRec}$ first, then `GF-686` transcendental $x$ | $O_x(1)$ (§3, Thm. 3) | $\sim (I(\varepsilon)/\ln 2)\,N$ for every $t\in\mathcal{T}\cup\mathrm{PrimRec}$ (§3, Thm. 3) | $+\infty$ eventually (§1.4, §3) |
| Any primitive-recursive real $x\in\mathbb{R}_{\mathrm{PR}}$ (even natural-order typical transcendental $x_{\mathrm{PR}}$) | $O_x(1)$ (§4, Thm. 5) | Collapses to $O_x(1)$ for some $t_x^{\mathrm{PR}}\in\mathrm{PrimRec}$ across **all four** tests (§4, Thm. 5) | $+\infty$ eventually if natural-order typical |
| Any polynomial-time real $x\in\mathbb{R}_{\mathrm{P}}$ | $O_x(1)$ (§4, Prop. 6) | Fails full law across elementary clocks ($t=2^{3N}$ at $\varepsilon=1/4$ or $t=\lfloor 1.5N\rfloor$ at $\varepsilon=1/2$); $t(N)=N^k$ remains **Open** (§4, Prop. 6; §5) | $+\infty$ eventually if natural-order typical |

---

## 1. Exact Machine Model and Complexity Definitions

### 1.1 Discrepancy failure sets and test ordering

Identify the circle with $[0,1)$. Fix $x\in\mathbb{R}$, integer sample length $N\ge 1$, and real tolerance $\varepsilon\in(0,1)$. At an integer base $b\ge 2$, form the $N$ orbit observations $y_i=\{b^i x\}\in[0,1)$ for $0\le i<N$ (with $\{m\}=0$ for $m\in\mathbb{Z}$, so radix endpoints use terminating expansions and $y_0=\{x\}$ is shared across all bases). For $0\le u\le v\le 1$, set

~~~math
E_N([u,v)) = \frac{1}{N}\#\{0\le i<N : u\le y_i<v\} - (v-u),
~~~

and define extreme and star discrepancy by

~~~math
D_N(x;b) = \sup_{0\le u\le v\le 1} |E_N([u,v))|, \qquad D_N^\star(x;b) = \sup_{0\le v\le 1} |E_N([0,v))|.
~~~

Following Phase 95 (`GF-684`–`GF-686`), **equality passes** and failure is strict ($>\varepsilon$). Define the four failing base sets in $\mathbb{Z}_{\ge 2}=\{2,3,4,\dots\}$:

- **Instantaneous star ($\mathrm{S}$):** $\mathcal{F}_{\mathrm{S},x}(N,\varepsilon)=\{b\in\mathbb{Z}_{\ge 2} : D_N^\star(x;b)>\varepsilon\}$.
- **Instantaneous extreme ($\mathrm{E}$):** $\mathcal{F}_{\mathrm{E},x}(N,\varepsilon)=\{b\in\mathbb{Z}_{\ge 2} : D_N(x;b)>\varepsilon\}$.
- **Persistent star ($\mathrm{PS}$):** $\mathcal{F}_{\mathrm{PS},x}(N,\varepsilon)=\{b\in\mathbb{Z}_{\ge 2} : \exists M\ge N,\ D_M^\star(x;b)>\varepsilon\}$.
- **Persistent extreme ($\mathrm{PE}$):** $\mathcal{F}_{\mathrm{PE},x}(N,\varepsilon)=\{b\in\mathbb{Z}_{\ge 2} : \exists M\ge N,\ D_M(x;b)>\varepsilon\}$.

Write $F_{\mathsf{T},x}(N,\varepsilon)=\min\mathcal{F}_{\mathsf{T},x}(N,\varepsilon)$ (with $\min\varnothing=+\infty$) for the numerically least failing base, and $J_{\mathcal{L},x}^{\mathsf{T}}(N,\varepsilon)=\min\{j\ge 1 : b_j\in\mathcal{F}_{\mathsf{T},x}(N,\varepsilon)\}$ for the first failing trial index in an injective base list $\mathcal{L}=(b_j)_{j\ge 1}$. Because $D_N^\star\le D_N$, the failing sets obey

~~~math
\mathcal{F}_{\mathrm{S},x}(N,\varepsilon) \subseteq \mathcal{F}_{\mathrm{E},x}(N,\varepsilon) \subseteq \mathcal{F}_{\mathrm{PE},x}(N,\varepsilon), \qquad \mathcal{F}_{\mathrm{S},x}(N,\varepsilon) \subseteq \mathcal{F}_{\mathrm{PS},x}(N,\varepsilon) \subseteq \mathcal{F}_{\mathrm{PE},x}(N,\varepsilon),
~~~

and shrink weakly as $\varepsilon$ increases. Let natural logarithms define the Bernoulli relative-entropy rate

~~~math
D_{\mathrm{KL}}(q\Vert p) = q\ln\frac{q}{p} + (1-q)\ln\frac{1-q}{1-p}, \qquad I(\varepsilon) = \inf_{0<p<1-\varepsilon} D_{\mathrm{KL}}(p+\varepsilon\Vert p),
~~~

which satisfies $2\varepsilon^2\le I(\varepsilon)<\infty$ and is strictly increasing, convex, and continuous on $(0,1)$, and computable at rational arguments (`GF-663`, `GF-664`).

### 1.2 Plain universal bit machine, output encoding, and step accounting

Let $\{0,1\}^*$ be the set of all finite binary strings (plain programs, **not** restricted to a prefix-free domain), with bit length $|p|\in\mathbb{Z}_{\ge 0}$; there are $2^\ell$ plain programs of length $\ell$ and $2^m-1$ of length $<m$. For each integer $m\ge 1$, write $\mathrm{bin}(m)\in\{0,1\}^+$ for its canonical MSB-first binary expansion without leading zeros, of bit length

~~~math
\ell_2(m) = \lfloor\log_2 m\rfloor + 1.
~~~

We use deterministic multi-tape Turing machines over tape alphabet $\{0,1,\sqcup\}$ matching the accounting of `GF-686` ([Order/Effective §7](../../notes/phase95/Order/Effective/README.md)):

1. **Tapes:** Read-only program tape 1 initialized to $p\in\{0,1\}^*$ between endmarkers; read-only auxiliary input tape 2 initialized to $\mathrm{bin}(N)$ between endmarkers; fixed finitely many blank read/write binary work tapes; and a write-only binary output tape whose head writes at most **one bit per machine step** (advancing one cell right on each write). All internal work, target approximations, candidate rejections, and output writing are charged step for step, with no oracle, advice table, or compressed output instruction.
2. **Decoding and invalid/nonhalting runs:** Given a halting configuration with output string $w\in\{0,1\}^*$, define $\mathrm{dec}(w)=m$ if $w=\mathrm{bin}(m)$ for some integer $m\ge 2$ (that is, $w$ starts with `1` and $|w|\ge 2$), and $\mathrm{dec}(w)=0$ otherwise (empty string, `0`, `1`, or any string with a leading `0`). For any machine $M$ and step bound $T\in\mathbb{Z}_{\ge 0}$, define the bounded-step evaluator $\mathrm{Out}_M^{[T]}(p,N)$ to equal $\mathrm{dec}(w)$ whenever $M(p,\mathrm{bin}(N))$ enters a halting state within $T$ steps with output $w$, and to equal $0$ otherwise (nonhalting by step $T$, or halting with invalid output $<2$). Similarly, define the unrestricted evaluator

~~~math
\mathrm{Out}_M(p,N) = \lim_{T\to\infty} \mathrm{Out}_M^{[T]}(p,N),
~~~

   which equals $\mathrm{dec}(w)$ if $M(p,\mathrm{bin}(N))$ eventually halts with output $w$, and $0$ if $M(p,\mathrm{bin}(N))$ diverges or halts with $\mathrm{dec}(w)=0$. Because $0\notin\mathbb{Z}_{\ge 2}$, invalid and nonhalting runs never belong to $\mathcal{F}_{\mathsf{T},x}(N,\varepsilon)$.
3. **Reference time-efficient plain universal machine $U$:** Let $U_0$ be a fixed Hennie–Stearns two-work-tape universal simulator (Hennie–Stearns 1966) that simulates $T$ steps of any multi-tape binary machine $M$ (encoded by self-delimiting prefix $e_M$) on $(x,\mathrm{bin}(N))$ in at most $c_M T\log_2(T+2)+c_M$ steps. Define our reference plain universal machine $U$ by a 1-bit dispatch on program tape 1:
   - On $p=0\cdot w$ ($w\in\{0,1\}^*$, $|p|=|w|+1$): $U$ reads the leading `0` in step $1$, copies $w$ bit-for-bit to the output tape in $|w|$ steps (ignoring tape 2), and halts at step $|w|+1$. Thus for every integer $b\ge 2$, the literal program $p_b=0\cdot\mathrm{bin}(b)$ has $|p_b|=\ell_2(b)+1=\lfloor\log_2 b\rfloor+2$ and satisfies $\mathrm{Out}_U^{[\ell_2(b)+1]}(p_b,N)=b$.
   - On $p=1\cdot q$ ($q\in\{0,1\}^*$): $U$ runs $U_0(q,\mathrm{bin}(N))$ after $1$ dispatch step.

   Then $U$ is additively optimal among all plain multi-tape machines ($\forall M\ \exists c'_M:\ \mathrm{Out}_M(x,N)=\mathrm{Out}_U(1\cdot e_M\cdot x,N)$ with $|1\cdot e_M\cdot x|=|x|+c'_M$ and $O_M(T\log T)$ time overhead), while charging the exact physical bit length $\ell_2(b)+1$ for verbatim output. Whenever machine invariance under an arbitrary time-efficient plain universal simulator $U'$ (such as $U_0$ itself without a dedicated `0`-copy branch) matters at strictly linear clocks $t(N)=\Theta(N)$, we state both the $U$-threshold and the general $U'$ copy cost $T_{\mathrm{copy},U'}(L)=O_{U'}(L\log L)$ explicitly.

### 1.3 Unrestricted and time-bounded plain description lengths

**Definition 1.** Fix a universal machine $U$ as above, a real $x\in\mathbb{R}$, integer $N\ge 1$, real $\varepsilon\in(0,1)$, test $\mathsf{T}\in\{\mathrm{S},\mathrm{E},\mathrm{PS},\mathrm{PE}\}$, and a clock $t:\mathbb{Z}_{\ge 1}\to\mathbb{Z}_{\ge 0}$ (a function of $N$, measuring steps of $U(p,\mathrm{bin}(N))$). Define the **unrestricted** and **$t$-time-bounded** plain description lengths of a failing base by

~~~math
C_{\mathsf{T},x}(N,\varepsilon) = \inf\bigl\{ |p| : p\in\{0,1\}^*,\ \mathrm{Out}_U(p,N)\in\mathcal{F}_{\mathsf{T},x}(N,\varepsilon) \bigr\},
~~~

~~~math
C_{\mathsf{T},x}^t(N,\varepsilon) = \inf\bigl\{ |p| : p\in\{0,1\}^*,\ \mathrm{Out}_U^{[t(N)]}(p,N)\in\mathcal{F}_{\mathsf{T},x}(N,\varepsilon) \bigr\},
~~~

with $\inf\varnothing = +\infty$. (When $\mathsf{T}$ is clear or holds across all four tests, we write $C_x(N,\varepsilon)$ and $C_x^t(N,\varepsilon)$.)

### 1.4 Immediate structural inequalities and the output-cost floor

Because minimizing $|p|$ over a larger target set $\mathcal{F}_{\mathsf{T}}$ or a looser step budget yields a smaller or equal infimum, the following deterministic inequalities hold pointwise for every $x,N,\varepsilon$ and clocks $t_1\le t_2$ ($t_1(N)\le t_2(N)$):

1. **Test and clock monotonicity:**

~~~math
C_{\mathrm{PE},x}(N,\varepsilon) \le C_{\mathrm{E},x}(N,\varepsilon) \le C_{\mathrm{S},x}(N,\varepsilon), \qquad C_{\mathrm{PE},x}(N,\varepsilon) \le C_{\mathrm{PS},x}(N,\varepsilon) \le C_{\mathrm{S},x}(N,\varepsilon),
~~~

   the identical four-test ordering holds with superscript $t$, and

~~~math
C_{\mathsf{T},x}(N,\varepsilon) \le C_{\mathsf{T},x}^{t_2}(N,\varepsilon) \le C_{\mathsf{T},x}^{t_1}(N,\varepsilon).
~~~

   Likewise, $0<\varepsilon_1\le\varepsilon_2<1$ implies $C_{\mathsf{T},x}(N,\varepsilon_1)\le C_{\mathsf{T},x}(N,\varepsilon_2)$ and $C_{\mathsf{T},x}^t(N,\varepsilon_1)\le C_{\mathsf{T},x}^t(N,\varepsilon_2)$. Consequently, a **lower bound on $C_{\mathrm{PE},x}^t$** and an **upper bound on $C_{\mathrm{S},x}^t$** establish the common asymptotic rate for all four tests simultaneously.
2. **Short-length emptiness:** At $N=1$, $D_1(x;b)=D_1^\star(x;b)=\max(\{x\},1-\{x\})$ for every base $b\ge 2$; more generally, for irrational $x$, $\sup_{b\ge 2} D_N^\star(x;b)=U_N=\max(1-1/N,\{x\},1-\{x\})$ ([Phase 95 Order §B2](../../notes/phase95/Order/README.md)). Whenever $U_N\le\varepsilon$, $\mathcal{F}_{\mathrm{S},x}(N,\varepsilon)=\varnothing$ and even unrestricted $C_{\mathrm{S},x}(N,\varepsilon)=+\infty$. Conversely, $N>1/(1-\varepsilon)$ guarantees $\mathcal{F}_{\mathrm{S},x}(N,\varepsilon)\ne\varnothing$ for every irrational $x$ (and every rational $x$, using a denominator multiple).
3. **Physical output-length floor vs. literal-print ceiling:** Because at most one output bit is written per step, any base $b=\mathrm{Out}_{U'}^{[t(N)]}(p,N)\ge 2$ on any 1-bit-per-step machine $U'$ obeys $\ell_2(b)\le t(N)$, so $b<2^{t(N)}$. Therefore:
   - If $t(N) < \ell_2(F_{\mathsf{T},x}(N,\varepsilon))$, then no failing base can even be written within $t(N)$ steps, so **$C_{\mathsf{T},x;U'}^t(N,\varepsilon)=+\infty$** regardless of program length. In particular, if $\liminf_{N\to\infty} N^{-1}\ln F_{\mathrm{PE},x}(N,\varepsilon)\ge I(\varepsilon)$ and $\limsup_{N\to\infty} t(N)/N < I(\varepsilon)/\ln 2$ (which includes every clock polynomial in the auxiliary input length $\ell_2(N)=\Theta(\log N)$!), then $C_{\mathsf{T},x;U'}^t(N,\varepsilon)=+\infty$ for all sufficiently large $N$.
   - Conversely, whenever $F_{\mathsf{T},x}(N,\varepsilon)<\infty$ and $t(N)\ge \ell_2(F_{\mathsf{T},x}(N,\varepsilon))+1$ on our reference machine $U$, the literal program $p=0\cdot\mathrm{bin}(F_{\mathsf{T},x}(N,\varepsilon))$ witnesses

~~~math
C_{\mathsf{T},x}^t(N,\varepsilon) \le \lfloor\log_2 F_{\mathsf{T},x}(N,\varepsilon)\rfloor + 2. \tag{1}
~~~

     On a general Hennie–Stearns simulator $U'$ with literal-copy runtime $T_{\mathrm{copy},U'}(L)\le c_{U'} L\log_2(L+2)+c_{U'}$, the upper bound $C_{\mathsf{T},x;U'}^t(N,\varepsilon)\le\lfloor\log_2 F_{\mathsf{T},x}(N,\varepsilon)\rfloor+O_{U'}(1)$ holds whenever $t(N)\ge T_{\mathrm{copy},U'}(\ell_2(F_{\mathsf{T},x}(N,\varepsilon)))$ (in particular, whenever $t(N)/(N\log N)\to\infty$, such as $t(N)=N^2$).

---

## 2. Metric Baseline: Unrestricted and Clocked Rates Coincide Almost Everywhere

Before turning to computable witnesses, we check whether unrestricted plain complexity $C_{\mathsf{T},x}(N,\varepsilon)$ already drops below $(I(\varepsilon)/\ln 2)\,N$ on metric-typical points because $U(p,N)$ can depend on $N$ and run arbitrarily long. It does **not**: for any fixed $(N,m)$, the set of all halting outputs of programs shorter than $m$ is a fixed deterministic finite set of fewer than $2^m$ bases independent of $x$.

**Theorem 1 (Metric equivalence across unrestricted and all output-sufficient clocks).** Let $\mu$ be any Borel probability measure on $\mathbb{R}/\mathbb{Z}$ whose Fourier tail $T(H)=\sup_{|h|\ge H}|\widehat{\mu}(h)|$ satisfies

~~~math
\forall A>0\ \exists H_A\ge 1\ \forall H\ge H_A,\qquad T(H) \le \exp(-A\sqrt{\ln H}) \tag{2}
~~~

(including Lebesgue measure, where $T(H)=0$ for $H\ge 1$, and every polynomial Fourier-decay measure). There exists a single Borel set $\Omega_\mu\subseteq[0,1)$ with $\mu(\Omega_\mu)=1$ such that for **every** $x\in\Omega_\mu$, **every** real $\varepsilon\in(0,1)$, and **all four** tests $\mathsf{T}\in\{\mathrm{S},\mathrm{E},\mathrm{PS},\mathrm{PE}\}$:

1. **Unrestricted rate:** $\displaystyle \lim_{N\to\infty}\frac{C_{\mathsf{T},x}(N,\varepsilon)}{N} = \frac{I(\varepsilon)}{\ln 2}$.
2. **Simultaneous lower bound across all clocks:** For **every** function $t:\mathbb{Z}_{\ge 1}\to\mathbb{Z}_{\ge 0}$ (even uncomputable, with no countable restriction on $t$), $\displaystyle \liminf_{N\to\infty}\frac{C_{\mathsf{T},x}^t(N,\varepsilon)}{N} \ge \frac{I(\varepsilon)}{\ln 2}$.
3. **Sharp clocked dichotomy:** On the same set $\Omega_\mu$, if $\limsup_{N\to\infty} t(N)/N < I(\varepsilon)/\ln 2$ then $C_{\mathsf{T},x}^t(N,\varepsilon)=+\infty$ eventually; if $\liminf_{N\to\infty} t(N)/N > I(\varepsilon)/\ln 2$ on $U$ (or $t(N)/(N\ln N)\to\infty$ on any time-efficient plain universal machine $U'$), then $\displaystyle \lim_{N\to\infty}\frac{C_{\mathsf{T},x}^t(N,\varepsilon)}{N} = \frac{I(\varepsilon)}{\ln 2}$.

**Proof.** Fix rational $\varepsilon\in(0,1)$ and rational $0<\lambda_-<I(\varepsilon)<\lambda_+$. For each integer $N\ge 1$, put $m_N=\lfloor(\lambda_-/\ln 2)N\rfloor$ and define the deterministic finite base set

~~~math
\mathcal{B}_N = \bigl\{ \mathrm{Out}_U(p,N)\in\mathbb{Z}_{\ge 2} : p\in\{0,1\}^*,\ |p|<m_N \bigr\}.
~~~

Although $\mathcal{B}_N$ is not effectively computable as a closed finite list without a halting oracle, it is a single fixed subset of $\mathbb{Z}_{\ge 2}$ independent of $x$, of cardinality $|\mathcal{B}_N|\le 2^{m_N}-1 < e^{\lambda_- N}$. For each integer $n\ge 1$, form the cumulative union $\mathcal{U}_n = \bigcup_{N=1}^n \mathcal{B}_N$. Its cardinality satisfies

~~~math
|\mathcal{U}_n| \le \sum_{N=1}^n e^{\lambda_- N} \le \frac{e^{\lambda_-(n+1)}}{e^{\lambda_-}-1} = e^{(\lambda_- + o(1))n}.
~~~

Choose $\lambda_0\in(\lambda_-,I(\varepsilon))$. For all sufficiently large $n$, $|\mathcal{U}_n|\le M_n=\lceil e^{\lambda_0 n}\rceil$. Because each fixed $(b,n)$ gives a Borel set $\{x : D_n(x;b)>\varepsilon\}$, the finite union $E_n=\{x : \exists b\in\mathcal{U}_n,\ D_n(x;b)>\varepsilon\}$ is Borel. Exactly as in [Phase 95 Index §2 & §6](../../notes/phase95/Index/README.md), split $\mathcal{U}_n$ into bases $b\le M_n$ and at most $M_n$ bases $b>M_n$:
- By the `GF-674` subexponential lower theorem ([Phase 94 Fourier Lower, Theorem 2](../../notes/phase94/Fourier/Lower/README.md)), $\mu$-almost surely all bases $2\le b\le M_n$ pass $D_n(x;b)\le\varepsilon$ for all sufficiently large $n$.
- For the at most $M_n$ bases $b\in\mathcal{U}_n$ with $b>M_n$, applying the one-block majorant bound ([Index §2, (3)](../../notes/phase95/Index/README.md)) at length $n$ with intermediate rate $\rho\in(\lambda_0,I(d))$ and cut $s_n=\lfloor\delta n\rfloor$ ($0<\delta<\varepsilon-d$, $(1-\delta)\rho>\lambda_0$) bounds $\mu\{x : \exists b\in\mathcal{U}_n\cap(M_n,\infty),\ D_n(x;b)>\varepsilon\}$ by $g^2 M_n(e^{-\rho(n-s_n)} + C^n T(M_n^{s_n}))$. Since $\ln(M_n^{s_n})\ge(\delta\lambda_0/2)n^2$ eventually, choosing $A\sqrt{\delta\lambda_0/2}>\ln C+\lambda_0+1$ in (2) makes this probability summable over $n$.

By Borel–Cantelli, $\mu$-almost surely there exists $n_0(x)$ such that every $n\ge n_0(x)$ and every $b\in\mathcal{U}_n$ satisfy $D_n(x;b)\le\varepsilon$. For every $N\ge n_0(x)$ and every $n\ge N$, we have $\mathcal{B}_N\subseteq\mathcal{U}_n$, so no base in $\mathcal{B}_N$ fails $D_n(x;b)>\varepsilon$ at any $n\ge N$. Hence $\mathcal{B}_N\cap\mathcal{F}_{\mathrm{PE},x}(N,\varepsilon)=\varnothing$, proving $C_{\mathrm{PE},x}(N,\varepsilon)\ge m_N=\lfloor(\lambda_-/\ln 2)N\rfloor$ eventually.

On the upper side, by `GF-674` / `GF-684` in natural order, $\mu$-almost surely $F_{\mathrm{S},x}(N,\varepsilon)\le\lceil e^{\lambda_+ N}\rceil+1$ for all sufficiently large $N$. Let $\Omega_\mu$ be the countable intersection of these full-measure Borel sets over all triples $(\varepsilon,\lambda_-,\lambda_+)\in\mathbb{Q}^3$ with $0<\varepsilon<1$ and $0<\lambda_-<I(\varepsilon)<\lambda_+$, together with the full-measure natural-order law $\lim_{N\to\infty} N^{-1}\ln F_{\mathsf{T},x}(N,\varepsilon)=I(\varepsilon)$ across all real $\varepsilon\in(0,1)$ (`GF-684`). By continuity of $I$ and monotonicity of $C_{\mathsf{T},x}(N,\varepsilon)$ in $\varepsilon$, squeezing any real $\varepsilon\in(0,1)$ between rational tolerances gives $\liminf_{N\to\infty} C_{\mathrm{PE},x}(N,\varepsilon)/N\ge I(\varepsilon)/\ln 2$ on $\Omega_\mu$. Meanwhile (1) (without time restriction, or under any clock $t$ exceeding $\ell_2(F_{\mathrm{S},x}(N,\varepsilon))+1$) gives $\limsup_{N\to\infty} C_{\mathrm{S},x}^t(N,\varepsilon)/N\le I(\varepsilon)/\ln 2$ on $\Omega_\mu$. Because $C_{\mathrm{PE},x}\le C_{\mathsf{T},x}\le C_{\mathsf{T},x}^t$ holds deterministically for **every** function $t:\mathbb{Z}_{\ge 1}\to\mathbb{Z}_{\ge 0}$, assertions (1)–(3) hold simultaneously on $\Omega_\mu$. ∎

---

## 3. What `GF-686` Supports: Lossless Simulation-to-Order Conversion and Exact Clocked Laws

### 3.1 Converting bounded simulations of $U(p,N)$ into one injective base order without exponential loss

To deduce a lower bound on $C_{\mathsf{T},x}^t(N,\varepsilon)$ from `GF-686` ([Order/Effective](../../notes/phase95/Order/Effective/README.md)), we must map the **two-parameter** family of bounded simulations $(m,p)\mapsto \mathrm{Out}_U^{[t(m)]}(p,m)$ ($m\in\mathbb{Z}_{\ge 1}$, $p\in\{0,1\}^*$) into a **single $N$-independent injective sequence** $\mathcal{L}_t=(b_1,b_2,\dots)$ of valid bases $\ge 2$. Two natural attempts fail:

- **Trap 1 (Quadratic / Cantor pairing loses a factor of $2$ in the exponent):** Enumerating plain programs length-lexicographically gives $p$ of length $\ell=|p|$ an index $k(p)=2^\ell+\mathrm{val}(p)\in[2^\ell,2^{\ell+1}-1]$. Pairing $(N,k(p))$ via symmetric Cantor pairing $\langle N,k\rangle=(N+k)(N+k+1)/2+k$ places $(N,k(p))$ at trial index $j\approx k(p)^2/2\asymp 2^{2|p|-1}$. Applying $\ln J_{\mathcal{L},x}(N,\varepsilon)\ge(I(\varepsilon)-o(1))N$ then yields only $2|p|\ln 2\ge(I(\varepsilon)-o(1))N$, i.e. $|p|\ge \frac{I(\varepsilon)}{2\ln 2}N - o(N)$ — losing half the linear constant (an exponential squaring of the trial count).
- **Trap 2 (Skip/compaction repair destroys totality):** Filtering the raw stream $a_r=\mathrm{Out}_U^{[t(m_r)]}(p_r,m_r)$ by **deleting** timeouts ($a_r=0$) and duplicate bases ($a_r\in\{a_1,\dots,a_{r-1}\}$) breaks totality! For any bounded primitive-recursive clock such as $t(m)\equiv 10$ (or $t(m)\equiv 0$), at most $2^{10}$ distinct bases can ever be written, so searching for the $(2^{10}+1)$-st distinct valid output diverges forever. `GF-686` requires a **jointly total** computable array of candidate rows; non-totality invalidates the effective selection. Even on unbounded slow clocks such as $t(m)=\lfloor\log_2\log_2(m+4)\rfloor$, compaction shifts indices unpredictably and destroys primitive-recursive evaluation.

Both traps are eliminated simultaneously by **dyadic-log shell pairing** combined with **two-slot filler-and-request repair**:

**Lemma 2 (Lossless dyadic-log shell pairing and two-slot permutation repair).**
1. *Dyadic-log shell bijection $\pi_{\mathrm{pair}}$:* For $(m,p)\in\mathbb{Z}_{\ge 1}\times\{0,1\}^*$, set $r(m)=\lfloor\log_2 m\rfloor\in\mathbb{Z}_{\ge 0}$ (so $2^r\le m<2^{r+1}$) and define the shell weight

~~~math
s(m,p) = |p| + 2\lfloor\log_2 m\rfloor \in \mathbb{Z}_{\ge 0}.
~~~

   For each integer $s\ge 0$, let $\mathcal{S}_s=\{(m,p)\in\mathbb{Z}_{\ge 1}\times\{0,1\}^* : s(m,p)=s\}$, ordered by increasing $r\in\{0,\dots,\lfloor s/2\rfloor\}$, then increasing $m\in[2^r,2^{r+1}-1]$, then lexicographic $p\in\{0,1\}^{s-2r}$. Concatenating $\mathcal{S}_0,\mathcal{S}_1,\mathcal{S}_2,\dots$ defines a **primitive-recursive bijection** $\pi_{\mathrm{pair}}:\mathbb{Z}_{\ge 1}\to\mathbb{Z}_{\ge 1}\times\{0,1\}^*$ whose inverse rank $j(N,p)=\pi_{\mathrm{pair}}^{-1}(N,p)$ satisfies, for **every** $N\ge 1$ and **every** $p\in\{0,1\}^*$:

~~~math
j(N,p) < 2^{|p| + 2\lfloor\log_2 N\rfloor + 2} \le 4 N^2 \, 2^{|p|}. \tag{3}
~~~

2. *Two-slot filler-and-request permutation $\mathcal{L}_t$:* Given any total clock $t:\mathbb{Z}_{\ge 1}\to\mathbb{Z}_{\ge 0}$, define the raw candidate stream on $k\ge 1$ by $A_t(2r-1)=0$ at odd slots and $A_t(2r)=\mathrm{Out}_U^{[t(m_r)]}(p_r,m_r)$ where $(m_r,p_r)=\pi_{\mathrm{pair}}(r)$ at even slots. Apply `GF-686`'s repair operator $\mathcal{R}$: set $S_0=\varnothing$, and for $k\ge 1$ set $b_k = A_t(k)$ when $A_t(k)\ge 2$ and $A_t(k)\notin S_{k-1}$, and otherwise set

~~~math
b_k = \min(\mathbb{Z}_{\ge 2}\setminus S_{k-1}), \qquad S_k = S_{k-1}\cup\{b_k\}. \tag{4}
~~~

   Then:
   - $\mathcal{L}_t=(b_k)_{k\ge 1}$ is a **total surjective permutation** of $\mathbb{Z}_{\ge 2}$ whose inverse position obeys $\pi_t(b)\le 2(b-1)$ for every $b\ge 2$.
   - If $t$ is primitive recursive, then $k\mapsto b_k$ (and its inverse $b\mapsto\pi_t(b)$) is **primitive recursive**; if $(e,N)\mapsto t_e(N)$ is jointly total computable, then $(e,k)\mapsto b_{t_e,k}$ is **jointly total computable**.
   - **Coverage under duplicate/invalid repair:** For every $N\ge 1$, test $\mathsf{T}$, tolerance $\varepsilon\in(0,1)$, and real $x$, if $p\in\{0,1\}^*$ satisfies $\mathrm{Out}_U^{[t(N)]}(p,N)=b^*\in\mathcal{F}_{\mathsf{T},x}(N,\varepsilon)$, then $b^*\in S_{2 j(N,p)}$, and hence

~~~math
J_{\mathcal{L}_t,x}^{\mathsf{T}}(N,\varepsilon) \le 2 j(N,p) < 8 N^2 \, 2^{|p|}, \qquad |p| > \log_2 J_{\mathcal{L}_t,x}^{\mathsf{T}}(N,\varepsilon) - 2\log_2 N - 3. \tag{5}
~~~

**Proof.** For fixed $s\ge 0$ and $0\le r\le\lfloor s/2\rfloor$, there are $2^r$ integers $m\in[2^r,2^{r+1}-1]$ and $2^{s-2r}$ binary strings $p$ of length $s-2r$. Hence

~~~math
|\mathcal{S}_s| = \sum_{r=0}^{\lfloor s/2\rfloor} 2^r\cdot 2^{s-2r} = 2^s\sum_{r=0}^{\lfloor s/2\rfloor} 2^{-r} = 2^{s+1} - 2^{s-\lfloor s/2\rfloor} < 2^{s+1}.
~~~

Summing over $0\le s'\le s(N,p)$ gives $j(N,p)\le \sum_{s'=0}^{s(N,p)} |\mathcal{S}_{s'}| < \sum_{s'=0}^{s(N,p)} 2^{s'+1} = 2^{s(N,p)+2}-2 < 2^{|p|+2\lfloor\log_2 N\rfloor+2}\le 4N^2 2^{|p|}$, proving (3). Both $\pi_{\mathrm{pair}}$ and $\pi_{\mathrm{pair}}^{-1}$ use only bounded integer loops of length $\le \ell_2(j)+1$, hence are primitive recursive.

In (4), since $|S_{k-1}|=k-1$, $\min(\mathbb{Z}_{\ge 2}\setminus S_{k-1})\le k+1$ always exists by bounded search through $[2,k+1]$, and induction shows $|S_k|=k$ with all $b_1,\dots,b_k$ distinct. Every odd slot $2r-1$ has $A_t(2r-1)=0<2$ and therefore executes a least-unused filler step; after $h$ filler steps $[2,h+1]\subseteq S_{2h-1}$, so every $b\ge 2$ appears by slot $2(b-1)$, establishing surjectivity and primitive-recursive invertibility when $t\in\mathrm{PrimRec}$. Because $U$ is a fixed Turing machine, its $T$-step configuration transition function is primitive recursive in $(p,m,T)$ (Kleene normal form), so $k\mapsto A_t(k)$ and prefix recursion $k\mapsto b_k$ are primitive recursive whenever $t\in\mathrm{PrimRec}$, and jointly total computable whenever $(e,N)\mapsto t_e(N)$ is jointly total computable.

Finally, let $r_0=j(N,p)$ and suppose $A_t(2r_0)=\mathrm{Out}_U^{[t(N)]}(p,N)=b^*\in\mathcal{F}_{\mathsf{T},x}(N,\varepsilon)\subseteq\mathbb{Z}_{\ge 2}$. At even slot $k_0=2r_0$, either $b^*\notin S_{k_0-1}$ — in which case (4) emits $b_{k_0}=b^*$ — or $b^*\in S_{k_0-1}$ because $b^*$ was **already** emitted at some earlier slot $k^*<k_0$ (either by an earlier program/length pair or as an earlier least-unused filler!). In **both** cases $b^*\in S_{k_0}=\{b_1,\dots,b_{k_0}\}$, so its unique position $k^*$ in $\mathcal{L}_t$ satisfies $k^*\le k_0=2j(N,p)$. Since $b_{k^*}=b^*\in\mathcal{F}_{\mathsf{T},x}(N,\varepsilon)$, minimizing over all failing slots gives $J_{\mathcal{L}_t,x}^{\mathsf{T}}(N,\varepsilon)\le k^*\le 2j(N,p)<8N^2 2^{|p|}$. Taking $\log_2$ yields (5). ∎

*Remark on existing `GF-686` witnesses:* Because $\mathcal{L}_t$ is a genuine unary primitive-recursive permutation whenever $t\in\mathrm{PrimRec}$, **every existing `GF-686` witness $x$ built for the standard array of primitive-recursive orders already satisfies the primitive-recursive clock conclusions of Theorem 3 below without modifying the construction of $x$**. Supplying an arbitrary uniformly total computable clock array $\mathcal{T}=(t_e)_{e\ge 1}$ simply interleaves the rows $A_{t_e}$ into `GF-686`'s input array before selecting $x$.

### 3.2 Main `GF-686` separation theorem for plain descriptions

**Theorem 3 (`GF-686` plain-description separation, computable onsets, and sharp clock threshold).** Let $\mathcal{T}=(t_e)_{e\ge 1}$ be any jointly total computable array of clocks $t_e:\mathbb{Z}_{\ge 1}\to\mathbb{Z}_{\ge 0}$, and let $(a,b)\subset\mathbb{R}$ be any nonempty open rational interval. By `GF-686`, we can compute an oracle-free transcendental real $x\in(a,b)$ such that:

1. **Bounded unrestricted plain cost:** There exists a constant $c_x\in\mathbb{Z}_{\ge 1}$ (and a total computable nondecreasing clock $t_x$, necessarily outside $\{t_e\}\cup\mathrm{PrimRec}$) such that for **every** real $\varepsilon\in(0,1)$, **every** integer $N\ge\lfloor 1/(1-\varepsilon)\rfloor+2$, and **all four** tests $\mathsf{T}\in\{\mathrm{S},\mathrm{E},\mathrm{PS},\mathrm{PE}\}$:

~~~math
C_{\mathsf{T},x}(N,\varepsilon) \le C_{\mathsf{T},x}^{t_x}(N,\varepsilon) \le c_x.
~~~

2. **Full linear lower cost across all array clocks and all primitive-recursive clocks (with zero growth assumption on $t$):** For **every** clock $t\in\{t_e : e\ge 1\}\cup\mathrm{PrimRec}$, **every** real $\varepsilon\in(0,1)$, and **all four** tests $\mathsf{T}$:

~~~math
\liminf_{N\to\infty} \frac{C_{\mathsf{T},x}^t(N,\varepsilon)}{N} \ge \frac{I(\varepsilon)}{\ln 2}. \tag{6}
~~~

3. **Exact two-sided limit vs. sub-output divergence:** For every $t\in\{t_e : e\ge 1\}\cup\mathrm{PrimRec}$, every $\varepsilon\in(0,1)$, and all four tests $\mathsf{T}$:
   - If $\limsup_{N\to\infty} t(N)/N < I(\varepsilon)/\ln 2$, then $C_{\mathsf{T},x}^t(N,\varepsilon)=+\infty$ for all sufficiently large $N$.
   - If $\liminf_{N\to\infty} t(N)/N > I(\varepsilon)/\ln 2$ on the reference universal machine $U$ (or $t(N)/(N\ln N)\to\infty$ on any time-efficient plain universal simulator $U'$), then

~~~math
\lim_{N\to\infty} \frac{C_{\mathsf{T},x}^t(N,\varepsilon)}{N} = \frac{I(\varepsilon)}{\ln 2}. \tag{7}
~~~

   In particular, for every superlinear clock $t\in\{t_e\}\cup\mathrm{PrimRec}$ satisfying $t(N)/N\to\infty$ on $U$ (or $t(N)/(N\ln N)\to\infty$ on any $U'$, e.g. $t(N)=N^2$, $2^N$, or any tower of exponentials), (7) holds **simultaneously across all real $\varepsilon\in(0,1)$ and all four tests**.
4. **Computable individual onsets (and impossibility of a clock-uniform onset):** Given any row index $e$ (or explicit primitive-recursive syntax tree for $t$), rational $\varepsilon\in(0,1)$, and rational $\eta>0$, one can compute an integer $N_0^-(e,\varepsilon,\eta)$ such that $C_{\mathsf{T},x}^t(N,\varepsilon)/N > I(\varepsilon)/\ln 2 - \eta$ for all $N\ge N_0^-$ and all four tests $\mathsf{T}$ (and given an onset $N_{\mathrm{out}}$ for $t(N)\ge\lceil(I(\varepsilon)/\ln 2+\eta/2)N\rceil+3$ on $U$, a computable two-sided onset $N_0$ for $|C_{\mathsf{T},x}^t(N,\varepsilon)/N - I(\varepsilon)/\ln 2|<\eta$). **No onset $N_0^-(\varepsilon,\eta)$ can be uniform across all polynomial or primitive-recursive clocks.**
5. **Optional `GF-687` power-tuple selectivity:** Given also any finite downward-closed family $\mathcal{K}\subseteq 2^V\setminus\{\varnothing\}$ containing all singletons of a finite $V\subset\mathbb{Z}\setminus\{0\}$, $x$ can be selected so that every allowed power tuple $\mathbf{R}_T(x)=(x^m)_{m\in T}$ ($T\in\mathcal{K}$) obeys (6)–(7) for multidimensional axis-parallel box discrepancy across all $t\in\{t_e\}\cup\mathrm{PrimRec}$, while every excluded tuple $S\subseteq V$ ($S\notin\mathcal{K}$) fails base-$3$ star discrepancy at small tolerances at every $N\ge 1$ (`GF-687`/`GF-688`), collapsing $C_{\mathrm{S},\mathbf{R}_S(x)}^{O(1)}(N,\varepsilon_S)\le |0\cdot\mathrm{bin}(3)|=3$ even under a $3$-step constant clock.

**Proof.** Interleave the jointly total computable array $(e,k)\mapsto A_{t_e}(k)$ of Lemma 2 with `GF-686`'s primitive-recursive syntax enumeration, clocked binary polynomial-time machine enumeration, and natural order $b_k=k+1$ ([Order/Effective §1](../../notes/phase95/Order/Effective/README.md)), and apply `GF-686` on $(a,b)$ to compute the oracle-free transcendental $x\in(a,b)$.

Assertion (1) holds for **every** computable real $x$ and is proved in Theorem 4 below.

For (2), take any $t\in\{t_e : e\ge 1\}\cup\mathrm{PrimRec}$. By Lemma 2, its repaired row $\mathcal{L}_t$ appears in `GF-686`'s total array (either directly among the $A_{t_e}$ rows or as a primitive-recursive permutation row). Therefore `GF-686` gives, for every real $\varepsilon\in(0,1)$ and all four tests $\mathsf{T}$,

~~~math
\lim_{N\to\infty} \frac{\ln J_{\mathcal{L}_t,x}^{\mathsf{T}}(N,\varepsilon)}{N} = I(\varepsilon) \quad \Longleftrightarrow \quad \lim_{N\to\infty} \frac{\log_2 J_{\mathcal{L}_t,x}^{\mathsf{T}}(N,\varepsilon)}{N} = \frac{I(\varepsilon)}{\ln 2}.
~~~

At any $N\ge 1$, if $C_{\mathsf{T},x}^t(N,\varepsilon)=+\infty$, then $C_{\mathsf{T},x}^t(N,\varepsilon)/N=+\infty > I(\varepsilon)/\ln 2 - \eta$. If $C_{\mathsf{T},x}^t(N,\varepsilon)<\infty$, choose a witnessing program $p$ with $|p|=C_{\mathsf{T},x}^t(N,\varepsilon)$ and $\mathrm{Out}_U^{[t(N)]}(p,N)\in\mathcal{F}_{\mathsf{T},x}(N,\varepsilon)$. By (5),

~~~math
\frac{C_{\mathsf{T},x}^t(N,\varepsilon)}{N} = \frac{|p|}{N} > \frac{\log_2 J_{\mathcal{L}_t,x}^{\mathsf{T}}(N,\varepsilon)}{N} - \frac{2\log_2 N + 3}{N}. \tag{8}
~~~

Taking $\liminf_{N\to\infty}$ proves (6) with no growth assumption on $t$. (And since `GF-686`'s order-free lower test places **no upper cap** on base magnitudes $b_k$, (6) holds even when $t(N)$ is a giant primitive-recursive function such as a tower of exponentials allowing short programs to emit doubly-exponentially large bases.)

For (3), natural order $b_k=k+1$ is in the array, so $F_{\mathsf{T},x}(N,\varepsilon)=J_{\mathcal{L}_{\mathrm{nat}},x}^{\mathsf{T}}(N,\varepsilon)+1$ satisfies $\lim_{N\to\infty} N^{-1}\log_2 F_{\mathsf{T},x}(N,\varepsilon)=I(\varepsilon)/\ln 2$ for all four tests $\mathsf{T}$ and all $\varepsilon\in(0,1)$. Combining §1.4 (both the output-length floor and literal-print ceiling (1)) with (6) and $C_{\mathrm{PE},x}^t\le C_{\mathsf{T},x}^t\le C_{\mathrm{S},x}^t$ yields both halves of (3).

For (4), given $(e,\varepsilon,\eta)$ with $\varepsilon,\eta\in\mathbb{Q}_{>0}$, run `GF-686`'s onset algorithm ([Order/Effective §5](../../notes/phase95/Order/Effective/README.md)) on $\mathcal{L}_{t_e}$ at tolerance $\varepsilon$ and rate slack $(\eta\ln 2)/2$ to compute $N_1$ such that $N^{-1}\log_2 J_{\mathcal{L}_{t_e},x}^{\mathrm{PE}}(N,\varepsilon) > I(\varepsilon)/\ln 2 - \eta/2$ for all $N\ge N_1$. Compute the least $N_0^-\ge N_1$ such that $(2\log_2 N+3)/N\le\eta/2$ for all $N\ge N_0^-$; then (8) certifies $C_{\mathsf{T},x}^{t_e}(N,\varepsilon)/N > I(\varepsilon)/\ln 2 - \eta$ for all $N\ge N_0^-$. For the two-sided onset, additionally query `GF-686`'s onset $N_2$ for natural order at $(\varepsilon,(\eta\ln 2)/2)$, giving $\ell_2(F_{\mathrm{S},x}(N,\varepsilon))+1\le(I(\varepsilon)/\ln 2+\eta/2)N+3$ for $N\ge N_2$, and take $N_0=\max(N_0^-,N_2,N_{\mathrm{out}},\lceil 6/\eta\rceil)$. To see that **no** uniform onset exists even across polynomial clocks $t^{(M)}(N)=N^2+M$ ($M\in\mathbb{Z}_{\ge 1}$): let $p_x$ ($|p_x|=c_x$) be the total failing-base program of Theorem 4 below, and for any candidate horizon $N_*$ set $M_*=\max_{1\le N\le N_*} \mathrm{Time}_U(p_x,N)<\infty$. Under the primitive-recursive polynomial clock $t^{(M_*)}(N)=N^2+M_*$, program $p_x$ halts in $\le M_* < t^{(M_*)}(N)$ steps for every $N\le N_*$, forcing $C_{\mathsf{T},x}^{t^{(M_*)}}(N,\varepsilon)\le c_x$ up to arbitrarily large $N_*$.

Finally, (5) follows directly from `GF-686` §4–§5 (`C1`): Lemma 2's row $\mathcal{L}_t$ does not depend on the rational-function tuple $\mathbf{R}_T$, so `GF-686` establishes $N^{-1}\ln J_{\mathcal{L}_t,\mathbf{R}_T(x)}^{\mathsf{T}}(N,\varepsilon)\to I(\varepsilon)$ on every $T\in\mathcal{K}$, which transfers via (5) and natural order to (6)–(7), while on $S\notin\mathcal{K}$, `GF-687`/`GF-688` forces base $3$ to omit a box of volume $(3|T_0|)^{-|T_0|}$ ($T_0\subseteq S$ minimal excluded), giving strict star failure at base $3$ for $\varepsilon_S<\frac{1}{2}(3|S|)^{-|S|}$ at every $N\ge 1$. ∎

---

## 4. Counterexamples and Impossibility Boundaries

### 4.1 Why no single computable witness can avoid all total computable clocks

**Theorem 4 (Universal $O_x(1)$ unrestricted cost and target-adapted computable clock defeat on $\mathbb{R}_{\mathrm{comp}}$).** For **every** computable real $x\in\mathbb{R}$ (rational or irrational), there exists a single plain program $p_x\in\{0,1\}^*$ of constant length $c_x=|p_x|$ (depending only on a program for $x$, **independent of $N$ and $\varepsilon$**) and a total computable nondecreasing clock $t_x:\mathbb{Z}_{\ge 1}\to\mathbb{Z}_{\ge 1}$ such that for **every** real $\varepsilon\in(0,1)$, **every** integer $N\ge\lfloor 1/(1-\varepsilon)\rfloor+2$, and **all four** tests $\mathsf{T}\in\{\mathrm{S},\mathrm{E},\mathrm{PS},\mathrm{PE}\}$:

~~~math
C_{\mathsf{T},x}(N,\varepsilon) \le C_{\mathsf{T},x}^{t_x}(N,\varepsilon) \le c_x = O_x(1). \tag{9}
~~~

Consequently:
1. The metric full-measure set $\Omega_\mu$ of Theorem 1 contains **no computable real** ($\Omega_\mu\cap\mathbb{R}_{\mathrm{comp}}=\varnothing$).
2. No computable real $x$ satisfies $\limsup_{N\to\infty} C_{\mathsf{T},x}^t(N,\varepsilon)/N > 0$ across all total computable clocks $t$.

**Proof.**
- *Case 1 ($x=a/q\in\mathbb{Q}$ with $q\in\mathbb{Z}_{\ge 1}$):* Take $b_0=2q\ge 2$ and let $p_x=0\cdot\mathrm{bin}(2q)$. Then $|p_x|=\ell_2(2q)+1=O_x(1)$ and $U(p_x,N)$ halts in constant time $t_x(N)\equiv\ell_2(2q)+1$ with output $2q$. For every $i\ge 1$, $q\mid (2q)^i$, so $\{(2q)^i x\}=0$. Letting $v\downarrow 0$ on $[0,v)$ counts at least the $N-1$ positive-time samples at $0$, giving $D_N^\star(x;2q)\ge 1-1/N > \varepsilon$ for every $N>\frac{1}{1-\varepsilon}$ (hence for all $N\ge\lfloor 1/(1-\varepsilon)\rfloor+1$).
- *Case 2 ($x\in\mathbb{R}_{\mathrm{comp}}\setminus\mathbb{Q}$):* Fix a total computable enclosure subroutine for $x$ returning closed rational intervals $[l_r,u_r]\ni x$ of width $u_r-l_r\le 2^{-r}$ on input $r\ge 1$. Build a single machine $M_x$ that on input $\mathrm{bin}(N)$ returns `10` (base $2$) if $N\le 2$, and for $N\ge 3$ sets $w_N=1/N^2$ and searches rounds $r=1,2,3,\dots$: at round $r$, test $b=2,3,\dots,r+2$ in order, accepting the first $b$ for which every $1\le i<N$ satisfies

~~~math
a_i < b^i l_r \le b^i u_r < a_i + \frac{1}{N^2}, \qquad a_i = \lfloor b^i l_r \rfloor,
~~~

  and outputting $\mathrm{bin}(b)$. By the polynomial Weyl equidistribution box lemma ([Phase 95 Order §B1](../../notes/phase95/Order/README.md)), for irrational $x$, $N\ge 3$, and open box $(0,1/N^2)^{N-1}$, infinitely many integers $b\ge 2$ satisfy $0<\{b^i x\}<1/N^2$ for all $1\le i<N$. Any such $b$ has positive minimum margin $\delta_b>0$ from the endpoints $\{0,1/N^2\}$ across $1\le i<N$, so once $r\ge b-2$ satisfies $b^{N-1}2^{-r}<\delta_b$, the rational enclosure test succeeds. Thus $M_x(\mathrm{bin}(N))$ **halts on every $N\ge 1$**.

  Let $p_x=1\cdot e_{M_x}$ be its fixed code on $U$, of constant length $c_x=|p_x|$ independent of $N$ and $\varepsilon$. Because $U(p_x,\mathrm{bin}(N))$ halts on every $N\ge 1$ in some finite step count $T_x(N)<\infty$, the running maximum $t_x(N)=\max_{1\le m\le N} T_x(m)$ is a total computable nondecreasing clock. For every $N\ge 3$, the emitted base $b(N)=\mathrm{Out}_U^{[t_x(N)]}(p_x,N)\ge 2$ satisfies $y_1,\dots,y_{N-1}\in(0,1/N^2)\subset[0,1/N^2)$ (with $y_0=\{x\}$ arbitrary), so

~~~math
D_N^\star(x;b(N)) \ge E_N\bigl([0,1/N^2)\bigr) \ge 1 - \frac{1}{N} - \frac{1}{N^2}.
~~~

  For any real $\varepsilon\in(0,1)$ and any integer $N\ge\lfloor 1/(1-\varepsilon)\rfloor+2$, put $N_0=\lfloor 1/(1-\varepsilon)\rfloor+1 > 1/(1-\varepsilon)$ (so $1-1/N_0>\varepsilon$ and $N\ge N_0+1\ge 3$). Since $\frac{1}{N-1}-\frac{1}{N}=\frac{1}{N(N-1)}>\frac{1}{N^2}$, we have $1-\frac{1}{N}-\frac{1}{N^2} > 1-\frac{1}{N-1}\ge 1-\frac{1}{N_0}>\varepsilon$. Thus $b(N)\in\mathcal{F}_{\mathrm{S},x}(N,\varepsilon)\subseteq\mathcal{F}_{\mathsf{T},x}(N,\varepsilon)$ for all four tests $\mathsf{T}$, proving (9). ∎

*Contrast with Phase 95 order indices:* For an absolutely normal computable irrational $x$ and any fixed $N$-independent base permutation $\mathcal{L}$, every finite prefix eventually passes, forcing $\log_2 J_{\mathcal{L},x}(N,\varepsilon)\to\infty$ (`GF-685` achieves $J=O(\log N)$, i.e. $\log_2 J=\log_2\log_2 N+O(1)\to\infty$). In $C_{\mathsf{T},x}(N,\varepsilon)$, auxiliary input $N$ allows one constant-size program $p_x$ to compute a **moving** base $b(N)\to\infty$ without increasing $|p_x|$.

### 4.2 Primitive-recursive approximations versus arbitrary computable witnesses (all four tests, plus a natural-order counterexample)

In Phase 95 `GF-686` ([Order/Effective §6](../../notes/phase95/Order/Effective/README.md)), primitive-recursive targets were defeated only for **extreme** discrepancy because `GF-667` used $b=q+1$ on the resonant branch $\|qx\|<\Delta$ (clustering $\{b^i x\}$ near $\{x\}$ rather than near $0$) and noted that raw star discrepancy lacks circular approximation stability across the $0/1$ cut. By switching the resonant branch to the **even multiple $b=2q$** (so all $N-1$ post-zero offsets $(2q)^i\delta$ share one unknown sign without testing $\mathrm{sgn}(\delta)$) and centering the non-resonant van der Corput tent at $r$ with half-width $r/2$ (buffering $\{b^i\hat{x}\}$ strictly inside $(0,2r)$ away from $\mathbb{Z}$), we obtain an **unconditional primitive-recursive defeat across all four tests ($\mathrm{S},\mathrm{E},\mathrm{PS},\mathrm{PE}$) and all $\varepsilon\in(0,1)$**, together with an explicit primitive-recursive transcendental counterexample showing that the full natural-order law does **not** protect $C_{\mathsf{T},x}^t(N,\varepsilon)$.

**Theorem 5 (All-test primitive-recursive collapse on $\mathbb{R}_{\mathrm{PR}}$ and natural-order insufficiency).**
1. *Uniform all-test primitive-recursive cap and defeat:* Call $x\in\mathbb{R}$ **primitive recursive** ($x\in\mathbb{R}_{\mathrm{PR}}$) if there exist unary primitive-recursive integer sequences $(a_p,q_p)_{p\ge 1}$ ($q_p\ge 1$) satisfying $|x - a_p/q_p|\le 2^{-p}$ for all $p\ge 1$. For **every** $x\in\mathbb{R}_{\mathrm{PR}}$ (rational or irrational, with no input promise), there exist a constant-size program $p_x^\star\in\{0,1\}^*$ and a **primitive-recursive clock** $t_x^{\mathrm{PR}}\in\mathrm{PrimRec}$ such that for **every** real $\varepsilon\in(0,1)$, **every** integer $N > \max(2,\,2/(1-\varepsilon))$, and **all four** tests $\mathsf{T}\in\{\mathrm{S},\mathrm{E},\mathrm{PS},\mathrm{PE}\}$:

~~~math
C_{\mathsf{T},x}^{t_x^{\mathrm{PR}}}(N,\varepsilon) \le |p_x^\star| = O_x(1). \tag{10}
~~~

   (Feeding the stage-$N$ output $b^\star(N)$ into the two-slot permutation scheduler also yields a primitive-recursive permutation $\mathcal{L}_x^{\mathrm{PR}}$ with primitive-recursive inverse $\pi(b)\le 2(b-1)$ forcing **all four** indices $J_{\mathrm{PE}}\le\dots\le J_{\mathrm{S}}\le 2N$, hence rate $0$ at every $\varepsilon\in(0,1)$, sharpening `GF-686` §6 from extreme to star discrepancy.)
2. *Counterexample — natural-order typicality + transcendence + absolute normality do not suffice:* There exists an explicit **primitive-recursive transcendental** $x_{\mathrm{PR}}\in(0,1)$ (in particular, absolutely normal) that satisfies the **full two-sided natural-order law**

~~~math
\lim_{N\to\infty} \frac{\ln F_{\mathsf{T},x_{\mathrm{PR}}}(N,\varepsilon)}{N} = I(\varepsilon) \qquad \bigl(\forall \varepsilon\in(0,1),\ \forall \mathsf{T}\in\{\mathrm{S},\mathrm{E},\mathrm{PS},\mathrm{PE}\}\bigr),
~~~

   yet collapses to $C_{\mathsf{T},x_{\mathrm{PR}}}^{t^{\mathrm{PR}}}(N,\varepsilon)=O(1)$ across all $\varepsilon\in(0,1)$ and all four tests under a primitive-recursive clock $t^{\mathrm{PR}}\in\mathrm{PrimRec}$.

**Proof.**
**(1) Upgraded star-discrepancy cap and algorithm:** For each $N\ge 3$, set $d=N-1\ge 2$, $\beta_N=1-2/N$, $r=1/(4N)$, and $r_0=r/2=1/(8N)$. Define the primitive-recursive integers

~~~math
K = \lceil 8d / r_0^{d+1}\rceil, \quad t_0 = \frac{r_0^d}{4}, \quad t_{j+1} = \frac{t_j^2}{4}\ (0\le j<d-1), \quad T = t_{d-1}, \quad L = \lceil 1/T\rceil, \quad Q = d!\,K L^{d-1},
~~~

~~~math
S = \max\left(\sum_{j=0}^{d-1}(Q+1)^j,\ 2(2Q)^d\right), \quad \Delta = \frac{r_0}{S}, \quad B^\star = 1 + \max\bigl(2Q,\ \lceil S/(2r_0 T)\rceil\bigr),
~~~

and precision $p = d\lceil\log_2 B^\star\rceil + \lceil\log_2(4S/r_0)\rceil + 2$, so $(B^\star)^d 2^{-p}\le \Delta/4 < r_0/4 = r/8$. Given $\hat{x}=a_p/q_p$ with $|\hat{x}-x|\le 2^{-p}$, run two finite exact rational checks:

- *Branch 1 (Resonant check):* Test $q=1,2,\dots,Q$ in order for $\|q\hat{x}\| < \frac{5}{4}\Delta$ (distance to $\mathbb{Z}$). On the first hit, output **$b=2q\in[2,2Q]\subseteq[2,B^\star]$**.
  *Soundness:* Since $|q\hat{x}-qx|\le Q 2^{-p}\le (B^\star)^d 2^{-p}\le\Delta/4$, we have $\|qx\| < \frac{3}{2}\Delta = \frac{3r_0}{2S}\le\frac{3r_0}{4(2Q)^d}$. Write $qx=m+\eta$ with $m\in\mathbb{Z}$ and $|\eta|=\|qx\|$, so $x=m/q+\delta$ with $\delta=\eta/q$. For every $1\le i\le d=N-1$, $q\mid(2q)^i$, so $(2q)^i(m/q)\in\mathbb{Z}$ and $|(2q)^i\delta|=(2q)^{i-1}\cdot 2|\eta|\le(2Q)^d|\eta| < \frac{3}{4}r_0 < r$. Crucially, $(2q)^i > 0$, so **all $N-1$ offsets $(2q)^i\delta$ share the same sign** without our algorithm needing to know $\mathrm{sgn}(\delta)$:
  - If $\delta\ge 0$, then $0\le (2q)^i\delta < r$ for all $1\le i<N$, so $y_1,\dots,y_{N-1}\in[0,r)$, giving $D_N^\star(x;2q)\ge E_N([0,r))\ge \frac{N-1}{N}-r = 1-\frac{5}{4N} > \beta_N$.
  - If $\delta<0$, then $-r < (2q)^i\delta < 0$ for all $1\le i<N$, so $y_1,\dots,y_{N-1} = 1+(2q)^i\delta\in(1-r,1)$. Hence none of $y_1,\dots,y_{N-1}$ lie in the half-open initial interval $[0,1-r)$, so $\#\{0\le i<N : y_i\in[0,1-r)\}\le 1$ (at most $y_0$), giving $D_N^\star(x;2q)\ge |E_N([0,1-r))|\ge (1-r)-\frac{1}{N} = 1-\frac{5}{4N} > \beta_N$.

- *Branch 2 (Shifted non-resonant box scan):* If Branch 1 finds no $q\le Q$, scan $b=2,3,\dots,B^\star$ and output the first $b$ satisfying $\frac{3r}{8} < \{b^i\hat{x}\} < \frac{13r}{8}$ for all $1\le i<N$.
  *Termination and soundness:* Since $\|q\hat{x}\|\ge\frac{5}{4}\Delta$ for all $1\le q\le Q$, we have $\|qx\|\ge\Delta$ for all $1\le q\le Q$. With $M=B^\star-1\ge\lceil 1/(2\Delta T)\rceil$, the van der Corput differencing argument of `GF-667` ([Order/Effective §6](../../notes/phase95/Order/Effective/README.md)) bounds $\bigl|\frac{1}{M}\sum_{b=2}^{B^\star} e(x\sum_{i=1}^d h_i b^i)\bigr|\le t_0 = r_0^d/4$ for every nonzero row $h\in[-K,K]^d\setminus\{0\}$. Expand the shifted periodic tent product $\prod_{i=1}^d \Lambda_{r_0}(b^i x - r)$, where $\Lambda_{r_0}(u)=\max(0,1-\|u\|/r_0)=\sum_{h\in\mathbb{Z}} c_h e(hu)$ has $c_0=r_0$, $c_h\ge 0$, $\sum_h c_h=1$, and $c_h\le 1/(r_0 h^2)$ for $h\ne 0$. Shifting by $-r$ multiplies row $h$ by $e(-r\sum h_i)$ of modulus $1$, leaving both the tail truncation bound $\le \frac{2d}{r_0 K}\le \frac{r_0^d}{4}$ and the nonzero-row average bound $\le t_0=\frac{r_0^d}{4}$ unchanged, while the zero row contributes $r_0^d$. Hence the average over $2\le b\le B^\star$ is at least $r_0^d/2 > 0$, so some $b^*\in[2,B^\star]$ satisfies $\|(b^*)^i x - r\| < r_0 = r/2$, i.e. $\frac{r}{2} < \{(b^*)^i x\} < \frac{3r}{2}$ for all $1\le i<N$. Since $|(b^*)^i\hat{x}-(b^*)^i x|\le(B^\star)^d 2^{-p}<r/8$, $b^*$ satisfies $\frac{3r}{8}<\{(b^*)^i\hat{x}\}<\frac{13r}{8}$, guaranteeing Branch 2 halts. Conversely, any accepted $b\le B^\star$ satisfies $\frac{r}{4}<\{b^i x\}<\frac{7r}{4}<2r$ for all $1\le i<N$ (no wrap across $\mathbb{Z}$), certifying $D_N^\star(x;b)\ge E_N([0,2r))\ge 1-\frac{1}{N}-2r = 1-\frac{3}{2N} > \beta_N = 1-\frac{2}{N}$.

For $N\le 2$ output $2$. Every operation is bounded primitive-recursive rational arithmetic, so the fixed code $p_x^\star$ on $U$ runs within a primitive-recursive step bound $t_x^{\mathrm{PR}}(N)$ (since simulating $T$ steps on $U$ takes $O(T\log T)$ steps, still primitive recursive). Whenever $N>\max(2,\,2/(1-\varepsilon))$, $\beta_N=1-2/N>\varepsilon$, proving (10) across all four tests.

**(2) Explicit primitive-recursive natural-order witness $x_{\mathrm{PR}}$:** Specialize `GF-664` ([Phase 93 Effective Selection](../../notes/phase93/Effective/Selection.md)) on $J=[1/4,3/4]$ to the identity map $R(t)=t$ (avoiding rational pullbacks) plus explicit root-free sublevel-set exclusions for every nonconstant polynomial $P(t)=\sum_{m=0}^d c_m t^m\in\mathbb{Z}[t]$ ($d\ge 1$, $c_d\ne 0$):
- *Primitive-recursive computation of $I(e)$ for rational $e\in(0,1)$ without unbounded search:* On $p\in(0,1-e)$, $F(p)=D_{\mathrm{KL}}(p+e\Vert p)$ has derivative $F'(p)=\ln\frac{(p+e)(1-p)}{p(1-p-e)}-\frac{e}{p(1-p)}$. For $0<p\le\eta_-:=e^2(1-e)/2 < (1-e)/2$, we have $1-p-e\ge(1-e)/2$, $(p+e)(1-p)\le 1$, and $\ln u < \sqrt{u}$ for all $u>0$, so

~~~math
F'(p) \le \ln\frac{2}{p(1-e)} - \frac{e}{p(1-p)} < \sqrt{\frac{2}{p(1-e)}} - \frac{e}{p} \le 0.
~~~

  On the right, set $m_e=\lceil 4/(1-e)\rceil\ge 4$ and $\eta_+:=\min\bigl((1-e)/2,\,e/2^{m_e+1}\bigr)$. For $1-e-\eta_+\le p<1-e$ (writing $\delta=1-e-p\in(0,\eta_+]$), we have $p\ge(1-e)/2$, $p+e>1/2$, and $1-p>e$, so $\frac{e}{p(1-p)} < \frac{2}{1-e}$ while $\ln\frac{(p+e)(1-p)}{p(1-p-e)} > \ln\frac{e}{2\delta} \ge m_e\ln 2 > \frac{m_e}{2} \ge \frac{2}{1-e}$, giving $F'(p)>0$. Hence the unique minimizer $p_*$ lies strictly inside the closed rational interval $[\eta_e,1-e-\eta_e]$ where $\eta_e=\min(\eta_-,\eta_+)\in\mathbb{Q}_{>0}$. Throughout $[\eta_e,1-e-\eta_e]$, $|F'(p)|\le \ln(1/\eta_e^2)+1/\eta_e^2 < 2/\eta_e^2 =: M_e\in\mathbb{Q}_{>0}$, so evaluating $F$ via `GF-664`'s odd log series to explicit rational width $\delta/32$ on an explicit uniform rational mesh of step $\le\delta/(32 M_e)$ brackets $I(e)$ within $\delta/16$ primitive recursively. All downstream `GF-664` natural-order parameters ($g,b_0,k_b,A(L),U(L)$, onset $L_i$, and the exact finite affine cut partition $Q(N,B)$ on $[0,1]$) are explicit finite rational expressions, hence primitive recursive in $(i,N)$.
- *Primitive-recursive transcendence without root isolation:* Enumerate all nonconstant $P(t)=\sum_{m=0}^d c_m t^m\in\mathbb{Z}[t]$ ($|c_d|\ge 1$) explicitly at index $i\ge 1$. Over $\mathbb{C}$, $P(t)=c_d\prod_{j=1}^d(t-z_j)$, so $|P(t)|\le\rho^d$ implies $\prod_{j=1}^d |t-z_j|\le\rho^d$, forcing $|t-\mathrm{Re}(z_j)|\le|t-z_j|\le\rho$ for some $j$; thus $\{t\in[0,1] : |P(t)|\le\rho^d\}$ has Lebesgue measure $\le 2d\rho$. Choose dyadic $\rho_i = 2^{-h_i}$ with $3d\rho_i < 2^{-i-4}$, set $M_P=1+\sum_{m=1}^d m|c_m|\ge 1+\sup_{[0,1]}|P'|$, and choose mesh $2^{-k_i}\le \rho_i^d/M_P$. For each cell $I_u=[u2^{-k_i},(u+1)2^{-k_i}]$ ($0\le u<2^{k_i}$) with midpoint $m_u$, $|P(t)-P(m_u)|\le\frac{1}{2}\rho_i^d$ on $I_u$; thus every real root $t_*\in[0,1]$ falls in a cell with $|P(m_u)|\le\frac{1}{2}\rho_i^d$, and every such cell satisfies $|P|\le\rho_i^d$ throughout $I_u$ (total measure of kept cells $\le 2d\rho_i$). Padding each kept cell outward by $2^{-k_i-2}$ on both ends produces an explicit finite rational open cover $E_P^+$ of all real roots of $P$ in $[0,1]$ of measure $\le 3d\rho_i < 2^{-i-4}$.

Giving natural-order row $i$ budget $2^{-i-4}$ and polynomial $i$ budget $2^{-i-4}$ leaves total excluded measure $<1/8 < |[1/4,3/4]|=1/2$. At bisection step $h$ (producing a width-$2^{-h-1}$ rational interval), the exact rational union of finite rational intervals for rows $i\le h$, $N<L_i+h$, and polynomials $i\le h$ minus the closed-form geometric tails is a primitive-recursive rational decision. Thus the nested limit $x_{\mathrm{PR}}\in[1/4,3/4]$ has $2^{-p}$-approximations computable primitive recursively in $p$, is transcendental (outside every $E_P^+$), satisfies $\lim_{N\to\infty} N^{-1}\ln F_{\mathsf{T},x_{\mathrm{PR}}}(N,\varepsilon)=I(\varepsilon)$ for all $\varepsilon\in(0,1)$ and all four tests, and yet obeys (10) by Part (1). ∎

### 4.3 Polynomial-time computable reals under elementary versus polynomial clocks

**Proposition 6 (Elementary-clock obstruction for polynomial-time reals).** Let $x\in\mathbb{R}_{\mathrm{P}}$ have rational approximations $|\hat{x}_p - x|\le 2^{-p}$ computable in time $\mathrm{poly}(p)$. Then $x$ cannot satisfy the two-sided clocked plain-description law (7) simultaneously on the singly-exponential clock $t_{\mathrm{exp}}(N)=2^{3N}$ (at $\varepsilon=1/4$) and the output-sufficient linear clock $t_{\mathrm{lin}}(N)=\lfloor \frac{3}{2}N\rfloor$ (at $\varepsilon=1/2$ on reference machine $U$; note $I(1/2)/\ln 2 \le \frac{\ln 3}{2\ln 2}\approx 0.7925 < \frac{3}{2}$):

- If $F_{\mathrm{E},x}(N,1/2)\le 4^N$ for infinitely many $N$, then the fixed program $p_x^{\mathrm{exp}}$ that computes $\hat{x}_p$ to $p=2N(N-1)+5$ bits ([Order/Effective §7](../../notes/phase95/Order/Effective/README.md)) and scans $2\le b\le 4^N=2^{2N}$ for $D_N(\hat{x}_p;b)>3/8$ uses $2^{2N}\mathrm{poly}(N)\le 2^{3N}$ steps on $U$ for large $N$, succeeds at every such $N$, and certifies $D_N(x;b)>1/4$ by circular error $\le 2^{2N(N-1)}\cdot 2^{-(2N(N-1)+5)}=1/32$ (discrepancy error $\le 1/16$). Hence $\liminf_{N\to\infty} C_{\mathrm{E},x}^{2^{3N}}(N,1/4)/N = 0 < I(1/4)/\ln 2$.
- Otherwise $F_{\mathrm{E},x}(N,1/2) > 4^N = 2^{2N}$ for all sufficiently large $N$ (already violating the natural-order law), so every failing base $b\in\mathcal{F}_{\mathrm{E},x}(N,1/2)$ has $\ell_2(b)\ge 2N+1 > \lfloor \frac{3}{2}N\rfloor$, forcing $C_{\mathrm{E},x}^{\lfloor 1.5N\rfloor}(N,1/2)=+\infty$ eventually.

(Under the doubly-exponential elementary clock $t_x^{\mathrm{PR}}$ of Theorem 5(1), $C_{\mathsf{T},x}^{t_x^{\mathrm{PR}}}(N,\varepsilon)=O_x(1)$ holds unconditionally for every $x\in\mathbb{R}_{\mathrm{P}}\subset\mathbb{R}_{\mathrm{PR}}$, all $\varepsilon\in(0,1)$, and all four tests.)

---

## 5. Separating Fast Evaluation and Short Fast Programs from Efficient Injective Permutations

We now isolate the exact algorithmic boundary between:
(A) evaluating a fast base order $\mathcal{L}=(b_j)_{j\ge 1}$ in **binary polynomial time** $\mathrm{poly}(\log j)$,
(B) finding a short **$\mathrm{poly}(N)$-clocked plain program** $U(p,N)$ outputting a failing base, and
(C) deduplicating a fast raw candidate stream into an **injective bijection/permutation** without exponential-time prefix scanning.

**Theorem 7 (Three-way complexity separation: index hard-coding, sparse jump-deduplication, and the $\Omega(R^{1/(d(d+1))})$ black-box deduplication barrier).**

1. *Binary $\mathrm{poly}(\log j)$ order $\implies$ $\mathrm{poly}(N)$-clocked plain description (zero deduplication):* Let $\mathcal{L}=(b_j)_{j\ge 1}$ be any base list (even non-injective) computable on binary input $\mathrm{bin}(j)$ in time $O((\log_2(2j))^c)$. Whenever $j^*=J_{\mathcal{L},x}^{\mathsf{T}}(N,\varepsilon)\le 2^{A N}$, encoding the fixed machine for $\mathcal{L}$ together with $\mathrm{bin}(j^*)$ gives a plain program of length $\lfloor\log_2 j^*\rfloor + O_{\mathcal{L}}(1)$ running in time $O(N^c\log N)=O(N^{c+1})$ on $U$, so

~~~math
C_{\mathsf{T},x}^{O(N^{c+1})}(N,\varepsilon) \le \lfloor \log_2 J_{\mathcal{L},x}^{\mathsf{T}}(N,\varepsilon) \rfloor + O_{\mathcal{L}}(1). \tag{11}
~~~

2. *Logarithmic-length $\mathrm{poly}(N)$-clocked programs $\implies$ Binary $\mathrm{poly}(\log j)$ permutation with $\mathrm{poly}(\log b)$ inverse (via sparse jump-deduplication):* Conversely, suppose for some $x,\varepsilon,\mathsf{T}$ and constants $a,c\ge 1$ that $C_{\mathsf{T},x}^{N^c}(N,\varepsilon)\le a\log_2 N + a$ for infinitely many (or all large) $N$ — in particular, whenever one constant-size $\mathrm{poly}(N)$-time finder exists ($a=0$). Then there exists a **surjective permutation** $\mathcal{L}=(b_j)_{j\ge 1}$ of $\mathbb{Z}_{\ge 2}$ such that:
   - $j\mapsto b_j$ is computable in **binary polynomial time $\mathrm{poly}(\log j)$**,
   - its inverse $b\mapsto \pi(b)\le 2(b-1)$ is computable in **binary polynomial time $\mathrm{poly}(\log b)$**, and
   - along every qualifying $N$, $J_{\mathcal{L},x}^{\mathsf{T}}(N,\varepsilon)\le 2^{O(\sqrt{N})}$ (so $\liminf_{N\to\infty} N^{-1}\ln J_{\mathcal{L},x}^{\mathsf{T}}(N,\varepsilon)=0$, and $\lim=0$ if all large $N$ qualify).

3. *Linear-length ($\alpha N$-bit) $\mathrm{poly}(N)$-clocked programs — fast raw evaluation vs. unconditional exponential-time black-box deduplication barrier:*
   - *Fast raw non-injective evaluation:* Fix any integer $k\ge 1$ and polynomial clock $t(N)=N^c$. Order $(m,p)\in\mathbb{Z}_{\ge 1}\times\{0,1\}^*$ by rectangular shells of $W_k(m,p)=\max(\lfloor(m-1)/k\rfloor,\,|p|)\in\mathbb{Z}_{\ge 0}$. Because $\#\{W_k\le W\}=k(W+1)(2^{W+1}-1)$, every index $j\ge 1$ of bit-length $n=\ell_2(j)$ decodes in $\mathrm{poly}(n)$ bit operations to $(m_j,p_j)$ satisfying $m_j\le k(n+1)$ and $|p_j|\le n$, so the **raw candidate map** $j\mapsto a_{k,j}=\mathrm{Out}_U^{[m_j^c]}(p_j,m_j)$ is computable in **binary polynomial time $\mathrm{poly}_k(\log j)$** and places every $(N,p)$ at rank $j_k(N,p)\le 2k(N+1)\,2^{\max(\lfloor(N-1)/k\rfloor,\,|p|)}$ (giving exponential rate $\max(\frac{\ln 2}{k},\,\frac{|p|\ln 2}{N}) < I(\varepsilon)$ whenever $k > \frac{\ln 2}{I(\varepsilon)}$ and $|p|\le(\frac{I(\varepsilon)}{\ln 2}-\delta)N$).
   - *Unconditional black-box deduplication lower bound:* Let $M:\mathbb{Z}_{\ge 1}\to\mathbb{Z}_{\ge 1}$ be **any** nondecreasing delay schedule with $M(i)\ge i$, and let $B^{(-)}$ be **any** deterministic oracle machine (even non-causal, permitted to query arbitrary future oracle positions!) such that for every candidate sequence $A:\mathbb{Z}_{\ge 1}\to\{0\}\cup\mathbb{Z}_{\ge 2}$, the sequence $B^A:\mathbb{Z}_{\ge 1}\to\mathbb{Z}_{\ge 2}$ is **total, injective**, and satisfies **delayed prefix coverage**:

~~~math
\forall i\ge 1,\qquad A(i)\ge 2 \implies A(i) \in \bigl\{ B^A(1),\,B^A(2),\,\dots,\,B^A(M(i)) \bigr\}. \tag{12}
~~~

   Write $q_A(r)$ for the number of oracle queries to $A$ made by $B^A(r)$, and let $q(R)=\sup_A \max_{1\le r\le R} q_A(r)$. Then for **every** integer $K\ge 1$:

~~~math
q\Bigl(M\bigl(K + M(K)\,q(M(K)) + 1\bigr)\Bigr) \ge K \tag{13}
~~~

   (and $q(K+1)\ge K$ if $B$ is causal with $M(i)=i$). In particular:
   - Under linear delay $M(i)\le C i$ (zero exponential loss, as in `GF-686`'s repair), **$q(R) = \Omega(\sqrt{R}) = 2^{\Omega(n/2)}$** where $n=\ell_2(R)$.
   - Under any polynomial delay $M(i)\le C i^d$ ($d\ge 1$, the maximum distortion keeping a positive fraction $I/d$ of the linear exponent), **$q(R) = \Omega\bigl(R^{1/(d(d+1))}\bigr) = 2^{\Omega(n/(d(d+1)))}$**.
   - Even under quasi-polynomial delay $M(i)\le 2^{(\log_2(i+2))^c}$, **$q(R)$ cannot be $(\log_2 R)^{O(1)}$**: no black-box deduplicator runs in binary polynomial time $\mathrm{poly}(\log j)$.

**Proof.**
**(1)** Let $M_{\mathcal{L}}$ compute $b_j$ from $\mathrm{bin}(j)$ in $O((\log_2(2j))^c)$ steps. Hard-coding $j^*=J_{\mathcal{L},x}^{\mathsf{T}}(N,\varepsilon)$ as input to $M_{\mathcal{L}}$ (ignoring auxiliary tape $\mathrm{bin}(N)$) gives $p=1\cdot e_{M_{\mathcal{L}}}\cdot\mathrm{bin}(j^*)$ of length $\lfloor\log_2 j^*\rfloor+O_{\mathcal{L}}(1)$, which halts on $U$ in $O((\log_2(2j^*))^c\log\log(4j^*))=O(N^{c+1})$ steps and outputs $b_{j^*}\in\mathcal{F}_{\mathsf{T},x}(N,\varepsilon)$.

**(2) Sparse jump-deduplication:** For each $N\ge 1$, there are $P_N = 2^{\lfloor a\log_2 N + a\rfloor + 1}-1 \le 2^{a+1} N^a$ plain programs $p$ of length $\le a\log_2 N + a$; order all pairs $\{(N,p) : N\ge 1,\ |p|\le a\log_2 N + a\}$ in blocks by increasing $N$ as $(N_u,p_u)_{u\ge 1}$. Notice that up to $N$, the cumulative number of pairs is $U(N)=\sum_{m=1}^N P_m \le 2^{a+1} N^{a+1}$. Assign the $u$-th pair to the strictly increasing **even** sparse slot

~~~math
s(u) = 2\bigl(2^{\lceil u^{1/(2a+2)}\rceil} + u\bigr) \qquad (u\ge 1),
~~~

and request $g(u)=\mathrm{Out}_U^{[N_u^c]}(p_u,N_u)$ at slot $s(u)$ (using $0$ everywhere outside $\{s(u) : u\ge 1\}$) inside the standard `GF-686` repair rule (4). At length $N$, every short program $p$ of length $\le a\log_2 N+a$ has rank $u\le U(N)\le 2^{a+1}N^{a+1}$, so $\lceil u^{1/(2a+2)}\rceil = O(\sqrt{N})$ and $s(u) = 2^{O(\sqrt{N})}$, proving the zero-rate bound whenever a qualifying $p$ exists. Because all $s(u)$ are even, all odd slots are fillers, so $(b_j)_{j\ge 1}$ is a surjective permutation with $\pi(b)\le 2(b-1)$.

To evaluate $b_j$ in **binary polynomial time $\mathrm{poly}(\log j)$** without stepping through $j\approx 2^n$ slots: let $n=\ell_2(j)$. Any $s(u)\le j < 2^n$ satisfies $2^{\lceil u^{1/(2a+2)}\rceil} < 2^{n-1}$, hence $u < n^{2a+2} = \mathrm{poly}(n)$! Thus **at most $K(j) < n^{2a+2}$ special slots $s(1)<\dots<s(K(j))\le j$ exist up to $j$**, and each satisfies $N_u\le u < n^{2a+2}$, so computing all $K(j)$ candidates $g(1),\dots,g(K(j))$ costs $\sum_{u\le K(j)} O(N_u^c\log N_u) = \mathrm{poly}(n)$ time, with each nonzero $g(u)$ having bit length $\le N_u^c = \mathrm{poly}(n)$. Now observe the exact **frontier-plus-outliers invariant** of least-unused repair (4): by induction on $m\ge 0$, the emitted set $S_m=\{b_1,\dots,b_m\}$ always has the form

~~~math
S_m = R_m \cup \{2,3,\dots,h_m\}, \tag{14}
~~~

where $R_m\subseteq\{g(1),\dots,g(K(m))\}\cap\mathbb{Z}_{\ge 2}$ ($|R_m|\le K(m)$) is the set of accepted special bases through slot $m$, and, setting $\Phi_R(h)=(h-1)+\#\{y\in R : y>h\}$ for $h\ge 1$, the frontier $h_m\in\mathbb{Z}_{\ge 1}$ (with $\{2,\dots,1\}=\varnothing$) is defined by

~~~math
h_m = \max\bigl\{ h\in\mathbb{Z}_{\ge 1} : \Phi_{R_m}(h) \le m \bigr\}, \tag{15}
~~~

which is the unique integer $h\ge 1$ satisfying $\Phi_{R_m}(h)=m$ and $h+1\notin R_m$, so that $\min(\mathbb{Z}_{\ge 2}\setminus S_m)=h_m+1$ directly! Indeed, $\Phi_R(1)=|R|\le m$, $\Phi_R(h+1)-\Phi_R(h)=1$ when $h+1\notin R$ and $0$ when $h+1\in R$, and $S_0=\varnothing$ has $R_0=\varnothing,h_0=1$. If $S_{m-1}=R_{m-1}\cup\{2,\dots,h_{m-1}\}$ with $h_{m-1}+1\notin R_{m-1}$: on any filler step (or collided request $\in S_{m-1}$), $b_m=\min(\mathbb{Z}_{\ge 2}\setminus S_{m-1})=h_{m-1}+1$, and advancing $h$ from $h_{m-1}$ past any contiguous block in $R_{m-1}$ until $h_m+1\notin R_{m-1}$ yields $S_m = R_{m-1}\cup\{2,\dots,h_m\}$ with $\Phi_{R_{m-1}}(h_m)=m$; on a fresh special request $g(u)\notin S_{m-1}$ at $m=s(u)$, $b_m=g(u)\ge h_{m-1}+1$ sets $R_m=R_{m-1}\cup\{g(u)\}$, increasing $\Phi$ by $1$ on $[1,g(u)-1]$ and absorbing any newly closed contiguous run above $h_{m-1}$ into $h_m$. Given sorted $R_m$ of size $<n^{2a+2}$, computing $h_m$ from (15) takes $O(\log(n+2))$ binary-search steps on $\mathrm{poly}(n)$-bit integers! Jumping directly across the $K(j)+1\le n^{2a+2}$ pure-filler intervals $[s(u-1)+1,s(u)-1]$ and $[s(K(j))+1,j]$ computes $(R_{j-1},h_{j-1})$ and hence $b_j$ in $\mathrm{poly}(n)=\mathrm{poly}(\log j)$ time. Likewise, given $b\ge 2$ of bit length $L=\ell_2(b)$, $\pi(b)\le 2(b-1)<2^{L+1}$ involves at most $(L+1)^{2a+2}$ special slots: compute $(R_{s(u)},h_{s(u)})$ at those $\le(L+1)^{2a+2}$ checkpoints; if $b$ was accepted as a fresh request at some $s(u)$, return $s(u)$, otherwise locate the unique checkpoint interval where $h$ crosses $b$ (so $b\notin R_{m-1}$ at emission slot $m$), giving exact slot $\pi(b)=(b-1)+\#\{y\in R_{m-1} : y>b\}$ in $\mathrm{poly}(L)=\mathrm{poly}(\log b)$ time!

**(3) Rectangular raw evaluation and black-box deduplication lower bound:** For $W_k(m,p)=\max(\lfloor(m-1)/k\rfloor,|p|)$, $\{W_k\le W\}=\{1\le m\le k(W+1)\}\times\{|p|\le W\}$ has exact size $N_k(W)=k(W+1)(2^{W+1}-1)$. For $j\ge 1$ with $W=W_k(m_j,p_j)\ge 1$, $j > N_k(W-1)=kW(2^W-1)\ge 2^{W-1}$, so $W\le\lfloor\log_2 j\rfloor+1=n$, forcing $m_j\le k(n+1)$ and $|p_j|\le n$; binary search for $W\le n$ and rectangular offset division within $\{W_k\le W\}\setminus\{W_k\le W-1\}$ take $\mathrm{poly}(n)$ bit operations, and running $U$ for $m_j^c\le k^c(n+1)^c$ steps takes $\mathrm{poly}_k(n)=\mathrm{poly}_k(\log j)$ time. The rank bound $j_k(N,p)\le N_k(W_k(N,p)) < 2k(N+1) 2^{\max(\lfloor(N-1)/k\rfloor,|p|)}$ is immediate.

Now let $B^{(-)}$ satisfy injectivity and (12). Fix $K\ge 1$ and put $L=M(K)\ge K$. If $q(L)=\infty$, (13) is trivial; otherwise $q(L)<\infty$. Run $B^{A_{\mathrm{zero}}}(1),\dots,B^{A_{\mathrm{zero}}}(L)$ on the all-zero oracle $A_{\mathrm{zero}}\equiv 0$. Together these $L$ deterministic executions query at most $L\,q(L)$ oracle indices. Among the $L\,q(L)+1$ indices in $\{K+1,K+2,\dots,K+L\,q(L)+1\}$, choose an index $j$ queried by **none** of $B^{A_{\mathrm{zero}}}(1),\dots,B^{A_{\mathrm{zero}}}(L)$, and set $b^* = 2 + \max_{1\le r\le L} B^{A_{\mathrm{zero}}}(r)\ge 2$, so $b^*\notin\{B^{A_{\mathrm{zero}}}(1),\dots,B^{A_{\mathrm{zero}}}(L)\}$.

Define $A_0(j)=b^*$ and $A_0(i)=0$ for all $i\ne j$. Because none of $B^{A_{\mathrm{zero}}}(1),\dots,B^{A_{\mathrm{zero}}}(L)$ queries $j$, determinism yields $B^{A_0}(r)=B^{A_{\mathrm{zero}}}(r)\ne b^*$ for all $1\le r\le L$. By (12) on $A_0$ at $i=j$ (since $A_0(j)=b^*\ge 2$), $b^*\in\{B^{A_0}(1),\dots,B^{A_0}(M(j))\}$. Hence there exists $r^*\in\{L+1,\dots,M(j)\}$ such that $B^{A_0}(r^*)=b^*$; note $r^*\le M(j)\le M(K+L\,q(L)+1)$ because $M$ is nondecreasing.

Suppose for contradiction that the run $B^{A_0}(r^*)$ omits some query index $i^*\in\{1,\dots,K\}$. Since $i^*\le K < K+1\le j$, we have $i^*\ne j$. Define $A_1(i^*)=b^*$, $A_1(j)=b^*$, and $A_1(i)=0$ for $i\notin\{i^*,j\}$. Because $A_1$ agrees with $A_0$ outside $\{i^*\}$ and $B^{A_0}(r^*)$ never queries $i^*$, determinism gives $B^{A_1}(r^*)=B^{A_0}(r^*)=b^*$. Yet $A_1(i^*)=b^*\ge 2$ and $M(i^*)\le M(K)=L$, so (12) on $A_1$ at $i^*$ requires $b^*\in\{B^{A_1}(1),\dots,B^{A_1}(L)\}$, giving $B^{A_1}(r_1)=b^*=B^{A_1}(r^*)$ for some $r_1\le L < r^*$ — contradicting injectivity of $B^{A_1}$! Thus $B^{A_0}(r^*)$ queries every element of $\{1,\dots,K\}$, proving (13) (and when $B$ is causal with $M(i)=i$, $j=K+1$ cannot be queried by $r\le K$, giving $r^*=K+1$ and $q(K+1)\ge K$). Finally, if $M(i)\le C i^d$ ($d\ge 1$), then for every $K\ge 1$, either $q(CK^d)\ge K$ (giving $q(R_1)\ge(R_1/C)^{1/d}$ at $R_1=CK^d$) or $q(M(K))\le q(CK^d)<K$, in which case $K+M(K)q(M(K))+1\le(C+2)K^{d+1}$ and (13) yields $q(R_2)\ge K$ at $R_2\le C(C+2)^d K^{d(d+1)}$, establishing $q(R)=\Omega(R^{1/(d(d+1))})$. ∎

---

## 6. Strongest Objection, Exact Quantifier Order, and Remaining Dependencies

### 6.1 Strongest objection to our derivation (and scope qualification)

**Strongest objection (two coupled facets — white-box deduplication / open polynomial-clock frontier vs. strictly linear clock machine-sensitivity):**

1. *Black-box vs. white-box deduplication on polynomial-time targets:* Theorem 7(3)'s $\Omega(R^{1/(d(d+1))})=2^{\Omega(n)}$ deduplication barrier is an **unconditional black-box (oracle) lower bound**: it proves that no generic repair operator like `GF-686`'s $\mathcal{R}$ can turn an arbitrary $\mathrm{poly}(\log j)$-computable candidate stream $a_{k,j}=\mathrm{Out}_U^{[m_j^c]}(p_j,m_j)$ into a binary $\mathrm{poly}(\log j)$-time injective order. However, a white-box algorithm given the explicit code of $U$ (or of a specific polynomial-time real $x\in\mathbb{R}_{\mathrm{P}}$) does not treat $a_{k,\bullet}$ as an unstructured oracle:
   - First, if a polynomial-time real $x$ actually admits a short ($O(\log N)$-bit, e.g. $O(1)$-bit) $\mathrm{poly}(N)$-time failing-base finder, Theorem 7(2)'s sparse jump-scheduler **completely bypasses** exponential deduplication and builds a binary $\mathrm{poly}(\log j)$-time permutation defeating $x$.
   - Second, in the intermediate linear-advice regime $C_{\mathsf{T},x}^{N^c}(N,\varepsilon)\le\alpha N$ ($0<\alpha<I(\varepsilon)/\ln 2$), white-box $\mathrm{poly}(\log j)$-time deduplication of $j\mapsto a_{k,j}$ reduces to testing witness-minimality ($\neg\exists j'<j : a_{k,j'}=a_{k,j}$), a $\mathbf{coNP}$ predicate that WOULD become polynomial-time computable if $\mathbf{P}=\mathbf{NP}$ (followed by counting distinct earlier outputs via `#P`/binary search if `#P`-type counting collapsed). Thus an unconditional white-box impossibility of deduplicating $a_{k,\bullet}$ in $\mathrm{poly}(\log j)$ time cannot be proved without separating complexity classes, and **whether any polynomial-time real $x\in\mathbb{R}_{\mathrm{P}}$ satisfies $\lim_{N\to\infty} C_{\mathsf{T},x}^{N^k}(N,\varepsilon)/N = I(\varepsilon)/\ln 2$ across all polynomial clocks $N^k$ ($k\ge 2$) remains Open** (matching `GF-686` §7's open binary polynomial-time order question).
   - *Why Theorem 3 (`GF-686`) is completely unaffected:* On the `GF-686` witness $x$, `GF-686` defeats **all primitive-recursive (including unary $\mathrm{poly}(j)$)** injective orders — so `GF-686` absorbs the $O(j)$ prefix-deduplication cost of Lemma 2 directly and needs no binary $\mathrm{poly}(\log j)$ deduplicator at all!

2. *Sensitivity of strictly linear clocks $t(N)=cN$ to universal simulator overhead:* Unlike unrestricted $C_{\mathsf{T},x}(N,\varepsilon)$ and superlinear clocks $t(N)=\omega(N\log N)$ (such as $t(N)=N^2$, where Theorem 3(3) is completely invariant across all additively optimal Hennie–Stearns plain universal multi-tape machines), the exact transition constant $c_*=I(\varepsilon)/\ln 2$ for strictly linear clocks $t(N)=cN$ depends on two explicit model conventions of §1.2: (a) charging $1$ step per written binary bit (an alphabet writing $B$ bits per step shifts the output floor to $I(\varepsilon)/(B\ln 2)$), and (b) equipping $U$ with a linear-time verbatim-copy prefix $0\cdot w$ (on a bare two-work-tape Hennie–Stearns universal machine without a linear copy mode, copying $L=\Theta(N)$ bits can take $\Theta(N\log N)$ steps, shifting the upper-bound onset from $\Theta(N)$ to $\Theta(N\log N)$ while leaving the `GF-686` lower bound (6) completely intact for every clock $t$).

### 6.2 Exact quantifier order supported by the theorems

Let $\mathbb{R}_{\mathrm{comp}}$, $\mathbb{R}_{\mathrm{PR}}$, and $\mathbb{R}_{\mathrm{P}}$ denote computable, primitive-recursive, and polynomial-time computable reals; $\mathrm{TotComp}$ and $\mathrm{PrimRec}$ denote total computable and primitive-recursive clocks $\mathbb{Z}_{\ge 1}\to\mathbb{Z}_{\ge 0}$; $\mathcal{A}_{\mathrm{clk}}$ denote the class of jointly total computable clock arrays $\mathcal{T}=(t_e)_{e\ge 1}$; $\mathcal{P}_{\sqrt{\log}}(\mathbb{T})$ denote Borel probabilities on $\mathbb{R}/\mathbb{Z}$ obeying (2); and $\mathcal{I}_{\mathbb{Q}}$ denote nonempty open rational intervals.

1. **Metric quantifier order (Theorem 1):**

~~~math
\forall \mu\in\mathcal{P}_{\sqrt{\log}}(\mathbb{T})\ \exists \Omega_\mu\ \bigl(\mu(\Omega_\mu)=1,\ \Omega_\mu\cap\mathbb{R}_{\mathrm{comp}}=\varnothing\bigr)\ \forall x\in\Omega_\mu\ \forall t:\mathbb{Z}_{\ge 1}\to\mathbb{Z}_{\ge 0}\ \forall\varepsilon\in(0,1)\ \forall\mathsf{T}:
~~~
~~~math
\lim_{N\to\infty}\frac{C_{\mathsf{T},x}(N,\varepsilon)}{N} = \frac{I(\varepsilon)}{\ln 2} \le \liminf_{N\to\infty}\frac{C_{\mathsf{T},x}^t(N,\varepsilon)}{N},
~~~

   with two-sided equality $\lim_{N\to\infty} C_{\mathsf{T},x}^t(N,\varepsilon)/N = I(\varepsilon)/\ln 2$ whenever $\liminf_{N\to\infty} t(N)/N > I(\varepsilon)/\ln 2$ on $U$ (or $t(N)/(N\ln N)\to\infty$ on any time-efficient plain universal simulator $U'$).

2. **Strongest `GF-686` effective witness quantifier order (Theorem 3 — clock array precedes $x$, computable onset $N_0^-$ follows $(e,\varepsilon,\eta)$):**

~~~math
\forall \mathcal{T}=(t_e)_{e\ge 1}\in\mathcal{A}_{\mathrm{clk}}\ \forall (a,b)\in\mathcal{I}_{\mathbb{Q}}\ \exists x\in(a,b)\cap(\mathbb{R}_{\mathrm{comp}}\setminus\overline{\mathbb{Q}}):
~~~
~~~math
\Bigl[\exists c_x\in\mathbb{Z}_{\ge 1}\ \forall\varepsilon\in(0,1)\ \forall N\ge\lfloor 1/(1-\varepsilon)\rfloor+2\ \forall\mathsf{T}:\ C_{\mathsf{T},x}(N,\varepsilon)\le c_x\Bigr]
~~~
~~~math
\land\ \Bigl[\forall t\in\{t_e\}\cup\mathrm{PrimRec}\ \forall\varepsilon\in(0,1)\ \forall\mathsf{T}:\ \liminf_{N\to\infty}\frac{C_{\mathsf{T},x}^t(N,\varepsilon)}{N}\ge\frac{I(\varepsilon)}{\ln 2}\Bigr]
~~~
~~~math
\land\ \Bigl[\forall e\ge 1\ \forall\varepsilon\in\mathbb{Q}\cap(0,1)\ \forall\eta\in\mathbb{Q}_{>0}\ \exists N_0^-(e,\varepsilon,\eta)\in\mathbb{Z}_{\ge 1}\ \forall N\ge N_0^-\ \forall\mathsf{T}:\ \frac{C_{\mathsf{T},x}^{t_e}(N,\varepsilon)}{N} > \frac{I(\varepsilon)}{\ln 2}-\eta\Bigr],
~~~

   where $(e,\varepsilon,\eta)\mapsto N_0^-(e,\varepsilon,\eta)$ is total computable.

3. **Forbidden quantifier reversals (Theorems 3(4), 4, and 5):**
   - *Cannot place $x\in\mathbb{R}_{\mathrm{comp}}$ before $t\in\mathrm{TotComp}$:*

~~~math
\forall x\in\mathbb{R}_{\mathrm{comp}}\ \exists t_x\in\mathrm{TotComp}\ \exists c_x\in\mathbb{Z}_{\ge 1}\ \forall\varepsilon\in(0,1)\ \forall N\ge\lfloor 1/(1-\varepsilon)\rfloor+2\ \forall\mathsf{T}:\ C_{\mathsf{T},x}^{t_x}(N,\varepsilon)\le c_x.
~~~

   - *Cannot restrict $x$ to $\mathbb{R}_{\mathrm{PR}}$ against $t\in\mathrm{PrimRec}$:*

~~~math
\forall x\in\mathbb{R}_{\mathrm{PR}}\ \exists t_x^{\mathrm{PR}}\in\mathrm{PrimRec}\ \exists c_x\in\mathbb{Z}_{\ge 1}\ \forall\varepsilon\in(0,1)\ \forall N>\max\bigl(2,2/(1-\varepsilon)\bigr)\ \forall\mathsf{T}:\ C_{\mathsf{T},x}^{t_x^{\mathrm{PR}}}(N,\varepsilon)\le c_x.
~~~

   - *Cannot move the onset $N_0^-$ before the clock $t\in\mathrm{PrimRec}$:*

~~~math
\forall x\in\mathbb{R}_{\mathrm{comp}}\ \forall\varepsilon\in(0,1)\ \forall N_*\ge 1\ \exists M_*\ge 1\ \forall N\in\bigl[\lfloor 1/(1-\varepsilon)\rfloor+2,\,N_*\bigr]\ \forall\mathsf{T}:\ C_{\mathsf{T},x}^{N^2+M_*}(N,\varepsilon)\le c_x.
~~~

### 6.3 Remaining dependencies

This derivation relies **zero** times on external unproved conjectures or unrefereed preprints. Its exact internal repository and classical dependencies are:

| Result in this report | Exact dependencies | Current formalization status |
| --- | --- | --- |
| Theorem 1 (Metric unrestricted & clocked rates) | `GF-674` ([Phase 94 Fourier Lower](../../notes/phase94/Fourier/Lower/README.md): Lean-verified lower core + paper upper law) and `GF-684` ([Phase 95 Index](../../notes/phase95/Index/README.md): Lean-verified `Phase95OrderIndex` lower/bridge core + paper §6 non-nested union argument) | `Paper proof` (built on `Lean-supported paper proof` `GF-674`/`GF-684`) |
| Lemma 2 (Dyadic-log shell pairing $\pi_{\mathrm{pair}}$ & two-slot repair) | Elementary finite combinatorics + Kleene normal form for bounded step simulation of fixed Turing machine $U$ (scheduler core related to `Phase95Scheduler.lean` in `GF-685`) | `Paper proof` (finite shell inequality $j(N,p)<4N^2 2^{|p|}$ and repair coverage ready for Lean 4 formalization) |
| Theorem 3 (`GF-686` plain-description separation & onsets) | `GF-686` ([Phase 95 Order/Effective](../../notes/phase95/Order/Effective/README.md), `Paper proof`, which itself depends on `GF-664`, `GF-676`, `GF-684`, `GF-685`, and optionally `GF-687` for power tuples) + Lemma 2 + Theorem 4 | `Paper proof` (`GF-686` is not yet formalized in Lean 4) |
| Theorem 4 ($O_x(1)$ unrestricted & computable-clock collapse) | Polynomial Weyl open-box equidistribution and dovetailed rational enclosure certification from `GF-685` ([Phase 95 Order §B1](../../notes/phase95/Order/README.md), `Paper proof`) | `Paper proof` |
| Theorem 5 (All-test primitive-recursive collapse & natural-order counterexample $x_{\mathrm{PR}}$) | Van der Corput exponential-sum descent from `GF-667` ([Order/Effective §6](../../notes/phase95/Order/Effective/README.md), `Paper proof`), modified here with $b=2q$ and shifted tent $\Lambda_{r_0}(b^i x-r)$; `GF-664` ([Phase 93 Effective Selection](../../notes/phase93/Effective/Selection.md), `Paper proof`) + elementary complex factorization sublevel-set measure bound | `Paper proof` |
| Proposition 6 & Theorem 7 (Poly-time real obstruction, sparse jump-scheduler, and black-box deduplication lower bound) | Circular discrepancy stability (`GF-686` §6–§7, `Paper proof`); self-contained inductive frontier invariant (14)–(15) and adversarial oracle-perturbation proof of (13) | `Paper proof` (finite oracle query lower bound (13) and frontier invariant (14)–(15) are purely combinatorial and self-contained) |
