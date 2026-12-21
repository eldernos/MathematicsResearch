# Phase 82 · Wave 3 · Fresh combined A+B+C review

Reviewed commit `f5a29c7f59259b4adac17fb0ba454535fa5591bb`, tree `5ded3a30ca125ebf2a4151155c178f1fb136aff5`. Both matched `git rev-parse HEAD 'HEAD^{tree}'` before any edit, and the worktree was clean. This review writes only this file. No child agents, no push.

**Scope and labels.** This is a separate AI review of the A, B and C research notes and of their interfaces. **Cross-model review is not independent human peer review.** Mathematical claims below are **Paper proof** unless marked otherwise. I did not re-run the three Wave 2 Hail replays, and I rely on their recorded receipts. The only computation I ran is a small exact-`Fraction` sanity check of one new inequality (§4.4). It ran on the local Windows Python, **not on Hail**, and I did not commit it. It is a finite check of one finite inequality and establishes no limit. No benchmark status changes. Nothing here bears on the normality of ln 2 or on the all-thin log-star partition problem.

## 0. Verdicts

| Question | Verdict |
| --- | --- |
| Do A, B and C use one construction? | **Yes, verbatim.** The partition law depends only on the width sequence $w_r=\max(1,\lfloor K_r/3\rfloor)$ (§1.1). |
| Do A, B and C share **one** probability-one event? | **Only on a single width sequence.** A holds for every admissible sequence, but the *event* belongs to one law. One sequence satisfying (S) and (S′) exists for every background, so A, B and C-linear share one event there. That sequence loses the sub-*X*/*L* gain on Ψ (§1.3). |
| Does the corrected premise "(S′) on Ψ inherits B's (S)" hold? | **No.** On Ψ with $K_r\asymp L(\ln L)^\theta$, (S) fails by a factor $(\ln L)^\theta\to\infty$, so B as written does not cover that law. Only the B+C stretch can. |
| Noncircularity of A3 and B | **Proved by a DAG (§2).** A3 and B4b are two independent proofs of one fact. Neither is an input to the other. |
| Adversarial controls | **All five behave as required (§3).** |
| B+C nonlinear stretch under (S′) | **PROVED at Paper-proof level.** I found no obstruction and wrote the complete proof in §4. It exists only in this review. No builder note contains it, and no blind reconstruction exists. Costs §6 records it only as a conditional interface. The premise it names, $(\mathrm H_B^{\rm grow})$, is **supplied** by B3 eq. (2). |
| Promotion | A1–A4, B1–B4/B0(1)–(5)(i) and C-linear: **ADMIT WITH SPECIFIED QUALIFIERS**, after listed text repairs (§5). B0(5)(ii) and the stretch: **HOLD OUT** pending a blind reconstruction. |

## 1. Shared law, schedule compatibility, single event

### 1.1 The law is verbatim the same

| Ingredient | A [Independence §1](../../notes/phase82/Independence/README.md) | B [Nonlinear §1](../../notes/phase82/Nonlinear/README.md) | C [Costs §1.1](../../notes/phase82/Costs/README.md) |
| --- | --- | --- | --- |
| Slots and weights | positive odd $m$, $a_m=2/(m3^m)$ | same | same |
| Shell $r$ | $N=3^r$ odd integers $N+2k$ in $[N,3N)$ | same | same |
| Block width | $w_r=\max(1,\lfloor K_r/3\rfloor)$ | $w=\max(1,\lfloor K/3\rfloor)$ | $w_r=\max(1,\lfloor K_r/3\rfloor)$ |
| Full blocks | $q_r=\lfloor N/w_r\rfloor$, independent uniform bijection onto labels $0..w_r-1$ | same | same |
| Remainder | $N-q_rw_r<w_r$ slots, slot $k$ gets label $k$ | labels $0..s_0-1$ in order, even if the whole shell is a remainder | $\lambda(N+2(q_rw_r+k))=k$ |
| Index 1 | label 0 | $\lambda(1)=0$ | $\lambda(1)=0$ |
| Early oversized shells | all labels below $3N$ are $<w_r$ by monotonicity | same, stated | same |

The sums, remainder rule, index-1 rule and independence structure coincide. The *law* is a function of the sequence $(w_r)$ alone. $K_r$ enters only the analysis windows $l_n=B_n-2K$, $u_n=B_n+K$. For a given law, $K_r\in\{3w_r,3w_r+1,3w_r+2\}$ for $w_r\ge2$, so a condition on $K$ is a condition on the law.

### 1.2 What each result needs from the width sequence

| Result | Needs | Fails when |
| --- | --- | --- |
| A1, A2 | infinitely many independent full blocks containing the relevant labels (hence $w_r\to\infty$), block law invariant under the transposition of two labels | never under the LS-29 law |
| A3, A4a, A4c | $w_r$ nondecreasing, $w_r\to\infty$, $w_r^2=o(3^r)$ (Independence §7) | $w_r\asymp\sqrt N$ (checker H.2) |
| A4b(1–2) | A3 | — |
| A4b(3) normality | [LS-29](../../docs/results.md#ls-29) event under (S), or [Costs Thm 3.2](../../notes/phase82/Costs/README.md) under (S′) | neither schedule holds |
| B (as written) | (S): $K\to\infty$, $K\le r/4$, $K(H_r+\log N+1)=o(N)$ | $KH_r\not=o(N)$ |
| C-linear | (S′): $K\to\infty$, $K=o(r)$, $K(H_r+\log N+1)/(N\ln K)\to0$ | $K\ge cL\ln L$ on Ψ |
| LS-29 (Phase 81) | (S) | as B |

A needs nothing beyond $w_r\to\infty$, nondecreasing, $w_r^2=o(N)$. Both (S) and (S′) imply this, since each forces $K_r=O(r)$.

### 1.3 Where (S) and (S′) coincide and differ

* **Joint schedule.** (S)∧(S′) is exactly $\{K\to\infty,\ K=o(r),\ K(H_r+\log N+1)=o(N)\}$, because $K=o(r)$ gives $K\le r/4$ eventually and the (S) entropy clause implies the (S′) entropy clause. It is **always satisfiable**: for any nonempty compact $C$ of upper box dimension zero, $H_r=o(N)$, so $K_r=\max\bigl(3,\lfloor\inf_{s\ge r}\min(\sqrt s,\sqrt{3^s/(H_s+s\ln3+1)})\rfloor\bigr)$ is nondecreasing, tends to ∞, and $K_r(H_r+\ln N+1)\le\sqrt{N(H_r+\ln N+1)}=o(N)$. On this law A, B, C-linear and LS-29 all hold on **one** probability-one event, the countable-or-finite intersection of the separate events for the same $F,C$.
* **Ψ and its relatives.** $H_r=(2\ln2+o(1))N/L(N)$ ([Costs Lemma 4.0](../../notes/phase82/Costs/README.md)). (S) needs $K=o(L)$. The sub-*X*/*L* gain of C uses $K_r=\lfloor L(\ln L)^\theta\rfloor\gg L$. Then B's Azuma exponent $H_r+dw\ln(2H+1)-\varepsilon^2N/(1024K)$ has leading part $\bigl(2\ln2-\varepsilon^2/(1024(\ln L)^\theta)\bigr)N/L>0$. **B's concentration step fails on this law.** On the joint schedule $K=o(L)$, class counts are $\ge X/(9w_{r-1})=\omega(X/L)$, so the gain disappears. Hence **B (or any nonlinear normality) at the sub-*X*/*L* cost on Ψ stands or falls with the §4 stretch.**
* **$C_\gamma$.** $H_r\asymp\sqrt N$. (S) alone allows $K=\lfloor r/4\rfloor$ and cost $\Theta_i(X/\ln X)$. (S′) forces $K=o(r)$ and cost $\omega(X/\ln X)$. So on $C_\gamma$ the law that carries A, B and LS-29 is the (S) law, and C adds nothing. The joint law is strictly more expensive. No B+C combination improves $C_\gamma$.

### 1.4 Corrected statement of one-event compatibility

The packet's phrase "A intersects cleanly with both (S) and (S′) on one event" is accurate for **hypotheses** and inaccurate for **events**. The event $\Omega_A$ is a subset of the probability space of one law. Two different width sequences give two different laws. The correct statements are:

1. **Joint law, any $C$ (no gap).** A, B, C-linear and LS-29 on one event. Cost on Ψ is $\omega(X/L)$.
2. **(S′) law on Ψ-type backgrounds.** A and C-linear on one event, with sub-*X*/*L* cost. B-nonlinear on that event **iff** the §4 stretch holds.
3. **(S) law with $K=\lfloor r/4\rfloor$.** A, B and LS-29 on one event. C does not apply. On $C_\gamma$ this is the best law.
4. **A4b(3)** (absolute normality of the path family) cites LS-29 under (S). On a (S′) law cite Costs Thm 3.2 instead. Independence A4b's text names only LS-29.

All countable intersections use one fixed field $F\ni\ell$ and one fixed $C$. B and A are stated over $F'=F(\ell)$ and $F\ni\ell$, which agree. The intersection is over bases $b$, frequencies $h$, strata $(H,u,v,\eta)$, polynomials over $F$ and rational tolerances. Every index set is countable and fixed before the draw.

## 2. Noncircularity: A3 and B

### 2.1 Dependency DAG

```mermaid
flowchart TD
  L0["LS-29 law (one width sequence); no normality"]
  A0["A0 binary uniqueness (deterministic)"]
  A1["A1 proper unions transcendental"]
  A2p["A2 product parametrization: pair plus fair bit"]
  A3["A3 buffered orientation count, minimal degree. ZERO normality"]
  TDA["trdeg over F' of F'(X) = dim_Q V; ideal generated by affine forms"]
  A4["A4a, A4b(1-2), A4c"]
  B2["B2 frozen Taylor (deterministic)"]
  B3a["B3 real-frequency mesh (LS-28 s3 extended)"]
  B3b["B3 sampling: eta/4 rule (LS-29 s3)"]
  B4a["B4a concentration on all deterministic restrictions; no gate"]
  B1["B1 regular-point implication (pathwise)"]
  B4b["B4b degree descent at y=0. ZERO A3"]
  TDB["trdeg over F of F(X) = dim V"]
  B0["B0(1)-(5)"]
  NORM["LS-29 event, or Costs Thm 3.2 under S'"]
  L0 --> A0 --> A1
  A0 --> A2p
  L0 --> A2p --> A3
  A0 --> A3
  A3 --> TDA --> A4
  L0 --> B2 --> B1
  L0 --> B3a --> B1
  B3b --> B1
  B4a --> B1
  B1 --> B4b --> TDB --> B0
  NORM -.->|only A4b(3)| A4
  TDA -.->|alternative to descent: NOT USED| B4b
  TDB -.->|NOT USED as input to A3| A3
```

```text
LS-29 law (no normality)
 ├─ A0 ──┬─ A1
 │       ├─ A2 pair+bit ──┐
 │       └────────────────┴─ A3 ─> trdeg_{F'} = dim V ─> A4a, A4b(1-2), A4c
 │
 ├─ B2 (Taylor) ─┐
 ├─ B3 mesh ─────┼─ B4a (Azuma on restrictions) ─> B1 (pathwise) ─> B4b descent at y=0 ─> trdeg_F = dim V ─> B0(1)-(5)
 └─ B3 sampling ─┘

 dashed, unused: A3-result -> B4b (alternative);  B4b-result -> A3 (forbidden)
 external to both: LS-29 event (or Costs 3.2) -> A4b(3) only
```

### 2.2 Ledger of inputs

| Node | Inputs actually used | Normality input |
| --- | --- | --- |
| A0 | $a_{m+2}<a_m/9$ | none |
| A1 | A0, placement bound $s(w-s)/(w(w-1))\le\frac12$, countable union over $(z,u,v)$ | none |
| A2 | A0, product parametrization of the block law, Fubini induction | none |
| A3 | A0 on orientation sets, A2's independent bits, $w_r^2=o(N)$, MVT, minimal degree | none |
| A4a, A4c | A3 | none (Lindemann external, only for degrees over ℚ) |
| A4b(1–2) | A3, A0, compactness | none |
| A4b(3) | LS-29 (or Costs 3.2) | yes, Phase 81 or C |
| B2 | $a_m$ tails, convex box | none |
| B3a | deterministic mesh | none |
| B3b | LS-29 §3 sampling, η/4 pigeonhole | none |
| B4a | Azuma (Zhao), B2, B3, all deterministic restrictions | none |
| B1 | B2–B4a, pathwise gate transfer | the conclusion |
| B4b | B1 at $y=0$, least-degree relation | uses B1 only |

**Topological order.** L0 < A0 < {A1, A2p} < A3 < A4. In parallel L0 < B2, B3a, B3b < B4a < B1 < B4b < B0. The graph is acyclic. The only node with two parents is the *fact* $\operatorname{trdeg}=\dim V$, reached once through A3 over $F'$ and once through B4b over $F\ni\ell$. This agrees with [B-independent §6.4](B-independent.md) and the note in B-review §1.5.

### 2.3 Both paths are valid, noncircular, and share one event

* **Path A.** [A-review](A-review.md) ACCEPT (A3 with minor revisions). The proof uses no normality statement. Step (4) charges the restriction count $(2H+1)^{dw_r}$ only after the fixed-restriction bound $2^{-n_r}$.
* **Path B.** [B-review](B-review.md) ACCEPT. The gate $|\nabla P(X)\cdot(v_u-v_v)|\ge\eta$ is never conditioned on. Concentration is proved for all deterministic restrictions, and the gate enters only through the $\mathcal F_{N-1}$-measurable frozen slope. A3 does not appear in B1–B4.
* **One event.** The A and B events are probability-one subsets of the same probability space once the width sequence, $F$ and $C$ agree, so their intersection has probability one. Neither event is defined from the other.
* **Rules for the manuscript.** Cite A3 and B4b as two independent proofs of the rank formula. Do not use A3 inside B and B inside A3. A4c may feed B as an optional alternative to descent. If it does, B's descent paragraph is not used.

## 3. Mandatory adversarial controls

| Control | Test | Result |
| --- | --- | --- |
| (1) Field chosen after the partition | $F=\mathbb Q(W_0)$ makes $x-W_0$ a nonzero polynomial vanishing at $W_0$. | **Fails, as it must.** Every event is a countable union indexed by data fixed before the draw. B §7 adds: adjoining $W_0$ breaks nonconstancy, and an adaptive $C=\{-W_0\}$ gives $0$. Excluded by quantifier order, stated in [Independence §1](../../notes/phase82/Independence/README.md). |
| (2) Constant patterns | Constant columns give $\rho=0$ and $X=\ell v_0\in F^d$. A polynomial constant on $A=\ell v_0+V$ gives a constant in $F$. The exhaustive pair gives $x_1+x_2\equiv\ell$. | **Excluded, no converse claim.** A3 gives $\operatorname{trdeg}=0$. B0(3) requires nonconstancy on $A$. $P(x_1,x_2)=x_1+x_2$ is the diagonal that tests ℓ and remains open. $x_1x_2$ restricts nonconstantly and is covered. |
| (3) Adaptive label choices | Columns, $H$, pair $(u,v)$, $\eta$ and the polynomial chosen after $\omega$. | **Covered.** B4a: every deterministic restriction of the columns to $[0,w_r)$, cost $dw_r\ln(2H+1)$, charged after the fixed-restriction bound. A3 step (4): $(2H+1)^{dw_r}2^{-n_r}\to0$, with $n_r=\lfloor(N+1)/(2w_r)\rfloor$. Columns at labels $\ge w_r$ never enter a shell-$r$ truncation. Late-born singletons obstruct only *uniform rates* (B §5), which neither package claims. |
| (4) Derivative zeros | Critical points of $P$ at the realized $X$, e.g. $z(\ell-z)$ at $z=\ell/2$. | **Excluded.** B4b: a least-degree relation has a nonzero formal partial, nonzero at $t$ by minimality, so regular at $y=0$. A3 step (5) gives the same. For $z(\ell-z)$ no proper union equals $\ell/2$, deterministically: $a_1=2/3>\ell/2\approx0.3466$ and $\ell-2/3\approx0.0265<\ell/2$, so index 1 decides the side. Singular directions exist (checker G.8) and are removed by minimal degree. |
| (5) Uniform translations versus algebraic conclusions | $y\in C_0$ against $\operatorname{trdeg}$ of $X$. | **Distinct.** Weyl cancellation is uniform in $y\in C_0$ on each fixed stratum. The algebraic conclusions concern $X$ over $F$ (or $F(C)$ in B0(5)(ii)). A transcendental $y$ can cancel: $y=-W_0+1\in C$ gives $y+W_0=1$. This is excluded only because $C$ is fixed first and B0 proves normality for **every** $y\in C_0$, which forces $y+P(X)\ne-P(X)+\mathbb Q$ a.s. Normality does **not** give transcendence of $y+P(X)$, since algebraic irrationals are not known non-normal. Do not claim it. For $C=[0,1]$, $W_0\in F(C)$ kills B0(5)(ii), and (S) fails there ($H_r\asymp N$). |

## 4. The B+C nonlinear stretch under (S′)

### 4.1 Statement

Fix $F\ni\ell$ countable, a compact $C$ of upper box dimension zero, $C_0=C\cup\{0\}$ and a schedule (S′). Then on one probability-one event, for all $d,H$, all post-selected columns $v_i\in[-H,H]^d$ and all $P\in F[x]$, the **regular-point implication B1 holds**: if $|\nabla P(X)\cdot(v_u-v_v)|\ge\eta>0$ then $y+P(X)$ is absolutely normal for all $y\in C_0$, uniformly on the stratum. B4b, B0(1)–(4) and B0(5)(i)–(ii) then follow **pathwise, unchanged**, because they use only the B1 implication and countable data. Corollary: on Ψ, $\Psi^{\rm co}$ and their union with $K_r=\lfloor L(\ln L)^\theta\rfloor$ the full A and B conclusions hold at $\sup_id_{D_i}(X)=O(X/(L(\ln L)^\theta))$.

### 4.2 Proof (all steps checked)

Notation: $R=X_{N-1}\in\mathcal F_{N-1}$, $g=\nabla P(R)$, $B=H\sqrt d$, $G,T$ gradient and Hessian bounds on the box $[-H\ell,H\ell]^d$. Fix $(b,h,H,P,u,v,\eta,\varepsilon)$ and a deterministic restriction $\bar c=(v_i)_{i<w}$.

**S1. Frozen atoms.** Let $\mathcal A\in\mathcal F_{N-1}$ be the event $|g\cdot(v_u-v_v)|\ge\eta/2$. This is $\mathcal F_{N-1}$-measurable, and the true gate implies it eventually (B2: $\|X-R\|\le3B3^{-N}/N$, so the slope moves by $\le 2BT\|X-R\|$). **Never condition on the future gate.** On $\mathcal A$ pick the modal integer column $c$ (multiplicity $f\ge w/(2H+1)^d$) and the first $i_*\in\{u,v\}$ with $|g\cdot(v_{i_*}-c)|\ge\eta/4$ (triangle inequality, Lean `projected_label_gap`). Both depend on $(\bar c,R)$ only.

**S2. Common-block subtraction.** Take a complete chunk $P$, $n,n+j\in P$, and $\mathcal G_{-J_n}=\sigma(\mathcal F_{l_p},\pi_\beta:\beta\ne J_n)$. By Costs (2.7), $J_n\subseteq(l_p,u_n]\subseteq(l_p,u_{n+j}]$, so $\pi_{J_n}\perp\mathcal G_{-J_n}$ and the *same* increment $\Delta=\sum_{m\in J_n}a_mv_{\pi^{-1}(m)}$ sits in both truncations: $X_{u_n}=Y_1+\Delta$, $X_{u_{n+j}}=Y_2+\Delta$ with $Y_1,Y_2\in\mathcal G_{-J_n}$. The scaled exponentials $e(hb^nP(Y_1))$ and $e(-hb^{n+j}P(Y_2))$ are $\mathcal G_{-J_n}$-measurable unit phases. **Answer to item 1: yes.** This is the Costs §6.2 mechanism, and it is correct because the intercepts are *exact* functions of the other blocks.

**S3. Two linearizations at the later observation.** $\|Y_i-R\|\le6B3^{-N}/N$ and $\|\Delta\|\le3B3^{-N}/N$ by absolute tails (all slots $\ge N$), and $b^n\|\Delta\|\le9B9^K$ (B2). For $i=1,2$:
$$b^{n+(i-1)j}\bigl|P(Y_i+\Delta)-P(Y_i)-g\cdot\Delta\bigr|\le b^{(i-1)j}(b^n\|\Delta\|)\,T(\|Y_i-R\|+\|\Delta\|/2)\le 68\,TB^2\,b^{j}\,9^K\,\frac{3^{-N}}N .$$
Hence the phase error is $O_{P,d,H,h}(3^{-N}b^K9^K)=O(3^{-N/2})$ once $b^K9^K\le\sqrt N$, which holds eventually under $K=o(r)$ (Costs (3.3)). **Answer to item 2: holds.** The inflation $b^j$ multiplies only the two small factors. The first-order term $g\cdot\Delta$ is retained exactly, not absorbed. See §4.5 for a misprint in Costs §6.3.

**S4. Effective frequency.** After S2–S3,
$$\Bigl|\mathbb E\bigl[Z_n\overline{Z_{n+j}}\mid\mathcal G_{-J_n}\bigr]\Bigr|\le\Bigl|\mathbb E_{\pi_{J_n}}\,e\Bigl(h(b^n-b^{n+j})\textstyle\sum_{m\in J_n}a_m\,g\cdot v_{\pi^{-1}(m)}\Bigr)\Bigr|+O(3^{-N/2}).$$
Apply the η/4 sampling step of [B §4](../../notes/phase82/Nonlinear/README.md) with outside-position exposure, average back over the exposure **before** the modulus, and use $\mathbb E_S|s^{-1}\sum z_m|^2=|\mu|^2+\frac{w-s}{s(w-1)}(1-|\mu|^2)\le|\mu|^2+1/s$. The frequency is
$$\xi_{j}=h(1-b^j)\,g\cdot(v_{i_*}-c),\qquad |\xi_j|\ge|h|(b^j-1)\tfrac\eta4\ge\tfrac{|h|\eta}4=:\delta_0 ,$$
since $b\ge2$, $j\ge1$ give $b^j-1\ge1$, and $|\xi_j|\le|h|b^j\cdot2BG$, so $|\xi_j|9^K\le C\,b^K9^K\le\sqrt N$ eventually. **Answer to item 3: correct, including the fixed lower cutoff $\delta_0$.** The slope $g$ is constant across the shell on each $\mathcal F_{N-1}$-atom, so $\xi_j$ is a *fixed* real frequency for every $n$ in the shell. The witness $i_*$ and the mode $c$ depend on $(\bar c,R)$, never on the unexposed $\pi_{J_n}$. **Answer to item 5(a): no.** Conditionally on $\mathcal F_{l_p}$ the loss is $\sqrt{(2H+1)^d/w}$.

**S5. Lag-wise summation using B3 (2).** B3 eq. (2) states $\sup_{|\xi|\ge\delta,\ |\xi|9^K\le C_*\sqrt N}\sum_n|M_n(\xi)|\ll_{b,\delta,C_*}NK^{-1/8}$, with the supremum **outside** the sum. Use $\delta=\delta_0$, $C_*=1$. Define on each atom the list $\mathcal W(R)=\{w'\in[-2H,2H]^d\cap\mathbb Z^d:|g\cdot w'|\ge\eta/4\}$ ($\mathcal F_{N-1}$-measurable, size $\le(4H+1)^d$) and
$$V_P^{\rm nl}(g)=\frac1K+\sqrt{\frac{(2H+1)^d}{w}}+\frac2{K^2}\sum_{j=1}^{K-1}\sum_{w'\in\mathcal W(R)}\ \sum_{n,n+j\in P}\bigl|M_n(h(1-b^j)g\cdot w')\bigr|+O(3^{-N/2}).$$
Chunks are disjoint, so each start is the earlier index of at most one pair per lag. Sum **for each lag and each $w'$ first**, then apply (2) once per $(j,w')$:
$$\sum_PV_P^{\rm nl}(g)\ll_{b,\eta,d,H,h}\frac NK K^{-1/8},\qquad\sum_P\sqrt{V_P^{\rm nl}(g)}\ll\frac NK K^{-1/16},$$
exactly the linear bounds (3.4), with the same constants up to $(4H+1)^d$. **Answer to item 4 (uniformity on an atom): yes.** (2) holds for *every* $\xi$ in the allowed range with an implied constant independent of $\xi$, and the frequency does not vary with $n$. This is the property B3 was built to give. A compact-range $o(N)$ statement alone would **not** suffice (Costs §6.5 states this correctly).

**S6. Exponential moments conditionally on $\mathcal F_{N-1}$.** $Y_P=K^{-1}|\sum_{n\in P}Z_n^{\rm tr}|\in[0,1]$. On $\mathcal A$, $\mathbb E[Y_P\mid\mathcal F_{l_p}]\le\sqrt{V_P^{\rm nl}(g)}$ with $V_P^{\rm nl}$ $\mathcal F_{N-1}\subseteq\mathcal F_{l_p}$-measurable. The chord bound and the nine-progression nesting $\mathcal F_{u_{\rm last}(P_c)}\subseteq\mathcal F_{l_{p_{c+9}}}$ pull the factor out step by step, conditionally on $\mathcal F_{N-1}$. With $\lambda=\frac1{32}\ln K$:
$$\mathbb P\bigl(\exists y',\bar c:\ \mathbf 1_{\mathcal A(\bar c)}K\textstyle\sum_PY_P>\varepsilon N\mid\mathcal F_{N-1}\bigr)\le9\exp\Bigl(H_r+dw\ln(2H+1)-\frac{\varepsilon N\ln K}{288K}+O\bigl(\tfrac NK K^{-1/32}\bigr)\Bigr).$$
The union over net points and restrictions is taken **after** conditioning, so no union over slopes, atoms, $\eta$ or pairs is needed. The right side does not depend on the atom. (S′) makes it summable exactly as in Costs Step 3, since $dw\ln(2H+1)=o(\ln N)$. On Ψ the exponent is $\bigl(2\ln2-\varepsilon(\ln L)^{1-\theta}/288+o(1)\bigr)N/L\to-\infty\cdot N/L$.

**S7. Pathwise passage.** Because $Y_P\ge0$, all prefixes and the last incomplete chunk cost at most $\varepsilon N+K-1$, as in (3.8). Restore: net Lipschitz $O(3^{-N})$, truncation $b^n|P(X)-P(X_{u_n})|\le9GB3^{-K}$ (own cut of each observation, no $b^j$ inflation: item 5(b)), dropped starts $O(r+K+w)$. On the event, any sequence passing the *true* gate passes some rational frozen gate for all late shells, so B1 follows. **Answer to item 4 (closure):** yes, under (S′).

**S8. Descent and the rest.** B4b is pathwise: a least-degree relation over $F$ (or $F(C)$) has a nonzero partial at the point, lifts to $P_Q\in F[x]$ regular at $X$, and B1 at $y=0\in C_0$ would make $0$ normal. This uses **no A3**. A3 also holds on the same law ($w_r^2=o(N)$), so both routes are available and consistent. **Answer to item 4 (final clause): yes.** For B0(5)(ii), $(j+1)K H_r/(N\ln K)\to0$ for each fixed template, so $F(C)$ transfers. This answers the prompt's $(j+1)H_r$ query: **yes**.

### 4.3 Item-by-item answers

| Item | Verdict |
| --- | --- |
| 1. $\mathcal G_{-J_n}$ conditioning makes both intercepts unit phases | **Yes.** |
| 2. Phase error at observation $n+j$ | **Holds**, $O(3^{-N}b^K9^K)\le O(3^{-N/2})$ (with the correct derivation, §4.5). |
| 3. $|\xi|\ge\delta_0=|h|\eta/4$ and $|\xi|9^K\le\sqrt N$ | **Yes.** |
| 4. B3 (2) uniform on an atom, lag-first summation, exponential iteration, descent | **Yes.** |
| 5. Subtle failures | None found (§4.4). |
| 6. Verdict | **PROVED** (Paper proof). |

### 4.4 Attempted failure modes and results

* **Dependence of $i_*$ on $\pi_{J_n}$.** No. Fixed by $(\bar c,R)$ before exposure.
* **Inflation of the tail by $b^j$.** No. $Z_{n+j}$ truncates at $u_{n+j}$, and its own tail costs $9GB3^{-K}$.
* **A random intercept absorbed into a deterministic phase.** No. $P(Y_i)$ is exact and $\mathcal G_{-J_n}$-measurable. The *linear term in $\Delta$ alone* is kept in the phase.
* **Blocks straddling $l_{n+j}$.** Irrelevant: no lower cut enters, only $(2.7)$. This is the Costs Prop. 2.2 point.
* **Atoms failing the frozen gate.** Excluded by an $\mathcal F_{N-1}$-measurable indicator, not by conditioning on the future.
* **Slope zero or sign-changing.** The gate rules out zero projected gap. A critical point of $P$ is handled by descent, not here.
* **Union cost.** $H_r+dw\ln(2H+1)$ only. $|\mathcal A|$-many atoms are never union-bounded.
* **Finite check (local, not Hail, not committed).** Exact `Fraction` arithmetic, cubic $P(x_1,x_2)=x_1^2x_2+3x_1x_2-2x_2^2+x_1^3$, columns in $\{(1,0),(0,1),(1,1),(-1,1)\}$, $H=1$, $d=2$, random block permutations. For 15,933 retained pairs $(n,j)$ with $(b,r,K)\in\{(2,4,6),(3,4,6),(5,4,6),(2,4,9),(2,5,9)\}$ the scaled later-observation error $b^{n+j}|P(Y_2+\Delta)-P(Y_2)-g\cdot\Delta|$ stayed below $51\cdot b^j9^K3^{-N}/N$, with the maximum ratio **not growing** between $K=6$ and $K=9$ or between $r=4$ and $r=5$. This is consistent with S3. It is outside the eventual size regime and proves no limit.

### 4.5 Corrections to the existing record

1. **Costs §6.3 misprint.** The displayed chain "$\ll3^{-N}b^j9^{K}+b^{-n}b^j9^{2K}\ll3^{-N}b^K9^K$" is false as written. At the first starts of the shell $b^{-n}\approx3^{-N}$, so the second term exceeds $3^{-N}b^K9^K$ by a factor of order $9^K/b$. The conclusion survives and the correct bound is S3: use $\|\Delta\|\le3B3^{-N}/N$ (an absolute tail from $l_n\ge N$) in the quadratic term. State the constant as $\ll_{P,d,H}3^{-N}b^{j}9^K$.
2. **Costs §6 status.** It should read "Proved (paper proof, [this review §4])" only after a builder writes §4 into the note and a *blind* reviewer reconstructs it. Until then it stays "Interface recorded".
3. **B3 (2) is the premise.** $(\mathrm H_B^{\rm grow})$ is *exactly* B3 eq. (2) with $\delta=|h|\eta/4$, $C_*=1$, $\kappa=\frac18$. B-review ACCEPT WITH MINOR REVISIONS covers it. Costs §6.5 should cite B §3 eq. (2) rather than "once B stabilizes".

### 4.6 Verdict

**PROVED (Paper proof).** I found no obstruction. The proof assembles three accepted ingredients (B2 deterministic Taylor, B3 growing-range mesh and η/4 sampling, C2 conditional exponential moments) with one genuinely new interface check, S2–S3. The interface check is elementary. The status is limited by evidence, not by a gap:

* the full argument appears **only in this review**, and I cannot count as its own independent reconstruction;
* B3 (2) rests on the LS-28 §3 mesh, which has cross-model review only. B-independent named it the strongest single objection;
* no Lean coverage beyond the finite lemmas in `Phase82Extensions` (`frozen_taylor`, `projected_label_gap`, `exists_column_mode`, `chunk_normSq_lag_sum`, `prefix_norm_le_complete_chunks`).

What the stretch does **not** do: it does not settle the all-thin log-star problem $\mathcal T$, does not improve $C_\gamma$ (§1.3), does not touch ℓ, and does not transfer to an unrelated compact set $C'$ without $K H'_r$ control. Under (S′) the sub-*X*/*L* class counts remain $\omega(X/(L\ln L))$ as a method floor (Costs Prop. 4.2).

## 5. G4 promotion matrix

Rules applied: [phase82-manuscript.md §G4](../../docs/phase82-manuscript.md). "Promote only after independent reconstruction, substantive repairs and review of the combined implication." This review is the combined-implication review. **Text repairs listed below were still unapplied at the reviewed SHA** (I checked the live notes). Every ADMIT is conditional on those repairs being present at the revision the editor imports.

| Result | Independent reconstruction | Review | Recommendation | Maximum claim and qualifiers |
| --- | --- | --- | --- | --- |
| **A1** | A-independent PROVED | ACCEPT | **ADMIT** | Scalar transcendence of every nonempty proper union over a countable field fixed before the draw, and avoidance of any prescribed countable target set. Existential, noncomputable. Excludes empty and full unions. Cite Lindemann only for the value ℓ over ℚ. |
| **A2** | A-independent PROVED | ACCEPT WITH MINOR | **ADMIT WITH SPECIFIED QUALIFIERS** | Algebraic independence of the sequence $(W_i)$ over $F'=F(\ell)$. **Repair first:** Independence §4 "Compatibility" still says the tail is *not* in the field generated by $(W_i)_{i\in T}$. A-review shows it **is** in $F'(W_T)$, since it equals $\sum_{i\in T}W_i$. Delete that sentence and say that the identity uses infinitely many coordinates. |
| **A3** | A-independent PROVED | ACCEPT WITH MINOR | **ADMIT WITH SPECIFIED QUALIFIERS** | $\operatorname{trdeg}_{F'}F'(X)=\dim_{\mathbb Q}V$ for every bounded pattern tuple chosen after the partition. Relation ideal generated by the affine forms. Hypothesis $w_r$ nondecreasing, $w_r\to\infty$, $w_r^2=o(3^r)$. Over $F$ without ℓ state the dichotomy. **Repairs:** §5.2(3) "about 64 times" applies to the terminal adjacent pair only (A-review stress test, two hits); §10 must count finite restrictions in the pattern-dependence accounting. State the explicit relations of exhaustive unions (G4 row). |
| **A4a** | A3 consequence | ACCEPT | **ADMIT WITH SPECIFIED QUALIFIERS** | Degrees $1$ and $d-1$ over $F'$. Over ℚ they use Lindemann (**External input**). Parts must be nonempty. Do not confuse with linear rank over ℚ. |
| **A4b** | A-independent PROVED | ACCEPT WITH MINOR | **ADMIT WITH SPECIFIED QUALIFIERS** | Perfect Cantor-embedded path family, independent over $F'$, normal on the LS-29 event. **Repairs:** credit the same-partition *existential* corollary to LS-29 plus Mycielski (1964 Thm 1) per [Priority](../../notes/phase82/Priority/README.md); cite Costs 3.2 for normality on an (S′) law. Priority for the path-family rank classification is unestablished. |
| **A4c** | A3 consequence | ACCEPT | **ADMIT** (as a lemma inside A3's section) | Arithmetic only: nonconstant restriction gives a transcendental value and a nonzero tangent derivative along an actual column difference. No digit conclusion. |
| **B1–B4, B0(1)–(4)** | B-independent "Holds" | ACCEPT WITH MINOR | **ADMIT WITH SPECIFIED QUALIFIERS** | Under (S) only: $y+P(X)$ absolutely normal for all $y\in C_0$ and all $P\in F[x]$ nonconstant on $A=\ell v_0+V$, $F\ni\ell$ countable. Joint tuples need every nonzero integer combination nonconstant on $A$ (Kuipers–Niederreiter, **External input**). Label **Paper proof**, with Lean coverage of finite lemmas only. **Repairs:** B §3 line 157 add "eventually (once $9^K\le\sqrt N$)"; §8 replace `import Mathlib` by the targeted import. State the dependence on the LS-28 §3 mesh. |
| **B0(5)(i)** rational off poles | B-independent: route sketched, Open | ACCEPT | **ADMIT WITH SPECIFIED QUALIFIERS** | Short algebraic lemma (UFD) plus Hermite cutoff (`hermite_boundary` kernel-checked). Require $Q|_A\not\equiv0$ and $P/Q|_A$ nonconstant. No uniformity as the distance to a pole goes to zero. |
| **B0(5)(ii)** $F\to F(C)$ | none (blind run left it Open) | ACCEPT WITH MINOR | **HOLD OUT** | The countable-template and product-net argument looks right to me (§2.2 of B-review, and my check of the cost $(j+1)H_r$ in §4.2 S8). It is the only extension with an uncountable field. G4 requires independent reconstruction. Keep as a phase note. Promote to ADMIT WITH QUALIFIERS after a blind reconstruction of §7 and of the descent over $F(C)$. Apply the $j=0$ padding and denominator-clearing repairs. |
| **C linear under (S′)** (C1, C2, Thm 3.2, Thm 4.1 for fixed $0<\theta<1$ on Ψ, Ψ^co, union) | C builder only | C-review REVISE; repaired in Wave 3 | **ADMIT WITH SPECIFIED QUALIFIERS** | Only the proven schedule, three backgrounds and bounds, **same permutation law**. Class count $\Theta_i(X/(L(\ln L)^\theta))=o(X/L)$. **Condition:** no recheck report of the Wave 3 repairs exists in `reviews/phase82/`. I verified that the repairs named in C-review appear in the text, but G4 asks for review of substantive repairs. Commission a short recheck before import. Keep Prop. 2.2 (overlap tables), the general-ψ family with its $o(\ln t)$ criterion, and the θ=1 and $C_\gamma$ method floors as remarks marked *construction-specific*. |
| **B+C nonlinear stretch** | none | this review only | **HOLD OUT** | PROVED here (§4) but not written by a builder and not independently reconstructed. G4: "a nonlinear extension at that cost needs a separate check." Preserve as a phase note. Promotion needs (a) a builder write-up of §4 incl. the S3 correction, (b) a blind reconstruction by a different family, (c) a statement of exactly which input is B3 eq. (2). |
| **Combined one-event corollary (joint schedule)** | this review §1.3 | this review | **ADMIT WITH SPECIFIED QUALIFIERS** | A, B and C-linear on one event for the schedule (S)∧(S′). State that cost on Ψ is only $\omega(X/L)$ there. Do **not** state a combined sub-*X*/*L* nonlinear claim. |
| **A4d** effectivity | — | ACCEPT | **ADMIT as a remark** | Existential only. No computable partition. Open. |

**Evidence labels for the manuscript.** A and B are **Paper proof** (finite lemmas Lean-supported in `Phase82Extensions`, 20 declarations, axiom set `propext, Classical.choice, Quot.sound` per [G3c](G3c-lean-review.md)). C-linear is **Lean-supported paper proof** where the C-note says so. The stretch is **Paper proof (this review only)** and must stay out of the title, abstract and theorem list.

## 6. Open items for the coordinator

1. Apply the A repairs (§4 sentence; §5.2(3); §10; §8 priority credit) and B repairs (line 157; §7 $j=0$ and denominators; §8 import).
2. Correct Costs §6.3 and §6 status wording; add the B3 (2) citation.
3. Commission (i) a recheck of the repaired C note, (ii) a blind reconstruction of the stretch, (iii) a blind reconstruction of B0(5)(ii).
4. Record in the claim ledger that A4b(3) depends on the schedule through LS-29 or Costs 3.2.

Reviewed SHA `f5a29c7f59259b4adac17fb0ba454535fa5591bb`. Cross-model review is not independent human peer review. Finite checks prove finite facts only.
