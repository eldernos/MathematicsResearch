# Review R2-B-QuadraticsGeneral-Opus: both binary digits of every real quadratic irrational

**Reviewed:** [w2-b-quadratics-general-astra.md](w2-b-quadratics-general-astra.md) and [phase50_b2_quadratics_general_astra.py](../../scripts/phase50_b2_quadratics_general_astra.py), with the W1 receipt [phase50_b_quadratics_astra.py](../../scripts/phase50_b_quadratics_astra.py) (author: Astra / Codex).
**Reviewer:** Opus 5.5 (Anthropic), adversarial cross-provider review, 2026-12-05.

> **Evidence status of this review.** This is a cross-provider AI review. It is **not** independent human peer review and it is **not** kernel verification. Nothing here changes a benchmark or registry status. All numerical work below is finite measurement. It tests identities, lemma statements and a relaxed extremal problem. It never tests the asymptotic theorem.

## Verdict: **Accept with minor fixes**

* **Critical findings: none.**
* **Major findings: none.**
* **Six Minor findings (m1–m6) and four Informational findings (i1–i4), listed in §8.** The most important is m1. The G2 showcase examples $\sqrt2/3$ and $(1+\sqrt5)/6$ satisfy the hypotheses of Kaneko (2010), Theorem 1.1, which W2 does not cite. Kaneko also uses the order of 2 modulo an odd prime, a precedent for the doubling-cycle idea.

I could not break the headline claim. Every line of the deduction
$$
V(v)-V(u)\ \ge\ \kappa(v-u)-o(N)\ \ (0\le u<v\le N)\ \Longrightarrow\ \liminf_{N\to\infty}\frac{S(N)}{\sqrt N}\ \ge\ \sqrt{\kappa H},\qquad H=1+\frac{1}{4\pi(\pi+1)}\approx1.019214,
$$
survived my audit. The carry inputs that produce the interval estimate (1) for arbitrary $A=2^vq$ and signed $B$ also survived.

The improvement is real but small. For $\kappa=2$, $\sqrt{2H}\approx1.427735$ against $\sqrt2\approx1.414214$, a gain of about $0.96\%$. The word "breakthrough" in the review brief overstates it. The note itself does not use that word.

| Claim | My status |
|---|---|
| G1 liminf $\ge\sqrt{2H}$, both digits, $A$ a power of 2 | **verified** (§1, §2, §3) |
| G1 limsup $\ge\sqrt{8/\pi}$, both digits | verified (§3) |
| G2 liminf $\ge\sqrt{\kappa(q)H}$, limsup $\ge\sqrt{4\kappa(q)/\pi}$ | verified (§2, §3) |
| $\kappa(1)=2$, $\kappa(3)=\kappa(9)=1$, $\kappa(7)=2/3$; $\kappa(q)\ge2/q$; minimum mean $>1$ for $q>1$ | verified by hand and for all odd $q<400$ (§2D) |
| Signed gap witness with margin $A2^m>2B_-$ | verified; the margin cannot be lowered by one in general (§2B) |
| Local carry-2 ceiling and the positive-residue cycle model | verified as local statements (§4) |
| Closure of the W1 review findings | verified for F1–F8; F9 remains open (§4) |
| Script receipts | reproduced byte for byte on Windows and Hail (§6) |
| Priority | **undetermined**; the main gap is Dubickas (2019), which I could not reach (§5) |

---

## 1. Audit #1: the strict liminf $\sqrt{\kappa H}$

### 1A. Does the proof assume $S(N)\le c\sqrt N$ at all scales? **No.** It does not need to.

This was the brief's main concern. The proof uses exactly two facts about a sequence $N_k$ with $S(N_k)/\sqrt{N_k}\to M=\liminf S(N)/\sqrt N$:

1. **Sparsity at the single scale $N_k$.** $S(N_k)=O(\sqrt{N_k})$, so $S(N_k)=o(N_k)$.
2. **Every error term in (1) depends only on $S(N_k)$.**
   * Nonpositive cuts number at most $s_1+DS(N)+\epsilon(N+1)$.
   * Odd columns number at most $2S(N)$.
   * The upper-bound slack is $B_+S(N)+1$.
   * The discarded run ends number $O(\#\text{bad}+1)$.

   So (1) holds at scale $N_k$ for **all** $0\le u<v\le N_k$, with one error $\eta_{N_k}N_k$ that is uniform in $u$ and $v$.

Neither monotonicity of $S$ nor any bound on $S(M)$ for $M<N_k$ enters. The measure $\mu_{N_k}$ is built only from $E\cap[1,N_k]$.

### 1B. The interval form of (1) is essential. A cumulative constraint alone stops at $\sqrt\kappa$.

The brief proposed testing monotone $S$ with $(S*S)(t)\ge2t$ on $[0,N]$. That is the cumulative constraint $V(t)\ge\kappa t$. **Under that constraint alone, $\sqrt\kappa$ is sharp at a single scale.** Take the front-loaded block $E=[1,L]$ with $L=\lfloor\sqrt{2N}\rfloor+1$.

| $N$ | $S(N)/\sqrt N$ | $\min_{8\le t\le N}(V(t)-2t)$ | interval deficit $V(N)-V(2L)-2(N-2L)$ |
|---|---|---|---|
| $10^4$ | 1.420000 | 5 | $-19432$ |
| $10^6$ | 1.415000 | 5 | $-1994340$ |
| $10^8$ | 1.414300 | 5 | $-199943428$ |

The minimum is 5 at $t=8$. This follows from the closed form of $V$ for a block, so it is not a sampling artefact.

* The two-jump step function in the brief (an atom of mass at least $\sqrt\kappa$ at $0$, then a second jump at $\theta N$) also satisfies every cumulative constraint.
* Both examples violate the **interval** form (1), since no pair sums fall in $(2L,N]$, respectively in $(0,\theta N)$.

**What W2 actually proves.** W2 proves the interval form. The upper bound
$$
\sum_{u\le k<v-h}\max(T_k,0)\ \le\ A\bigl(V(v)-V(u)\bigr)+B_+S(N)+1
$$
is genuinely local, because a tail $T_k$ with $k\ge u$ contains no column $j\le u$. The lower bound counts good cuts inside $[u,v-h)$. The Fourier step uses $\nu_N((a,b])\ge\kappa(b-a)-\eta_N$ on every subinterval. That is exactly the information the block example lacks, so the argument is not open to this counterexample. The note should say this in one sentence (m4).

### 1C. Line-by-line check of the Fourier step

All lines below were checked with $\kappa$ general.

1. **Mass.** $\mu_N$ puts mass $N^{-1/2}$ at $i/N$ for $i\in E\cap[1,N]$, with total mass $M_N\to M$.
2. **Pair measure.** $\nu_N=\mu_N*\mu_N$ has mass $M_N^2$. For $0\le a<b\le1$,
   $$\nu_N((a,b])=\frac{V(\lfloor bN\rfloor)-V(\lfloor aN\rfloor)}N.$$
   This holds because $i+j\le bN\le N$ forces $i,j<N$. **Correct.**
3. **Interval bound.** By (1), $\nu_N((a,b])\ge\kappa(b-a)-\kappa/N-o(1)$, uniformly. **Correct.**
4. **Retained part.** Take $J=J_N\to\infty$ with $J\eta_N\to0$. Each of the $J$ intervals $((m-1)/J,m/J]$ carries at least $\kappa/J-\eta_N>0$ for large $N$. Retain exactly that much by scaling with a factor in $[0,1]$. The residual $\rho_N\ge0$ has mass $\delta_N=M_N^2-\kappa+J\eta_N\to M^2-\kappa=\delta\ge0$. **Correct.**
5. **Weak limit.** $\int f\,d\sigma_N\to\kappa\int_0^1f$ for continuous $f$. The oscillation error is at most $\omega_f(1/J)(\kappa-J\eta_N)$ and the Riemann-sum error at most $J\eta_N\max|f|$. **Correct.**
6. **Product identity.** $F_N(t)^2=U_N(t)+R_N(t)$ with $F_N(t)=\int e^{it(x-1/2)}d\mu_N$. This is the exact finite identity, since $e^{it(x-1/2)}e^{it(y-1/2)}=e^{it(x+y-1)}$. **Correct.**
7. **Limit function.** $U(t)=\kappa\int_{-1}^0e^{itu}du$ gives $U(2\pi)=0$. Also $U'(2\pi)=i\kappa\int_{-1}^0ue^{2\pi iu}du=i\kappa\cdot\frac1{2\pi i}=\frac\kappa{2\pi}$. I re-derived this by parts and checked it by quadrature: $0.1591549431\ldots=1/(2\pi)$. **Correct.**
8. **Bounds.** $|R_N|\le\delta_N$. $|R_N'|\le\delta_N$, since $\operatorname{supp}\rho_N\subset[0,2]$ and so $|z-1|\le1$. $|F_N'|\le M_N/2$, by centring. $|F_N|^2\le|U_N|+\delta_N$. **All correct.**
9. **Limit inequality.** Differentiate: $2F_NF_N'=U_N'+R_N'$, so $|U_N'|\le M_N\sqrt{|U_N|+\delta_N}+\delta_N$. In the limit,
   $$\frac\kappa{2\pi}\le M\sqrt\delta+\delta.$$
   **Correct.** In particular $\delta>0$.
10. **Solving for $\delta$.** Put $s=\kappa/(2\pi)$ and use $M^2=\kappa+\delta$. If $\delta<s$, squaring $s-\delta\le\sqrt{(\kappa+\delta)\delta}$ gives $s^2\le(\kappa+2s)\delta$. If $\delta\ge s$, the same bound is trivial. Then
    $$\frac{s^2}{\kappa+2s}=\frac{\kappa^2/(4\pi^2)}{\kappa(1+1/\pi)}=\frac{\kappa}{4\pi(\pi+1)}.$$
    I re-derived this and checked it numerically: $0.0384284395892834$ on both sides for $\kappa=2$. **Correct.**

So $M^2\ge\kappa H$. The mechanism is sound: in the ideal case $\mu*\mu=\kappa\,\mathbf 1_{[0,1]}$, the square $\hat\mu^2$ would have a *simple* zero at $2\pi$, which is impossible for a square. The residual $\delta$ measures the cost of avoiding this.

### 1D. Numerical stress test of the relaxed extremal problem

Rescaling to $\kappa=1$ gives a continuous relaxation: minimise $\mu([0,1])$ subject to $(\mu*\mu)((a,b])\ge b-a$ on $[0,1]$. The note proves $\mu([0,1])^2\ge H$. The density $x^{-1/2}/\sqrt\pi$ is feasible with $\mu([0,1])^2=4/\pi\approx1.2732$.

I discretised with atoms $w_i$ at $i/n$ and the grid-interval constraints $\sum_{i+j=m}w_iw_j\ge1/n$ for $1\le m\le n$. I then ran SLSQP from 6 to 61 random and structured starts. The script is in my scratchpad and is not a repository file.

| $n$ | 10 | 16 | 20 | 24 | 32 | 40 | 48 | 80 | 120 |
|---|---|---|---|---|---|---|---|---|---|
| best feasible mass² found | 1.2386 | 1.2517 | 1.2652 | 1.2461 | 1.2493 | 1.2504 | 1.2448 | 1.2529 | 1.2437 |

**I found no feasible measure anywhere near $H$.** Local optima cluster around $1.24$–$1.25$, about $22\%$ above $H$ and slightly below $4/\pi$. This is consistent with the theorem. It also suggests two things, which are numerical observations only (i3):

* $H$ is far from optimal for the relaxed problem.
* No argument that uses only the single-scale interval estimate (1) can exceed roughly $\sqrt{1.245\,\kappa}$, which is about $1.578$ for $\kappa=2$.

---

## 2. Audit #2: general $Ay^2+By+C=0$ with $A=2^vq$ and signed $B$

### 2A. Recursion direction, integrality and parity

$T_{k-1}=\sum_{j\ge k}w_j2^{k-1-j}=\tfrac12(w_k+T_k)$, so $T_k=2T_{k-1}-w_k$ and $T_0=-C$. The recursion runs **forward in $k$**, towards deeper digits. Then $T_k\equiv w_k=Ar_k+Ba_k\pmod 2$. Off-diagonal pairs cancel, so $r_k\equiv[k\in2E]\pmod2$. **Correct.**

My independent code (reviewer-written, no reuse of Astra's functions) computed bits from the closed-form root by `isqrt` and confirmed the dyadic bracket by a sign change of $AX^2+BXQ+CQ^2$. It checked the recursion against exact rational series sums, with an explicit tail bound, at cuts $k\in\{0,1,7,100,777,1500\}$. The nine equations were:

* $9y^2-2$ and $9y^2-3y-1$ (both with $q=9$);
* $7y^2+y-1$; $6y^2+y-3$; $4y^2+y-1$;
* $y^2+2y-1$, and its zero-complement $y^2-4y+2$;
* $y^2-3y+1$; $2y^2-1$.

There were no failures.

The coefficient maps are $P(z+X)\colon(A,B,C)\mapsto(A,B+2Az,C+Bz+Az^2)$ and $X\mapsto1-X\colon(A,B,C)\mapsto(A,-2A-B,A+B+C)$. Both preserve $A$ and primitivity. **Correct.** So both digits share $A$, and hence $\kappa$.

### 2B. Gap witness for arbitrary signed $B$

Suppose $a\in E$, $E\cap(a,b)=\varnothing$, $i\in E$, $i\le b-a-m$ and $a\le k<a+i$.

* **Positive part.** The pair $(a,i)$ gives $r_{a+i}\ge1$ (it is $\ge2$ if $i\ne a$) at column $a+i>k$. Its contribution is at least $A2^{k-a-i}\ge A2^{m}2^{k-b}$. The witness contributes the factor $2^{m}$, not $2^{2m}$: it enters linearly through one cross pair.
* **Negative part.** For $j>k\ge a$, $a_j=1$ forces $j\ge b$. So the negative part is at least $-B_-\sum_{j\ge b}2^{k-j}=-2B_-2^{k-b}$, where the factor 2 is the geometric sum.
* **Conclusion.** $T_k\ge(A2^{b-a-i}-2B_-)2^{k-b}>0$ when $A2^m>2B_-$. The inequality is strict. It is `(A << margin) <= 2*max(-B,0)` in the script, the same convention as the note. **No off-by-one.** For $A=1$ and the $\sqrt2$ complement ($B=-4$) this gives $m=4$, matching W1 Lemma 1.

Exact-rational tests on 1500 random finite configurations ($A\in\{1,2,3,4,6,7,9,12\}$, $B\in[-60,-1]$) checked **11,100 witness triples with 0 failures**.

I also probed the configuration $b-a-i=m-1$, with a run of 60 ones starting at $b$. It produced $T_k\le0$ in 1104 cases. So the margin cannot in general be lowered by one, and the strict threshold is doing real work.

**Coverage.** Ridout gives $s_{j+1}/s_j\to1$, from the odd truncation numerator, error below $2^{1-s_{j+1}}$, and exponent $1+\delta$ against relative jump $1+2\delta$. The uncovered cuts in $[0,N]$ number at most $s_1+DS(N)+\epsilon(N+1)$, with $D=D(\epsilon,y)$ independent of $N$. **Correct**, with the same bookkeeping as W1, which the Sonnet review verified.

### 2C. Doubling-cycle bound and the brief's residue questions

At a good cut ($T_k>0$, $a_k=0$, $r_k$ even), $T_k=2T_{k-1}-Ar_k\equiv2T_{k-1}\pmod{2A}$. This holds at **every** good cut individually, whether or not $k-1$ is good (m3).

Let $k_0$ be the cut before a good run. Then $T_{k_0+j}\equiv2^jT_{k_0}\pmod{2^{v+1}q}$. The two residue questions in the brief resolve as follows.

* **The modulus-$2^v$ question.** For $j\ge v+1$, both sides are divisible by $2^{v+1}$. The $2$-power is extracted by **iterating** the congruence $v+1$ times, which is the transient the note discards. It does not come from a congruence of $w_k$ alone.
* **The residue-$0$ question.** Dividing by $2^{v+1}$ gives $t'_{k_0+j}\equiv2^{j-v-1}T_{k_0}\pmod q$, a doubling orbit in $\mathbb Z/q$. Positivity gives $t'_k\ge1$, hence $t'_k\ge t_k$, where $t_k\in\{1,\dots,q\}$ is the least positive representative. Residue $0$ is represented by $q$, so $T_k\ge2^{v+1}q=2A$ there. This is exactly the note's convention.

Any $\ell$ consecutive terms of a period-$\ell$ orbit sum to $\sum_{t\in O}t\ge\ell\cdot q\kappa/2$. Multiplying by $2^{v+1}$ gives $\ge A\kappa\ell$.

**Run bookkeeping.** In any subinterval, discard the first $v+1$ positions of each run and fewer than $\ell\le q$ final positions. The runs number at most the bad cuts plus one. **Correct**, uniformly over subintervals.

On the actual data I checked, at every good cut after the transient, divisibility by $2^{v+1}$, the bound $T_k\ge2^{v+1}t_k$, and the doubling step $t_k\equiv2t_{k-1}$. **There were 0 violations** in 3,720 orbit checks over the nine equations ($n=1500$). For example, $\sqrt2/3$ had 575 checks and $(1+\sqrt5)/6$ had 537.

### 2D. $\kappa(q)$, including $\kappa(9)$ by hand

The doubling cycles modulo 9 on $\{1,\dots,9\}$ are:

| Cycle | Sum | Mean |
|---|---|---|
| $(1\,2\,4\,8\,7\,5)$ | 27 | $9/2$ |
| $(3\,6)$ | 9 | $9/2$ |
| $(9)$ | 9 | $9$ |

So $\kappa(9)=\frac29\cdot\frac92=1$. **Confirmed.** It beats the elementary $2/A=2/9$ by a factor of $4.5$.

The other quoted values check out: $\kappa(1)=2$, $\kappa(3)=1$, and $\kappa(7)=\frac27\cdot\frac73=\frac23$. My independent table gives:

| $q$ | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 21 | 27 | 81 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $\kappa(q)$ | 2 | 1 | 1 | 2/3 | 1 | 1 | 1 | 1/2 | 2/3 | 1 | 1 |

For all odd $q<400$ I checked that $\kappa(q)\ge2/q$ and that the minimum mean exceeds 1 when $q>1$. **There were no violations.**

The script computes a cycle's $\kappa$-contribution as $2\cdot\#\{\text{wraps}\}/\ell$. This equals $\frac2q\cdot\text{mean}$ because $\sum_Ot=q\cdot\#\{t\in O:2t>q\}$. The script checks this identity (`"wrap sum"`) and I re-derived it (i4).

---

## 3. Interval estimate (1), the global liminf of $V(N)/N$ and the limsup

* **Upper bound.** Each $\max(T_k,0)$ is at most $\sum_{j>k}(Ar_j+B_+a_j)2^{k-j}$. Columns $j\le u$ get weight 0 and columns $u<j\le v$ get weight at most 1. The columns beyond $v$ contribute at most $2^{-h}(A(v+2)+B_+)\le1$, using $\sum_{j>v}j2^{v-j}=v+2$. **Correct.** The script checks a stronger version, with $h=h(v)$ and $B_+(S(v)-S(u))$.
* **(1).** The upper bound together with the run lower bound and $h=O(\log N)$ gives (1) uniformly in $0\le u<v\le N$, on any sequence with $S(N)=o(N)$. **Correct.**
* **Global liminf.** $V(N)\ge S(F)(S(N)-F)$ forces sparsity on any sequence with $V(N)/N$ bounded. Hence $\liminf V(N)/N\ge\kappa$, and $V\le S^2$ gives $\sqrt\kappa$. **Correct.**
* **Limsup.** $V(N)\le\frac\pi4\lambda^2N+O(\sqrt N)$ for $\lambda>\Lambda$. With $V(N)\ge\kappa N-o(N)$ this gives $\Lambda\ge\sqrt{4\kappa/\pi}$. **Correct.** It is the same convolution lemma that the Sonnet review re-derived for W1.
* **Continuous-density remark.** The density $\sqrt{\kappa/\pi}\,x^{-1/2}$ has $f*f\equiv\kappa$, via $\int_0^x u^{-1/2}(x-u)^{-1/2}du=\pi$, and mass $\sqrt{4\kappa N/\pi}$. **Correct.** So the limsup constant is optimal for the relaxation that imposes interval constraints at all scales.

---

## 4. Local carry-2 ceiling and closure of the W1 findings

* **Carry-2 block.** Take $E=\{u\}\cup[w,w+h-1]$ with $u>h$ and $w>3u+2h$. On $[w+u,w+u+h-1]$, only the two orders of $(u,k-u)$ contribute. Block–block sums start at $2w$, which is beyond the window. The diagonal $2u$ and $2E$ avoid the window, and $k\notin E$. So $r_k=2$ and $T_k=2\cdot2-2=2$. **Correct.** The hypothesis $w>3u+2h$ is stronger than needed (harmless). The note properly calls this a local model that represents no quadratic irrational.
* **Positive-residue cycle model.** With $T_k=2^{v+1}t_k$, $(2T_{k-1}-T_k)/A=2(2t_{k-1}-t_k)/q\in\{0,2\}$. **Correct.** The note claims no optimality for actual numbers.

**Closure of the W1 review findings (Sonnet, F1–F9).** I checked the current W1 note and script, whose hash is `f3126f4a…`. That is not the version Sonnet reviewed (`141e0dfd…`).

| Finding | Status |
|---|---|
| F1 | Ridout stated (Lemma 2) |
| F2 | Lemmas 1–5 and the explicit display |
| F3 | Elementary convolution proof (Lemma 5) |
| F4 | "Paper proof" and "External input" separated |
| F5 | 512-bit series enclosure; seeded finite-support test with 3072 triples; `check_cycles` comment "confirms finite-state cycling only" |
| F6 | "To our knowledge … no priority claim" |
| F7 | Remark marked as independent of the proof |
| F8 | Superseded by W2 |
| F9 | **Still open.** Dubickas was unverified by Sonnet and by me (i1) |

---

## 5. Audit #3: literature and priority

| Source | What I accessed | Relevance to the headline |
|---|---|---|
| Vandehey, arXiv:1711.01722 (2017) | Abstract and theorem summary via search results | Ones of $\sqrt2$: liminf $\sqrt2$ (Thm 1.1); limsup $2/\sqrt{2\sqrt2-1}\approx1.479$ (Thm 1.2); suggests $\sqrt{8/\pi}$. **No liminf above $\sqrt2$.** |
| Dubickas, *Appl. Anal. Discrete Math.* 13 (2019) | **Not reachable.** doiserbia refused the connection, the DOI resolver returned 404, and JSTOR showed a bot challenge. | According to W1 (unverified by me): ones of $\sqrt d$, $>\sqrt{2N}-2$ eventually, limsup $\sqrt{8/\pi}$. This would be a liminf of $\sqrt2$, not above it. **This is the main residual priority risk.** |
| Kaneko, *J. Aust. Math. Soc.* 89 (2010) | **Full text read** (Thm 1.1, Lemma 2.3, Remark 3.1, examples $1/\sqrt3$ and $1/\sqrt5$) | Digit changes satisfy $\gamma(\xi,N)\ge(1-\epsilon)(p/(rA_D))^{1/D}N^{1/D}$ when an odd prime $p$ divides $A_D,\dots,A_1$ but not $A_0$, where $r=\operatorname{ord}_p2$. For $9x^2-2$ ($\sqrt2/3$) and $9x^2-3x-1$ ($(1+\sqrt5)/6$): $p=3$, $r=2$, $\tau=1$, so $\gamma\ge(1-\epsilon)\sqrt{N/6}$. Each digit then occurs at least about $0.204\sqrt N$ times. **G2's $\sqrt H\approx1.0096$ per digit is about five times stronger. Kaneko controls transitions, which G2 does not.** Kaneko's $\operatorname{ord}_p2$ is a methodological precedent for doubling modulo an odd divisor. W2 omits it (m1). |
| Bugeaud–Kaneko–Kim, arXiv:2510.17177 (v1 20 Oct 2025, v3 20 Mar 2026) | Abstract | Irrationality exponent against subword complexity: $\limsup p(n)/n\ge4/3$ when the irrationality exponent is 2. **No digit-count theorem; irrelevant to priority.** |
| BBCP (2004), Bugeaud (2012, §8.3), Rivoal (2008) | Not re-opened by me. Statements as summarised in Kaneko's introduction, the W1 note and the Sonnet review. | Ones: $\gtrsim(N/A)^{1/2}$ through the Ridout version. That is constant 1 for monic and $1/\sqrt A$ in general, so $1/3$ for $A=9$. All are below $\sqrt2$. |
| Searches (standard and extended) for any post-2017 improvement of the $\sqrt{2N}$ liminf | Web search | **None found.** The search was not exhaustive, and I did not check citation chains of Vandehey or Dubickas. |

**Conclusion.** In every source I could read, nothing proves $\liminf C_1(N)/\sqrt N>\sqrt2$ for $\sqrt2$ or for any quadratic algebraic integer. The same holds for $C_0$. If correct, as I believe, G1 is to our knowledge the first strict improvement of Vandehey's liminf constant. The note's "Priority is undetermined" is the right stance until Dubickas (2019) and its citing literature are read.

---

## 6. Script audit

| Check | `phase50_b_quadratics_astra.py` (W1) | `phase50_b2_quadratics_general_astra.py` (W2) |
|---|---|---|
| Script SHA-256 | `f3126f4a…85cbf2` (matches W1 note) | `bc0dc471…3057a7` (matches W2 note) |
| Windows, Python 3.13.13, `-B` / `-B -O` | exit 0 / 0; stderr 0 bytes; 206 bytes stdout | exit 0 / 0; stderr 0 bytes; 1065 bytes stdout |
| stdout SHA-256 (both modes, raw bytes via `subprocess`) | `de4868b34a527e0eee107cf25858e1bea7330a4f18b7221c82b46a72b7f56830` ✔ | `94e011debf4ffc2836e11c34298abc3a0715649add024783cc5895a6c17fbbbe` ✔ |
| Hail, Python 3.14.4, source on stdin, `-B` / `-B -O` | exit 0; same hash in both modes ✔ | exit 0; same hash in both modes ✔ |
| AST | 0 `Assert`, 0 float/complex literals, 0 true `Div`, 0 `float()`/`complex()` calls | same; `Fraction` only (exact) |

**Non-circularity.**

* Bits come from `isqrt`. Every dyadic bracket is then re-verified against the surd.
* The recursion-defined tails are compared with directly summed series. They use 512 extra bits and an isolation bound, $2\cdot\text{bound}<\text{scale}$, which I checked is valid.
* Packed squaring cannot carry, since `width` = bit length of $\text{depth}+1$ and every coefficient is at most $\text{depth}+1$.
* The fourth-root-of-unity moment checks are tautological finite identities, as the note says.
* The orbit-mass check verifies the finite consequence of §2C on actual runs.

---

## 7. Independent checks I ran

The code is in my scratchpad. It does not import Astra's scripts and is not a repository file.

1. **Recursion and series.** Nine equations, exact rationals, $n=1500$ with 700 guard bits. No failure.
2. **Orbits.** $2^{v+1}$-divisibility, $T_k\ge2^{v+1}t_k$ and doubling at every good cut after the transient. 3,720 checks with 0 violations.
3. **Signed witness.** 11,100 random triples with 0 failures. The margin $m-1$ fails in 1104 probes.
4. **$\kappa(q)$.** All odd $q<400$.
5. **Algebra.** $s^2/(\kappa+2s)=\kappa/(4\pi(\pi+1))$ and $U'(2\pi)=\kappa/(2\pi)$.
6. **Extremal problems.** The cumulative-only block example (§1B) and the interval-constrained grid optimisation (§1D).
7. **Receipts.** Both scripts in both modes, on Windows and on Hail (§6).

---

## 8. Findings

### Critical
None.

### Major
None.

### Minor

| ID | Finding | Suggested fix |
|---|---|---|
| m1 (literature; fix before registration) | Kaneko (2010), Thm 1.1 and Remark 3.1, applies to both G2 showcase examples ($9x^2-2$ and $9x^2-3x-1$; $p=3$, $r=2$). It gives digit changes $\ge(1-\epsilon)\sqrt{N/6}$, hence each digit $\gtrsim0.204\sqrt N$. Kaneko's use of $\operatorname{ord}_p2$ is a precedent for doubling modulo an odd divisor of the coefficients. W2 cites neither this nor the BBCP/Bugeaud $1/\sqrt A$ comparator for non-monic $A$. | Add a "published comparators for non-monic $A$" sentence giving BBCP/Bugeaud $(N/A)^{1/2}$ and Kaneko's transition bound and hypotheses. State that G2 improves the implied per-digit constants for these examples but gives no transition bound. Cite Kaneko for the mod-$p$ doubling precedent. |
| m2 (notation) | $v$ denotes both the 2-adic valuation of $A$ ("discard the first $v+1$") and the right endpoint in (1) ("$0\le u<v\le N$"). W1 uses $A$ for the zero-position set, while W2 uses $A$ for the leading coefficient. | Rename the endpoint, for example $u<w$, or write the valuation as $\nu$. Add a one-line cross-note notation remark. |
| m3 (wording) | "For even $A$ even this diagonal contribution vanishes" has a doubled word. "On a consecutive run of good cuts, $T_k\equiv2T_{k-1}\pmod{2A}$" undersells the fact that the congruence holds at every good cut individually. | Fix the typo. Say "at every good cut $k$ (whether or not $k-1$ is good)". |
| m4 (exposition of the crucial point) | The note does not say why the interval form of (1) matters. With only $V(t)\ge\kappa t$, the block $E=[1,\lceil\sqrt{\kappa N}\rceil]$ shows $\sqrt\kappa$ is sharp at one scale (§1B). Nor does it say that only $S(N_k)=o(N_k)$ at the chosen scale is used. Readers, and this review's brief, will raise both points. | Add two sentences after (1) or at the start of the strict-improvement section. |
| m5 (status line) | "W2 has received author self-review only" is now out of date. | Link this review. Keep the cross-model disclaimer. |
| m6 (calibration) | Give the numerical size of the gain so that readers do not overread it: $H\approx1.019214$, $\sqrt{2H}\approx1.42774$ against $\sqrt2\approx1.41421$ (+0.96%), and $\sqrt H\approx1.00956$. | Add the decimals to G1 and G2. |

### Informational

| ID | Finding |
|---|---|
| i1 | Dubickas (2019) remains unread by both cross-provider reviewers. W2's "Dubickas's Theorem 3 treats ones of $\sqrt d$" and the W1 constants attributed to it are unverified by any reviewer. Read it, and its citing literature, before any priority wording beyond "undetermined". |
| i2 | G2's limsup and liminf constants for $\kappa<2$ use the Fourier argument verbatim, since the argument only needs (1) with a general $\kappa$. Confirmed. |
| i3 | The relaxed single-scale extremal problem appears to have optimum near $1.245\kappa$ (§1D; local optimisation, not a proof). A sharper test function than $e^{2\pi it}$ could raise $H$ substantially. Any liminf above about $\sqrt{1.245\kappa}$ would need multi-scale or arithmetic input. |
| i4 | The script's `orbit_bounds` returns $\kappa$ directly as $\min 2\cdot\text{wraps}/\ell$, which is not obvious from the note's definition. A one-line comment citing $\sum_Ot=q\cdot\text{wraps}$ would help readers of the certificate. |

---

## 9. Limitations of this review

* **Unread sources.** I could not read Dubickas (2019). I did not re-open BBCP, Bugeaud (2012) or Rivoal (2008) and relied on the W1 note, the Sonnet review and Kaneko's introduction for their statements. For Vandehey I relied on the arXiv abstract and theorem summaries in search results, not a fresh reading of the PDF.
* **Numerics are finite.** The extremal-problem numerics are local optimisation on a coarse grid. They give feasible values, not the true infimum, and they are not a proof of anything.
* **Single AI model.** This is a review by a single AI model of another provider's work. It is not independent human peer review, and the paper proof has no Lean kernel verification.
