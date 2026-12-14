# R4 · Candidate F · Peeling the initial offset at Padé coincidences

Phase 67 R4 worker note, 13 December 2026. **Revised after review.** Read [the unconditional period proof](Canonical.md) before ??4?5. This is internal AI work. Cross-model review is not independent human peer review.

**Answer first.** Candidate F is **repaired and accepted as a reduction**. It does **not** lower the unconditional $O_b(\log^2 X)$ count for $e$. Three things are proved on paper (§§2–5), with finite certificates (§7):

1. **Exact first offset (all bases).** At an earliest witness whose reduced nearest fraction is a Padé fraction $E_t/Q_t$, the first offset is forced: $i=\iota_b(t)$, the least $i$ with $b^i$ divisible by the $b$-supported part of $Q_t$. If no prime of $b$ divides any $Q_t$ (every $b$ built from 2, 3, 5, 17, 19, …), then $i=0$ and $b^j-1=gQ_t$. For a prime base $b$, $i=v_b(Q_t)$ and $b\nmid g$.
2. **One candidate per Padé index.** When $Q_t$'s $b$-free part exceeds the cofactor bound, the second offset is also forced: $j=\iota_b(t)+\operatorname{ord}_{Q'_t}(b)$.
3. **Two-sided reduction.** At $K=0$, $E_b(X,0)$ equals the sum over the $9/8$-intervals of the largest *canonical-coincidence* overshoot, up to a factor of two and an $O_b(\log X)$ error. So $E_b(X,0)=o(\log^2X)$ holds **if and only if** that arithmetic sum is $o(\log^2X)$. A sufficient condition is that fewer than $o(\log X)$ indices $t$ with $j_t\le X$ have a canonical coincidence. Finitely many would give $O_b(\log X)$.

The missing implication is therefore a precise number-theoretic statement. We need near-minimal multiplicative order of $b$ modulo the actual Padé denominators to be rare (§6). Heuristically there are only finitely many such $t$. Finite certificate: for $2\le b\le16$, $K\le2$ and $3\le t<1500$, there are none (§7). No proof of rarity is offered. The Phase 66 logarithm-squared control, with its copy length shortened by $\log_b\log s+O_b(1)$, satisfies every word-level consequence used here (§6). So the fallback $O_b(\log^2(2X))$ stands as the proved bound.

## 0. Inputs and evidence

| Input | Use | Evidence label (as received) |
|---|---|---|
| Repository `5a7a92ca` (Phase 65 receipt) | Padé rows, determinant, strict error | Kernel-verified (Phase 65 Lean) |
| Phase 66 `AllBases.lean` `cluster`, ceiling `budget b X` | interval collapse, $L(i,j)<j+H$ | Kernel-verified in the Phase 66 **standalone replay** (I did not re-replay it) |
| Phase 66 `Checks-and-corrections.md` "Overshoots" | $C(q)>1/3$ for $q\ge Q_{385}$ whose nearest fraction is not a Padé fraction | Paper proof (Phase 65 half-integer estimate at $U=1$, $J=384$). **Not replayed by R4.** |
| Phase 66 `Controls.md` §3 | logarithm-squared word control | Paper proof |

The Phase 66 ZIP SHA-256 is `970cdccb…8244`. The SHA-256 of `SHA256SUMS` is `6f5f7e44…5a5d`. All 65 loose files match `SHA256SUMS`, checked at intake.

## 1. Conventions

Fractional base-$b$ digits $d_1,d_2,\ldots$ of $e$ are indexed from one. For $0\le i<j$, $L(i,j)$ is the number of consecutive equal digits starting at places $i+1$ and $j+1$. This number is finite. Overlap is allowed. Put $r=j-i$ and
$$
q=b^j-b^i=b^i(b^r-1),\qquad p=\lfloor b^je\rfloor-\lfloor b^ie\rfloor .
$$
**Signed near-integer convention.** $qe-p=\{b^je\}-\{b^ie\}$. If $L\ge1$, both fractional parts lie in one half-open $b$-adic interval of length $b^{-L}$, with no endpoint because $e$ is irrational. Hence $|qe-p|<b^{-L}\le1/2$, so $p$ is *the* nearest integer to $qe$, with its sign retained. Also $C(q)=q\|qe\|<b^{j}b^{-L}=b^{j-L}$.

A length-$n$ **earliest witness** is a pair $(i,j)$ with $L(i,j)\ge n$ and $j=j(n):=\min\{j':\exists i'<j',\ L(i',j')\ge n\}$. Then $r_b(n)=n+j(n)$, and $n$ is $K$-exceptional iff $j(n)\le n+K$. The *overshoot* is $d=L(i,j)-j$.

**Padé rows.** $Q_0=Q_1=E_0=1$, $E_1=3$, and $V_{k+1}=(4k+2)V_k+V_{k-1}$ for both rows. A **coincidence** is a witness whose reduced fraction $p/q$ equals $E_t/Q_t$. Write $c_t=Q_t|Q_te-E_t|$.

## 2. Arithmetic of the rows

**Lemma 2.1.** *(a)* $Q_t$ and $E_t$ are odd and $\gcd(E_t,Q_t)=1$. *(b)* $\operatorname{sign}(Q_te-E_t)=(-1)^t$. *(c)* For $t\ge1$, $1/(2t+2)<c_t<1/(2t+1/2)$. In particular $c_t>1/(4t+3)$, the Phase 66 floor.

*Proof.* (a) Modulo 2 the recurrence is $V_{k+1}\equiv V_{k-1}$, and $Q_0,Q_1,E_0,E_1$ are odd. The determinant $E_{k+1}Q_k-E_kQ_{k+1}=2(-1)^k$ shows that $\gcd(E_k,Q_k)\mid2$. (b), (c) For $t\ge1$, $E_t/Q_t$ is the convergent $p_n/q_n$ of $e=[2;1,2,1,1,4,1,\ldots]$ with $n=3t-2$, and $a_{n+1}=a_{3t-1}=2t$. Standard identities give $q_n\alpha-p_n=(-1)^n/(\alpha_{n+1}q_n+q_{n-1})$ with $\alpha_{n+1}=[2t;1,1,2t+2,\ldots]\in(2t+\tfrac12,2t+1)$ and $0<q_{n-1}/q_n<1$. *(Paper proof for all $t$, assuming the standard identification $E_t/Q_t=p_{3t-2}/q_{3t-2}$. The script does not check that identification. It certifies (b) and (c) directly for $1\le t<400$ from an exact enclosure of $e$; see §7.)* □

**Lemma 2.2 (Padé-unit primes, exact).** For a prime $\ell$, the triple $(k\bmod\ell,\ Q_{k-1}\bmod\ell,\ Q_k\bmod\ell)$ evolves by an invertible map of a finite set. So $Q_t\bmod\ell$ is purely periodic, and $\ell$ divides some $Q_t$ iff it does within one period. Running one full period gives the following. The primes $\ell\le150$ dividing **no** $Q_t$ are
$$
2,3,5,17,19,23,29,37,43,47,53,59,61,67,73,83,89,109,113,127,131,137,139,149 .
$$
The non-units are 7, 11, 13, 31, 41, 71, 79, 97, 101, 103 and 107, with periods $2\ell$ and listed zero classes (§7). *(Finite certificate. It is a complete proof for each listed prime.)*

So every base supported on $\{2,3,5\}$ is a **unit base**: $\gcd(b,Q_t)=1$ for all $t$. These include $b=2,3,4,5,6,8,9,10,12,15,16$. That answers the brief's coprimality question for bases supported on 2 and 3, and adds 5.

## 3. The peeling lemma

**Lemma 3.1.** Let $(i,j)$ be a length-$n$ earliest witness with $i\ge1$. Then $d_i\ne d_j$, and equivalently $b\nmid p$.

*Proof.* For $m\ge1$, $\lfloor b^me\rfloor=b\lfloor b^{m-1}e\rfloor+d_m$. With $i,j\ge1$ this gives $p\equiv d_j-d_i\pmod b$ and $|d_j-d_i|\le b-1$. So $b\mid p$ iff $d_i=d_j$. If $d_i=d_j$, then $L(i-1,j-1)=1+L(i,j)\ge n+1$ by comparing places $i,\ldots$ with $j,\ldots$; overlap plays no role. Here $0\le i-1<j-1$, so a length-$n$ match has second offset $j-1<j$. That contradicts minimality. □

*Edge cases.* At $i=1$ the peeled pair is $(0,j-1)$, which is legal. At $i=0$ there is no digit $d_0$: $\lfloor e\rfloor=2$ is the integer part. The lemma does not apply there, and $i=0$ is exactly the surviving case. The lemma uses only minimality of $j$, so it holds for every allowance $K$. **For an arbitrary word it is a tautology.** Its arithmetic force comes from §4.

## 4. Exact first offset at a coincidence

**Theorem 4.1.** Let $(i,j)$ be an earliest witness, for any length and any $b\ge2$, with $p/q=E_t/Q_t$. Write $b=\prod\ell^{\beta_\ell}$ and
$$
\iota_b(t)=\max_{\ell\mid b}\left\lceil v_\ell(Q_t)/\beta_\ell\right\rceil\quad(\text{the least } i\ge0\text{ with } Q_t^{(b)}\mid b^i).
$$
Then $i=\iota_b(t)$. In particular $i=0$ whenever $\gcd(b,Q_t)=1$, and hence always in a unit base. For prime $b$, $i=v_b(Q_t)$ and $b\nmid g$.

*Proof.* By Lemma 2.1(a), $q=gQ_t$ and $p=gE_t$ with $g=\gcd(p,q)$. For $\ell\mid b$, $\ell\nmid b^r-1$, so $v_\ell(q)=i\beta_\ell=v_\ell(g)+v_\ell(Q_t)\ge v_\ell(Q_t)$, and $i\ge\iota_b(t)$. If $i=0$ we are done. If $i\ge1$, Lemma 3.1 gives $b\nmid gE_t$. So some $\ell\mid b$ has $v_\ell(g)<\beta_\ell$. Then $i\beta_\ell=v_\ell(g)+v_\ell(Q_t)<\beta_\ell+v_\ell(Q_t)$, so $i\le\lceil v_\ell(Q_t)/\beta_\ell\rceil\le\iota_b(t)$. For prime $b$, $\beta=1$ and $i=v_b(Q_t)$ force $v_b(g)=0$. □

This is the brief's Candidate F, extended from "$\gcd(b,Q_t)=1\Rightarrow b^i\mid g$" to every base. The coincidence condition, rather than a hypothesis, determines the first offset.

**Proposition 4.2 (one canonical second offset per $t$).** Keep the hypotheses and suppose $L(i,j)\ge j-K$. Write $Q_t=Q_t^{(b)}Q'_t$ with $\gcd(Q'_t,b)=1$. Then $Q'_t\mid b^r-1$, so $\operatorname{ord}_{Q'_t}(b)\mid r$, and $g^2c_t=C(q)<b^K$. Hence $g<G_t:=(b^K/c_t)^{1/2}<((2t+2)b^K)^{1/2}$. If $Q'_t>G_t$, then $r=\operatorname{ord}_{Q'_t}(b)$, so
$$
j=j_t:=\iota_b(t)+\operatorname{ord}_{Q'_t}(b).
$$
In a unit base this means $b^{j_t}-1=gQ_t$ with $j_t=\operatorname{ord}_{Q_t}(b)$.

*Proof.* $C(q)=gQ_t\cdot g|Q_te-E_t|=g^2c_t$, and $C(q)<b^{j-L}\le b^K$. From $b^\iota(b^r-1)=gQ^{(b)}_tQ'_t$ we get $b^r-1=(Q_t^{(b)}/b^\iota)gQ'_t\le gQ'_t<G_tQ'_t$. If $r=m\operatorname{ord}$ with $m\ge2$, then $b^r-1\ge(Q'_t+1)^2-1>Q_t'^2>G_tQ'_t$, which is impossible. □

**Overshoot.** If $d=L-j\ge0$, then $g^2c_t<b^{-d}$, so $d<\log_b(1/(g^2c_t))<\log_b(2t+2)-2\log_b g$. From $(t-1)!\le Q_t\le b^j$ we get $t\le(1+o(1))\,j\ln b/\ln j$. So a coincident overshoot is at most $\log_bj-\log_b\log j+O_b(1)$. This only beats the Lean ceiling $\log_b(32bj+120)$ by a $\log\log$ term.

Call $(t,j_t)$ a **canonical coincidence** at allowance $K$ if $b^{\iota}(b^{j_t-\iota}-1)=gQ_t$ with $g^2c_t<b^K$. Give it the weight $w_t=(L(\iota_b(t),j_t)-j_t)^+$. If $Q'_t\le G_t$, Lemma 1.1 of Phase 65 still allows at most $\lfloor\log_bG_t\rfloor+2$ values of $j$ for that $t$. In a unit base this happens only for finitely many $t$, since $Q'_t=Q_t$.

**Repair of the preceding size restriction.** The size proof alone would leave ?5 unjustified when the coprime part is small. For earliest witnesses the convex interpolation proof in [Canonical](Canonical.md) now gives exactly the same conclusion without any size hypothesis, taking order one modulo 1. Use this stronger statement throughout, including the example at base seven. For positive weights, require the actual floor numerator to equal $gE_t$. The small initial indices $t=0,1$ may be absorbed into the finite term.

## 5. Interval accounting: what improves and what does not

Fix $b$, $K$ and $X$, and put $Y=X+K$. Let $H$ be the Lean budget and $S=K+H$. Split $[32S,Y]$ into the intervals $I_k=[32S(9/8)^k,\,32S(9/8)^{k+1})$, about $\log_{9/8}(Y/32S)$ of them. For $j_0\in I$ and $J\in I$ we have $7(J-j_0)+4K+3H\le j_0$. So `cluster` applies to the **first** earliest offset $j_0$ in $I$, with witness $i_0$, paired with any later length $m$ whose $j(m)\in I$. It gives $L(i_0,j_0)\ge (j(m)-j_0)+m\ge m$. Every length whose earliest offset lies in $I$ is therefore in $[j_0-K,\,j_0+d_0]$, where $d_0=L(i_0,j_0)-j_0$. Its cost is at most $K+1+d_0^+$. There are three cases.

* $q_0<Q_{385}$: finitely many $j_0$. These are absorbed into a constant $A_{b,K}$.
* Not a coincidence and $q_0\ge Q_{385}$: $1/3<C(q_0)<b^{-d_0}$, so $d_0\le0$ for $b\ge3$ and $d_0\le1$ for $b=2$. **Dependency:** Phase 65/66 half-integer estimate.
* A coincidence: by Theorem 4.1, $i_0=\iota_b(t_0)$, and $d_0\le m_I:=\max\{w_t:(t,j_t)\text{ canonical},\ j_t\in I\}$, with the maximum of the empty set taken as 0.

**Theorem 5.1 (canonical reduction).** For every $b\ge2$ and $K\ge0$,
$$
E_b(X,K)\le 33S+A_{b,K}+\sum_{I}\bigl(K+2+m_I\bigr).
$$
At $K=0$ there is also
$$
E_b(X,0)\ \ge\ \tfrac12\sum_{I\subset[1,X-H]} m_I .
$$
*Proof of the lower bound.* If $(i,j)$ has $L(i,j)=j+w$, every $n\in[j,j+w]$ has $r_b(n)\le n+j\le2n$. Take, in each interval, the canonical pair achieving $m_I$. Its interval $[j,j+m_I]$ ends before the start of the interval after next, because $H\le(\min I)/8$. So the even-indexed intervals contribute disjoint sets, and so do the odd-indexed ones. □

**Corollary 5.2.** With $\Sigma_b(X):=\sum_{I\subset[1,X]}m_I$, the following hold.

* $E_b(X,0)=\Theta(\Sigma_b(X))+O_b(\log X)$.
* $E_b(X,0)=o(\log^2X)$ iff $\Sigma_b(X)=o(\log^2X)$.
* Since $m_I=O_b(\log X)$, $o(\log X)$ canonical coincidences with $j_t\le X$ suffice.
* If only finitely many canonical coincidences have positive weight, then $E_b(X,K)=O_{b,K}(\log X)$ for every fixed $K$, using the version of the upper bound with allowance $K$.

The per-index weight is now attached to one pair. In a unit base the exact cofactor test is $b^{j_t}<1+G_tQ_t$. A $K$-exceptional length can come from a nonpositive overshoot, but at fixed $K$ these cost at most $O_{b,K}(\log X)$ by clustering. The positive weights therefore control the asymptotic question. In base seven $Q_2=7$ has coprime part one, so the candidate offsets are $(1,2)$ and $g=6$. This is an arithmetic candidate, not an assertion of a digit match.

## 6. Why the count is not lowered, and the exact hinge

**Control remains admissible.** In Phase 66 `Controls.md` §3, every exceptional interval $[s,s+r_s]$ has its earliest witness at $(0,s)$ with lag $s$. That is exactly F's conclusion in a unit base. All other witnesses $(i,s+i)$ with $i\ge1$ are left-extendable, as Lemma 3.1 predicts. The only arithmetic restriction F supplies is the overshoot ceiling $\log_bj-\log_b\log j+O_b(1)$ from §4. Shortening the copy to $r_s-\lceil\log_b\log s\rceil-C_b$ satisfies it and leaves the construction proof unchanged. It still gives $E(X,0)\sim(\ln X)^2/(2\ln4\ln b)$. **So no argument that uses only the Lean ceiling, `cluster`, the pinned offset $\iota=0$ and the $c_t$ overshoot ceiling can beat $\log^2X$.** What a word cannot imitate is the condition that a stage $s$ must satisfy $b^s-1=gQ_t$ with $g<\sqrt{2t+2}$ for the *actual* $Q_t$.

**The hinge (open).** For a unit base $b$, it is enough to prove
$$
\#\{t:\ b^{j}-1=gQ_t\ \text{for some}\ j\le X,\ g<\sqrt{(2t+2)b^K}\}=o(\log X).
$$
For the full $O(\log X)$, finiteness is enough. As a sufficient condition, the multiplicative order of $b$ modulo $Q_t$ should exceed $\log_bQ_t+\tfrac12\log_b(2t+2)+K/2$ for all but $o(\log X)$ indices $t$ up to the corresponding size. **Heuristic only:** $b^{j}/Q_t$ lies within $1/Q_t$ of an integer with probability about $\log G_t/Q_t$, and $\sum_t\log t/Q_t<\infty$. This predicts finitely many and hence $E_b(X,K)=O_{b,K}(\log X)$.

Tools that do **not** close it:

* **Unit-prime divisibility.** Every Padé-unit prime power in $b^j-1$ must divide $g$. That forces $g\ge U_b(j)$, the unit part. Examples: $2^{v_2(3^j-1)}\mid g$ for $b=3$, $9\mid g$ for $b=10$, and $3\mid g$ for $b=2$ with $j$ even. These are real restrictions, but prime $j$ need not remove fixed factors such as 9 in base ten. These conditions give no required count here.
* **Sieving modulo a fixed modulus.** Periodicity of the denominator sequence supplies allowed residue classes. No uniform count at the required real height has been proved this way.

* **The 2-adic isometry (Phase 65 §3.2).** In base 2 with a fixed $g$, it separates coincidences into tower-sparse chains. Summing over $g<\sqrt{2t}$ loses a factor $\sqrt t$.

These are recorded as failed routes with their scope.

## 7. Finite certificates (exact integers and rationals)

`r4_arith.py` was run on Hail (Linux, Python 3.14.4) as `python3 -I -B r4_arith.py 400 150 1500 1500` and again with `-O`. The outputs, exit codes and hashes are recorded below. The script checks:

* **A.** Factorial sums for $t<80$, and parity, gcd and determinant for $t<400$.
* **B.** Lemma 2.2 for primes up to 150, cross-checked against the actual rows.
* **C.** Lemma 2.1(b),(c) for $1\le t<400$, using the factorial-series enclosure $e\in[S_N,S_N+1/(N!N)]$.
* **D.** All radix coincidences $b^j-b^i=gQ_t$ with $g^2c_t<b^2$ for $2\le b\le16$ and $2\le t<1500$. For $t<400$ every $i$ is tested. For $t\ge400$, $i$ ranges over the range proved admissible in Lemma 1.1, steps 2–3.
* **E.** For $b\in\{2,3,4,6,10,7\}$ and every length whose earliest offset is at most 1500, using certified digits: Lemma 3.1 on every earliest witness, a negative control (non-earliest pairs with $d_i=d_j$ exist), nearest-integer certification of $p$, $i=\iota_b(t)$ at every coincident earliest witness, and $E_b(1500,K)$ for $K\le12$. These are finite measurements only.

**Receipt.** The [coordinator replay](../V/standalone.log) uses the version that checks both enclosure endpoints, the exact minimal period, and second offsets through $1500+12$. The earlier exploratory count stopped at 1500. At $3\le t<1500$ no radix coincidence passes the displayed cost test. At $t=2$ there are arithmetic candidates, including binary $(0,3)$ for $19/7$, with $L(0,3)=4$. Do not identify arithmetic candidates with actual earliest witnesses. For the latter the observed $K=0,1,2$ length counts through 1500 were $(2,5,5)$ in binary, $(0,1,3)$ in ternary and $(0,1,2)$ in decimal. All 5,970 small-index search windows were compared with exhaustive searches.

## 8. Verdict, fallback and next steps

* **Candidate F: repaired, accepted as a reduction (Paper proof plus Finite certificate). It does not lower the count.**
  * The brief's statement needed one premise made explicit: minimality is over $j$ for the given length, so the lemma applies only to earliest witnesses.
  * The extension to all bases (Theorem 4.1), the canonical second offset (Proposition 4.2) and the two-sided reduction (Theorem 5.1) are new to this note.
  * The previous short-start counterexample remains admissible after a $\log\log$ shortening.
* **Fallback retained:** $E_b(X,K)\le320(1+\lfloor\log_2Y\rfloor)(K+H)$, Kernel-verified (Phase 66 standalone). It is unchanged.
* **Benchmark delta: zero.**

Next executable steps, ranked:

1. **Prove the hinge for $b=2$.** Use the 2-adic expansion $Q_t\equiv-g^{-1}\pmod{2^{j}}$ together with the exact 2-adic isometry of $Q_k$. Couple it with $g$ odd and $g\mid 2^j-1$ to make the bound uniform in $g$ rather than per $g$.
2. **Extend the Lean work from the digit lemmas to the order formula and counting argument.** State Theorem 5.1 with the Phase 65 overshoot input as an explicit hypothesis, not an axiom.
3. **Push the certificate to $t<10^4$.** It is cheap. Report it as a finite measurement only.

**Attribution.** Candidate F and the peeling idea come from the Phase 67 brief. Phase 65 supplied Lemma 1.1, the coincidence framework and the unit-prime list to 100. Phase 66 supplied the ceiling, `cluster` and the control. The all-base offset formula, canonical-offset proposition, two-sided reduction, control-admissibility check and scripts are by the R4 worker (Claude Opus 5.5). No priority claim.

## Checkpoint

The base and inputs are as in §0. Proposition: Theorem 5.1 with the hinge in §6. Proof location: this file. Strongest counterexample: the Controls §3 word shortened by $\log\log$. Commands are in §7. Owner: R4. The next step is step 1 of §8.
