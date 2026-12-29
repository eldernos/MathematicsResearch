# Independent adversarial review: Phase 96 Package B (Resources)

- **Audited base commit:** `e012886d5c19185fff1f12a80607eb79680182f0`
- **Package:** `notes/phase96/Resources/` (`README.md`, `verify.py`, `expected.txt`, `.gitattributes`)
- **Cross-checked:** `docs/phase96-dispatch.md` (§Common contract, §B1–B2, §H), `reviews/phase96/B0-blind.md`, `notes/phase96/Description/README.md` (Package A), `notes/phase95/Order/Effective/README.md` (`GF-686`), `notes/phase95/Hidden/Extensions/README.md` (`GF-688`)
- **Reviewer scope:** Fresh independent cross-family adversarial proof and code review of the Codex-authored Package B. Every section was tested for falsification before acceptance, with highest scrutiny on **B2.2** (the strictly intermediate `1/16` limit at tolerance `1/2` and clock `2^N` across all four scans). The finite verifier was audited statically and replayed in an isolated scratch directory under both interpreter modes with deliberate corruption checks.

> **Standing disclaimers.** Finite checks certify only the finite inputs actually evaluated. They do not establish any asymptotic theorem, measure-theoretic limit, effective selection convergence, unrestricted Kolmogorov complexity computation, or claim about any unmodified classical constant. Cross-model review is not independent human peer review. Evidence levels remain **Paper proof** for §§1–7 and **Finite certificate** for §8. No benchmark status (`BC-01`…`BC-50`, `BF`, `EOP`, `OB`) changes.

## 1. Verdicts and finding counts

| Component | Scope | Verdict | Blocker | Major | Minor |
| --- | --- | --- | ---: | ---: | ---: |
| **B1** | Binary slot encoding `1^m 0 w p`, even/odd least-unused repair, deadline inequality, simultaneous `GF-686` applicability, adequate-clock equality, minimum-time domination, Lean 4 interface for H | **ACCEPT** | 0 | 0 | 0 |
| **B2.1** | Uniformly total computable clock arrays, computable individual onsets, literal clock threshold and halting-problem obstruction, optional `GF-688` joint-tuple compatibility | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |
| **B2.2** | Computable absolutely normal witness with strictly intermediate limit `1/16` at tolerance `1/2` and clock `2^N` across all four scans | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |
| **B2.3** | Continuum-many noncomputable absolutely normal reals with `O(1)` unrestricted cost at every sufficiently large horizon across all four scans | **ACCEPT WITH MINOR NOTES** | 0 | 0 | 1 |
| **B2.4** | Machine invariance, padding, simulation overhead, coding comparisons, and qualified literature comparisons | **ACCEPT** | 0 | 0 | 0 |
| **Verifier** | Static exactness (`0` floats/complex/`assert`), isolated replay (`-I -B` and `-I -B -O`), exact byte/hash match, deliberate corruption rejections | **ACCEPT** | 0 | 0 | 0 |
| **Total** | Package B (`notes/phase96/Resources/`) | **ACCEPT WITH MINOR NOTES** | **0** | **0** | **3** |

All three package text files (`README.md`, `verify.py`, `expected.txt`) are pure LF (`0` CR bytes), and all 10 local links in `notes/phase96/Resources/README.md` resolve.

## 2. Findings ledger

### Blocker findings (0)

None.

### Major findings (0)

None.

### Minor findings (3)

1. **Unnecessary upper cap on the rational clock slope `q` in the individual two-sided onset** (`notes/phase96/Resources/README.md` §3, "Individual onsets", lines 118–126).
   - *Observation:* After deriving the unconditional literal length and step bound $L_*+1\le L_*+2\le \log_2 J_*+4<(a+\eta/2)N$, the text writes that the upper estimate applies at each such $N$ satisfying $t(N)\ge\lceil qN\rceil$ "for any rational $a+\eta/2<q<a+\eta$." Because the resulting cost is $L_*+1<(a+\eta/2)N<(a+\eta)N$ rather than $qN$, the upper inequality $q<a+\eta$ is unnecessary; any rational $q>a+\eta/2$ suffices.
   - *Impact:* Non-blocking and logically valid as stated (a strictly narrower hypothesis than needed; any $t(N)\ge\lceil q'N\rceil$ with $q'\ge a+\eta$ also satisfies $t(N)\ge\lceil qN\rceil$ for $q\in(a+\eta/2,a+\eta)$).
   - *Resolution test:* Relax "for any rational $a+\eta/2<q<a+\eta$" to "for any rational $q>a+\eta/2$" (or note that $q\in(a+\eta/2,a+\eta)$ suffices and implies the bound for every larger $q$) and verify that $t(N)\ge\lceil qN\rceil \implies t(N)\ge L_*+2 \implies C_x^t(N,\varepsilon)\le L_*+1<(a+\eta/2)N<(a+\eta)N$.

2. **Dyadic tail growth factor in the normality test (12) and explicit integer cutoff/start conditions** (`notes/phase96/Resources/README.md` §4, "Effective choice and persistence", lines 220–252).
   - *Observation:* Two minor exposition compressions appear in the effective tail computation of §4:
     (a) After (12), the text states "the exponent in magnitude is at least $2M^{5/8}$ eventually ... The same dyadic comparison gives a tail." In the moderate case (6), the linear exponent $cM$ doubles across dyadic blocks $2^m\le M<2^{m+1}$, so requiring the cubic bound on $H(P)$ plus log-prefactor to grow by a factor below $2$ preserves absorption. In (12), $2M^{5/8}\ge 2\cdot 2^{5m/8}$ grows by $2^{5/8}\approx 1.542$ per dyadic step rather than $2$, so the dyadic comparison requires the cubic growth factor to drop below a rational strictly less than $2^{5/8}$ (for example $3/2$, since $(3/2)^8=6561/256<32=2^5$, which holds for all $m\ge 7$).
     (b) The computable start $M_0$ must explicitly satisfy $M_0\ge 256$ (where (8)–(12) and $M^M 2^{-P}<1/G$ hold), and the moderate-versus-long split $L<M^{16}$ versus $L\ge M^{16}$ is decided purely in integers via $\ell_2(b)\le M^{16}$ versus $\ell_2(b)>M^{16}$ (since $M^{16}\in\mathbb{Z}$), matching line 222's statement that no real-logarithm comparison is needed.
   - *Impact:* Non-blocking. Every mathematical estimate holds cleanly with explicit rational arithmetic.
   - *Resolution test:* State explicitly that (i) the moderate/long split uses the integer bit-length test $\ell_2(b)\le M^{16}$, (ii) $M_0\ge 256$ lies above all explicit thresholds, and (iii) the dyadic comparison for (12) uses growth factor $<3/2<2^{5/8}$ (holding for all $m\ge 7$, since $(9/8)^3<3/2$).

3. **Support qualification in the Cantor splitting for continuum cardinality** (`notes/phase96/Resources/README.md` §5, lines 265–269).
   - *Observation:* The proof constructs a closed positive-mass set $K$ and states "Repeatedly split positive-mass cylinders on that closed set into two disjoint positive-mass descendants by atomlessness." To guarantee that **both** descendants have positive $\nu(K\cap\cdot)$-mass (rather than merely nonempty intersection with $K$), one splits using two distinct points in the topological support of the restricted measure $\nu|_K$ inside the current cylinder (which always exist because an atomless nonzero measure cannot be supported on a single point).
   - *Impact:* Non-blocking. The resulting Cantor tree of positive-mass cylinders inside compact $K$ exists identically and yields $2^{\aleph_0}$ distinct real expansions because infinitely many forced zeros make the binary-to-real map injective.
   - *Resolution test:* Add "within the support of the restricted measure on that closed set" (or note that any positive-mass cylinder $C$ contains two distinct points of $\mathrm{supp}(\nu|_K)$, separated by disjoint subcylinders each carrying positive $\nu(K\cap\cdot)$-mass).

## 3. Adversarial mathematical audit

### 3.1 B1: Slot encoding, repair, `GF-686` transfer, minimum-time domination, and H interface

- **Slot encoding $1^m 0 w p$ (§2):**
  - For $N\ge 1$ with canonical MSB-first binary word $w=\mathrm{bin}(N)$ of length $m=1+\lfloor\log_2 N\rfloor\ge 1$ and arbitrary $p\in\{0,1\}^*$ (including empty string and leading zeros), $\mathrm{bin}(s(N,p))=1^m 0 w p$ starts with `1` and has length $2m+1+|p|$.
  - Totality, injectivity, and exact round-trip parsing hold: the first `0` determines $m\ge 1$, the next $m$ bits must start with `1` and decode to $N$, and all remaining bits form $p$ verbatim (no prefix-free constraint needed).
  - Exact deadline inequality: $j=2s(N,p)$ appends one `0`, giving bit length $2m+2+|p|$, hence $2s<2^{|p|+2m+2}=2^{|p|+2\lfloor\log_2 N\rfloor+4}$ and strictly $\log_2 J\le\log_2\pi(b)\le\log_2(2s)<|p|+2\lfloor\log_2 N\rfloor+4$. Checked against empty/leading-zero examples ($N=1$ yields $s=5,10,20$ and $2s=10,20,40$).
  - Quadratic Cantor pairing control: $k=2^{|p|}+\mathrm{val}(p)$ with $(N+k)(N+k+1)/2+k$ gives $\log_2$ deadline $2|p|+O(\log(N+1))$ (and $2|p|+O(1)$ for linear $|p|$), losing a factor of $2$ in the linear rate; avoided cleanly by $1^m 0 w p$.
- **Even/odd filler-and-request repair (§2):**
  - Odd trials $2h-1$ have raw value `0` and emit the least unused integer $\ge 2$. Induction on $h\ge 1$ proves $\{2,\dots,h+1\}\subseteq S_{2h-1}$, yielding the sharp inverse bound $\pi(b)\le 2b-3$ for every $b\ge 2$ (exact at $b=2\Rightarrow 1$, $b=3\Rightarrow 3$).
  - Collision handling: for any valid raw output $b\ge 2$ at trial $j=2s$, either $b$ is fresh and emitted at $j$ ($\pi(b)=j$), or $b$ already appeared at some earlier trial $i<j$ whether via an earlier program or via an odd filler ($\pi(b)=i<j$). In both cases $\pi(b)\le 2s$.
  - Primitive recursion: for fixed primitive-recursive $t$, finite string coding, bounded parsing, Kleene-style bounded-step machine simulation through $t(N)$ inclusive (covering step 0), prefix-list recursion with bounded membership/gap search in $[2,j+1]$, and bounded inverse search through $2b-3$ are all primitive recursive as integer functions (correctly noting no binary polynomial-time random-access bound is claimed).
- **Simultaneous `GF-686` applicability without a PR universal evaluator (§3):**
  - `GF-686` receives a jointly total computable array of candidate rows and interleaves natural order and all syntactic primitive-recursive orders. Package B explicitly adds the §2 rows for all syntactic primitive-recursive clocks (via the total computable syntax-tree interpreter) without assuming a primitive-recursive universal evaluator (which is explicitly noted as impossible by diagonal $+1$). Each individual PR clock row has primitive-recursive closure; the joint interpreter only needs total computability.
- **Adequate-clock equality and physical output floor (§3):**
  - The literal branch uses $L_*+1$ program bits and at most $L_*+2$ steps (1 dispatch + $L_*$ copy steps + 1 end check). Since $F_*=J_*+1\le 2J_*$ for every $J_*\ge 1$, $L_*=1+\lfloor\log_2 F_*\rfloor\le\log_2 J_*+2$, giving $L_*+2\le\log_2 J_*+4$ with exact equality at $J_*=1$.
  - Thus $\liminf t(N)/N>a(\varepsilon)$ suffices for $\lim C_x^t(N,\varepsilon)/N=a(\varepsilon)$ on the reference machine, while $\limsup t(N)/N<a(\varepsilon)$ forces $C_x^t(N,\varepsilon)=+\infty$ eventually across all four scans because natural order puts every failing base at bit length $\ge (a(\varepsilon)-o(1))N$. The critical slope is honestly left undecided by the first-order law alone.
- **Minimum-time domination and exact quantifier order (§3):**
  - For any fixed computable irrational $x$, the box-search program certifying $0<\{b^i x\}<1/N$ ($1\le i<N$) terminates by polynomial Weyl equidistribution (Package A §3 / `GF-685` B1), gives $D_N^\star\ge 1-2/N$ even ignoring $y_0$, succeeds for all four scans whenever $N>2/(1-\varepsilon)$, and defines a fixed length $c_x$ and total computable running-maximum clock $t_x$.
  - For real $0<r<a(\varepsilon)$, nonemptiness of the set of successful programs of length $\le\lfloor rN\rfloor$ is proved separately once $N>2/(1-\varepsilon)$ and $rN\ge c_x$. Then $\liminf C_x^t/N\ge a(\varepsilon)>r$ forces every successful program of length $\le\lfloor rN\rfloor$ to exceed $t(N)$ steps eventually: $\forall t\ \exists N_0(t,x,r,\varepsilon,\mathrm{scan})\ \forall N\ge N_0,\ t(N)<\tau_r(N)\le t_x(N)$.
  - Quantifier order is exact (array and interval precede $x$; scan, tolerance, rate, and clock follow). Both impossibility boundaries are proved cleanly: no uniform onset over PR clocks (using $N^2+M$), and no single computable $x$ can defeat all total computable clocks (using $t_x$, or $2q$ for rational $x$).
- **Finite Lean 4 interface for H (§7):**
  - All definitions (`code`, `deadline`, `raw`, `pref`, `gap`, `emit`) and all 25 proposition targets were checked line by line.
  - Every statement is well-typed and mathematically true without hidden assumptions: in particular `parse (bits h) = none → raw out (2*h) = 0` holds at `h = 0`, `2*b - 3` has no `Nat` underflow for `2 ≤ b` (at `b = 2`, `2*2 - 3 = 1` and `emit (raw out) 1 = 2`), and the final transfer avoids selecting a minimum from an empty set by taking a universally quantified lower bound `J`. The paper-vs.-Lean boundary is stated honestly.

Attempted falsifications of B1 that failed: empty program or leading zeros colliding in `1^m 0 w p`; filler collision pushing `b` past `2s`; `b = 2` underflow in `2*b - 3`; `J_* = 2^k - 1` breaking `L_* + 2 <= log_2 J_* + 4`; requiring a PR universal evaluator for all PR clocks; overlooking nonemptiness in $\tau_r(N)$.

### 3.2 B2.1: Uniformly total clock arrays, individual onsets, and `GF-688` option

- **Computable individual onsets (§3):**
  - Requesting `GF-686` natural-log error $\eta/8$ gives base-2 error $\eta/(8\ln 2)<\eta/4$ (exact since $\ln 2>1/2$).
  - On dyadic blocks $2^m\le N<2^{m+1}$, $(2\lfloor\log_2 N\rfloor+4)/N\le (2m+4)/2^m$, and $(2(m+1)+4)/2^{m+1}<(2m+4)/2^m$ holds for every $m\ge 0$ (since $2m+6<4m+8$). Thus checking $m=0,1,2,\dots$ effectively certifies $(2\lfloor\log_2 N\rfloor+4)/N<\eta/4$ for all $N\ge 2^m$.
  - This yields $C_x^t/N>a-\eta/2>a-\eta$ unconditionally, and $L_*+2<(a+\eta/2)N$ unconditionally, giving a computable two-sided onset once an onset for the literal clock threshold $t(N)\ge\lceil qN\rceil$ is supplied (Minor 1 notes $q>a+\eta/2$ suffices without capping $q<a+\eta$).
  - The halting-problem obstruction against a uniform two-sided onset from an asymptotic promise alone ($t_e(N)=N^2$ except $0$ at the exact halting step of machine $e$) is completely rigorous: $(e,N)\mapsto t_e(N)$ is jointly total computable with $t_e(N)/N\to\infty$ for every $e$, yet $C_x^{t_e}(N,\varepsilon)=+\infty$ at the halting step, so bounding the two-sided onset uniformly would decide halting.
  - The super-PR separation example ($g(N)=1+\max_{i\le N}f_i(N)$ and all positive iterates $g^{(e)}$) is valid, and monotonicity transfers lower bounds to all clocks eventually bounded by a row while $t_x$ still exceeds every iterate.
- **Optional `GF-688` joint-tuple compatibility (§3):**
  - `GF-688` accepts any uniformly total computable array alongside natural order and PR orders. Excluding full triples $\{3m-2,3m-1,3m\}$ leaves every remaining nonempty finite tuple of distinct nonzero integer powers (including singleton `1`) with all four multidimensional box rank laws and onsets.
  - Since $x$ is computable transcendental, every nonzero power $x^n$ is computable irrational; anchoring all other star-box sides to `[0,1)` reduces to a 1D box search on one coordinate, giving $O_{x,S}(1)$ unrestricted cost per eligible tuple, while excluded tuples keep their `GF-688` base-3 failures. No identity claim is made with the §3 scalar point.

### 3.3 B2.2 (Primary Attack Target): Strictly intermediate limit `1/16` at `t(N) = 2^N` and `ε = 1/2`

Every step of §4 was attacked independently for potential failure mechanisms:

1. **Forcing specification and `H(P)` bound:**
   - For $k\ge 256$: $l_k=\lfloor k/16\rfloor$, $d_k=2^{l_k}+u_k$ with independent uniform $u_k\in\{0,\dots,2^{l_k}-1\}$, $q_k=\lfloor k/2\rfloor+1$, $h_k=\lceil\log_2(4k)\rceil$.
   - Infinitely many forced zeros exclude terminating-in-1s representations, so $x=\sum_{n\ge 1}x_n 2^{-n}$ always equals its canonical terminating binary expansion and satisfies $0\le\{2^{j d_k}x\}<2^{-h_k}\le 1/(4k)$ strictly for all $1\le j\le q_k$.
   - Index check: since $k\ge 256$, $q_k=\lfloor k/2\rfloor+1\le k-1$, so all $q_k$ forced indices $j=1,\dots,q_k$ belong to the $k$-observation sample $y_0,\dots,y_{k-1}$.
   - Excess check: on $[0,1/(4k))$, empirical mass minus length is at least $q_k/k-1/(4k)$, which equals $1/2+3/(4k)>1/2$ for even $k$ and $1/2+1/(4k)>1/2$ for odd $k$. Thus $2^{d_N}$ fails **instantaneous star** (hence all four scans) at **every** $N\ge 256$.
   - Forced-count bound (5): any forced position $j d_k+r\le P$ has $2^{\lfloor k/16\rfloor}\le d_k<P$, forcing $\lfloor k/16\rfloor\le\lfloor\log_2 P\rfloor$ and hence $k\le 16(1+\lfloor\log_2 P\rfloor)-1$. Thus at most $H(P)=\sum_{256\le k\le 16(1+\lfloor\log_2 P\rfloor)} q_k h_k\le [16(1+\lfloor\log_2 P\rfloor)+1]^3=O((1+\log P)^3)$ bits are forced through $P$, uniformly over all schedules.

2. **Upper bound, zero oracle smuggling, and runtime within `2^N`:**
   - The fixed decoder reads the $l_N$-bit payload $u_N$ verbatim (retaining leading zeros), prepends `1` to form $d_N$, and writes `1` followed by $d_N$ zeros (`2^{d_N}`).
   - Program length is $l_N+O(1)=\lfloor N/16\rfloor+O(1)$ at **every** $N\ge 256$ (not a subsequence). There is no oracle smuggling: every bit of $u_N$ is paid for in the program $p$, which is existentially quantified in the definition of $C_x^t$.
   - Runtime check: a multitape decrement loop costs $O(N 2^{N/16})$ steps including output; after Hennie–Stearns simulation overhead $O((T+1)\log_2(T+2))$ on the reference machine, total steps are $O(N^2 2^{N/16})=o(2^N)$, fitting strictly within $2^N$ for all sufficiently large $N$.

3. **Lower bound — program union and persistence coverage:**
   - At length $M$, $\mathcal{B}_M$ collects all valid outputs across **all** $1\le N\le M$ within $2^N$ steps from programs of length $\le f(M)=\lfloor M/16\rfloor-\lceil\sqrt{M}\rceil$.
   - Cardinality: $|\mathcal{B}_M|\le M\cdot 2^{f(M)+1}$. Output magnitude: 1 output bit per step gives $\ell_2(b)\le 2^N\le 2^M$, so $L=\log_2 b<2^M$.
   - Persistence check: for any fixed $0<r<1/16$ and large $N$, every $M\ge N$ satisfies $rN\le rM\le f(M)$. Hence any program of length $\le rN$ run on input $N$ within $2^N$ steps that fails persistent extreme at $(N,1/2)$ fails instantaneous extreme at some $M\ge N$ with its output already inside $\mathcal{B}_M$.

4. **Lower bound — moderate outputs ($L<M^{16}$, equation (6)):**
   - Truncating $x$ at $P=M^{17}+10$ bits shifts each sample by $<b^{M-1}2^{-P}<2^{(M-1)M^{16}-M^{17}-10}=2^{-M^{16}-10}<1/128$.
   - Outward rounding of any failing circular arc to mesh $1/64$ plus $1/128$ enlargement on each end adds at most $3/64$ to length, so truncated fraction $>v+1/2-3/64$ covers every failure; enlarging another $1/128$ on each end returns to true samples with excess $>1/2-4/64=28/64$.
   - Splitting into 6 residue classes mod 6 gives at least one class of size $\ge\lfloor M/6\rfloor$ with excess $>28/64$; under Lebesgue measure its base-$b^6$ first digits are i.i.d. uniform, and covering a closed arc by intersecting digit cells adds at most $2/b^6\le 2/64$, leaving Bernoulli upward deviation $\ge 26/64$.
   - Conditioning on any fixed schedule, every length-$P$ prefix has forced probability at most $2^{H(P)}$ times its fair probability. Since our truncated event depends only on the first $P$ bits of $x$, (6) is exact.
   - Crucial exponent check: $2(26/64)^2/6=169/3072\approx 0.05501 > 7/160=0.04375 > (\ln 2)/16\approx 0.04332$, so the union over $\mathcal{B}_M$ has strict exponential margin $>0.0112\,M$, crushing $2^{H(P)}=2^{O((\log M)^3)}$.

5. **Lower bound — very long outputs ($M^{16}\le L\le 2^M$, equations (7)–(11)):**
   - Blocks $B_i=(n_i-s,n_i+s]\cap\mathbb{Z}$ with $n_i=\lfloor iL\rfloor=\ell_2(b^i)-1$ and $s=\lceil\log_2 M\rceil+4$ satisfy $n_1-s\ge M^{16}-s\ge 1$ and $n_{i+1}-s>n_i+s$ for all $M\ge 256$, so they are strictly ordered and disjoint.
   - Closed-cell conditional probability: given the schedule and the prefix through $n_i-s$, an untouched block $B_i$ has $2s$ fresh fair bits independent of earlier possible hits. The parent scaled interval has length $W_i=b^i/2^{n_i-s}\ge 2^s$, each child has length $\delta_i=b^i/2^{n_i+s}<2^{1-s}$, and hitting children lie inside the arc enlarged by $\delta_i$ on both sides, so conditional hit probability is at most $p+2\delta_i+1/W_i<p+5\cdot 2^{-s}\le p+5/(16M)<p+1/M$.
   - Outward rounding to mesh $1/M$ covers every failure by $>Mp+M/2-2$ possible hits including the $c$ automatic hits (time zero plus touched blocks). Iterating the conditional MGF at $\lambda=1/4$ using $e^{1/4}-1<25/88<2/7$ and maximizing the affine function of $p\in[0,1]$ at endpoints $p=0$ (exponent $-M/8+c/4$) and $p=1$ (exponent $-5M/56-c/28\le -5M/56$) yields (7) with constant factor $\le\exp(1/2+2/7)<e$.
   - Non-circular scale-counting chain for $M\ge 256$: a touch forces $j d_k<M2^M+s<2^{2M}\implies k<32M\implies j\le q_k\le 16M<32M\implies h_k=\lceil\log_2(4k)\rceil\le s+3\implies |iL-jd_k|\le 1+s+h_k\le 2s+4<4s=R\implies d_k\ge (M^{16}-R)/(32M)\ge M^{14}$. Each window meets at most one block since $n_{i+1}-n_i\ge M^{16}\gg 3s+2$.
   - Two-scale interference (9)–(10): if $k\ne k'$ both touch $b$, eliminating $L$ gives $|i'jd_k-ij'd_{k'}|\le 2MR$ with $d_k,d_{k'}\ge M^{14}$. Since $k\ne k'$, $d_{k'}$ is independent of $d_k$ and uniform on a range of size $\ge M^{14}/2$ whenever it can reach $M^{14}$, with at most $4MR+1$ solutions (as $ij'\ge 1$). Summing over $<(32M)^6$ six-tuples yields $(32M)^6(4MR+1)\cdot 2/M^{14}\le 2^{36}M^{-6}$, paid **once per $M$ before the program union**.
   - Single-scale touch and reuse defense (11): off (9), either $c=1$ or one index $k$ touches with $c\le 1+q_k\le k/2+2$. For fixed $b,k$, (11) bounds the touch probability by $M(32M)(2R+1)2^{-l_k}$. Because $q_k=\lfloor k/2\rfloor+1$ forces just over half the sample, $-M/8+c/4\le -(M-k)/8+1/2$; combining with $2^{-l_k}<2\cdot 2^{-k/16}$ gives
     $2^{-k/16}\min(1,\exp(-(M-k)/8))\le 2^{-M/16}$
     for **both** $k\le M$ (since $1/8>(\ln 2)/16$) and $k>M$ (capping probability at $1$). The second term $e\exp(-5M/56)$ and the no-touch term both beat $2^{-M/16}$ directly. Summing over $(M+1)^2$ arcs and $32M$ indices and multiplying by $|\mathcal{B}_M|\le 2M 2^{M/16-\lceil\sqrt{M}\rceil}$ gives $<2^{21}M^7 2^{-\lceil\sqrt{M}\rceil}\ll 2^{40}M^{10}2^{-\lceil\sqrt{M}\rceil}$.

6. **Effective selection and absolute normality (equation (12)):**
   - Every forbidden event $E_M$ (union of (9), moderate truncated tests (6), long possible-hit tests, and normality tests (12)) is a finite decidable union of cylinders in the independent fair source bits (background + schedule).
   - For any finite prefix $\sigma$, $\Pr(E_M\mid\sigma)$ is an exact rational computed by exhaustive enumeration, and the tail is bounded by $2^{|\sigma|}\sum_{M>M_1}\Pr(E_M)$. Starting from $\sum_{M\ge M_0}\Pr(E_M)<1/2$ and branching to a child with conditional sum $<1/2$ terminates at every step, avoids every $E_M$ ($M\ge M_0$), and yields a computable $x$ via (5).
   - Absolute normality via (12): for every $2\le b\le M$, truncating at $P=M^{17}+10$ gives sample error $<M^M 2^{-P}<1/G$ ($G=\lceil M^{1/8}\rceil$) for all $M\ge 256$. Forbidding truncated grid excess $>8/G$ yields fair Bernoulli deviation $\ge 4/G$ in base $b^G$ along a residue class of size $\ge\lfloor M/G\rfloor$, with exponent $2(4/G)^2\lfloor M/G\rfloor\ge 16M/(2M^{1/8})^3=2M^{5/8}$, crushing $2^{H(P)}=2^{O((\log M)^3)}$. Conversely, any true excess $>12/G$ triggers the truncated grid test $>8/G$, forcing $D_M(x;b)\le 12/\lceil M^{1/8}\rceil\to 0$ for **every** integer base $b\ge 2$ (including base $2$ and all powers of $2$). Thus $x$ is genuinely absolutely normal (hence irrational, so §3 gives $C_x(N,\varepsilon)=O_x(1)$).

Attempted falsifications of B2.2 that failed: reusing $2^{d_k}$ for $k=N-16\sqrt{N}$ or $k\approx 0.99N$ to beat $1/16$; picking $k>N$ to cover all $N$ observations; choosing non-power-of-2 bases aligned with $d_k$; small $k$ ($d_k<M^{14}$) touching a long base; losing normality in base $2$ or $2^m$; non-decidable real-logarithm tests inside the effective selector; persistent failure at $M>N$ from an earlier horizon $N$. Only the minor exposition items in Minor 2 were noted.

### 3.4 B2.3: Continuum-many noncomputable absolutely normal cheap points

- Fixed windows $d_N=2^{N^2}$ force $(N-1)\lceil\log_2 N\rceil$ zeros per $N\ge 2$, totaling $O((1+\log P)\log(2+\log P))\subseteq O((1+\log P)^2)$ forced bits through position $P$.
- One fixed program (independent of $x$ and $\varepsilon$) outputs $2^{d_N}$, giving $0\le\{2^{i d_N}x\}<1/N$ for $1\le i<N$ and $D_N^\star\ge 1-2/N>\varepsilon$ at **every** $N>2/(1-\varepsilon)$ and across **all four scans** (not merely a subsequence or extreme only).
- Applying (12) with $H(P)=O((1+\log P)^2)$ gives summable normality failure probabilities, so almost every point in the distribution is absolutely normal.
- Infinitely many free fair bits make the distribution atomless, so the countably many computable expansions have measure zero. Removing open neighborhoods of total mass $<1/4$ around computable expansions and a normality tail of mass $<1/4$ leaves a compact set $K$ of mass $>1/2$. Cantor splitting on positive-mass cylinders (Minor 3 notes splitting within $\mathrm{supp}(\nu|_K)$) yields $2^{\aleph_0}$ branches, mapped injectively into $\mathbb{R}$ because infinitely many positions are zero.

### 3.5 B2.4: Machine invariance, coding comparisons, and literature qualification

- Optimal plain machine invariance ($O(1)$), header shifts, proportionate padding rescaling, mandatory time delays, and timed simulation transfer $C_{x,U}^{h\circ t}\le C_{x,V}^t+d$ with Hennie–Stearns budget $O_V((T+1)\log_2(T+2))$ are all stated accurately.
- Lower transfers do not depend on Hennie–Stearns; PR clocks absorb PR overhead; arbitrary arrays can include transformed clocks before selection; and §4's intermediate limit can cover any fixed finite set of machines simultaneously without claiming general same-clock invariance.
- Prefix-free coding ($O(\log N)$ length overhead; zero asymptotic change in (3) because $l_N$ is known from $N$), unconditional versus conditional separation (at an absolutely normal point any finite unconditional output set eventually passes even persistent extreme), and sublinearity of $\mathrm{poly}(\log N)$ clocks relative to the output floor are all verified.
- Comparisons with Daylight–Koolen–Vitányi (`0809.2965`, identified in the dispatch), Bennett (1988), Antunes–Fortnow–van Melkebeek–Vinodchandran (2006), and Sipser / Buhrman–Fortnow–Laplante (2002) are explicitly qualified as conceptual background comparisons without primary-text or priority verification.

## 4. Independent verifier audit and isolated replay

### 4.1 Static exactness audit (`notes/phase96/Resources/verify.py`)

AST inspection of `notes/phase96/Resources/verify.py` (`11,501` bytes, `0` CR bytes, SHA-256 `5ed2fa233a258f9b793c24eb57945b50f110e0d5ccf24e27669c2686`):
- Float literals: `0`
- Complex literals: `0`
- `assert` statements: `0` (all checks use `require(...)` raising `ValueError`)
- `float` / `complex` identifier references: `0`
- Imports: stdlib only (`fractions`, `itertools`, `sys`)
- Single `/` operator (line 248: `2 * F(26, 64) ** 2 / 6`): exact `Fraction` division, zero floating-point conversion.
- Coverage verified against dispatch §B1: exhausts all `65,472` slot pairs ($1\le N\le 64$, lengths `0..9`), leading-zero and empty programs, 12 malformed codes, inverse check through `8192`, quadratic Cantor pairing rejection (`264706`), output-time floor and one-step-short cutoffs, invalid/nonhalting traces, duplicate and filler collisions, `7,776` exhaustive 10-trial repairs, forcing excess and strict-tie rejection, `32` closed-cell probability checks, `90` truncation checks, `16,786` paired-contact interference checks, exact rational proofs of $e^{1/4}-1<2/7$ and $2(26/64)^2/6>7/160$, `16,512` tilt-endpoint checks, and the `x=1/6`, base-4 persistence witness (independently verified by hand: $D_5^\star=7/15$, $D_6^\star=1/2$, $D_7^\star=11/21$, and $D_7^\star(1/6;2)=1/3$).

### 4.2 Isolated replay and deliberate corruption tests

Copied `notes/phase96/Resources/verify.py` alone into a fresh temporary scratch directory and executed under CPython `3.13.13`:

| Check | Command / mutation | Exit code | `stdout` bytes | `stderr` bytes | Result |
| --- | --- | ---: | ---: | ---: | --- |
| Isolated replay (normal) | `python -I -B verify.py` | `0` | `362` | `0` | Exact byte match with `expected.txt`, SHA-256 `33d1c3d6404e91b4a6364efd9e2a7866bf4f4bd98db31c87935c54487f7a928d` |
| Isolated replay (optimized) | `python -I -B -O verify.py` | `0` | `362` | `0` | Exact byte match with `expected.txt`, SHA-256 `33d1c3d6404e91b4a6364efd9e2a7866bf4f4bd98db31c87935c54487f7a928d` |
| Corruption 1 | Shift `deadline` output by `+ 2` | `1` | `0` | nonzero | Cleanly rejected (`ValueError: round trip`) |
| Corruption 2 | Tighten `cost_bound` exponent from `+ 4` to `+ 3` | `1` | `0` | nonzero | Cleanly rejected (`ValueError: bit cost`) |
| Corruption 3 | Allow duplicate emission in `repair` | `1` | `0` | nonzero | Cleanly rejected (`ValueError: fresh`) |
| Corruption 4 | Relax strict excess `>` to `>=` in `check_windows` | `1` | `0` | nonzero | Cleanly rejected (`ValueError: accepted corruption: strict excess`) |
| Corruption 5 | Corrupt tilt upper bound `2/7` to `1/4` | `1` | `0` | nonzero | Cleanly rejected (`ValueError: tilt`) |
| Corruption 6 | Relax closed-arc `<=` to `<` in `possible` | `1` | `0` | nonzero | Cleanly rejected (`ValueError: closed arc`) |

`expected.txt` (`362` bytes, `0` CR bytes, SHA-256 `33d1c3d6404e91b4a6364efd9e2a7866bf4f4bd98db31c87935c54487f7a928d`) matches both isolated replays byte for byte.
