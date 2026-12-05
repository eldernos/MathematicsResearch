# Phase 48 · Wave 2 · Lane W2-B-Inf (Sonnet `xhigh`) — Lambert deep discovery push

*Question attacked:* is $E:=\big((\tfrac12,\tfrac58)\cap\mathbb Q\big)\setminus\mathcal S$ **finite or infinite**, where $\mathcal S$ is the GF-432 binary divisibility-chain Lambert 1-frequency spectrum?

**Verifier:** `scripts/phase48_w2_b_lambert_deep_sonnet.py` (exact `int`/`Fraction`; zero floats, zero `assert`; identical output under `python` and `python -O`; default run ≈ 2 min, `--full` adds the $q\le1200$ and 7-smooth sweeps).
**Cross-model disclaimer:** every statement below was produced and checked by one model family inside this lane. Cross-model review is **not** independent human peer review. No finite digit statistic is used anywhere; every "Included/Excluded" is a *finite certificate of a stated exact engine*, not a measurement.

*Brief correction.* The task text lists "$1829/3072$"; the Wave-1 exclusion is $\tfrac{1801}{3072}$ (verified: the only exclusion with $q=3072$, verifier V8).

---

## 0. Result ledger (what is true, with its label)

| ID | Statement | Label |
| --- | --- | --- |
| **W2.0** | **$E$ finite vs infinite remains Open.** No infinite excluded subfamily, no finiteness proof and no large-prime/boundary realizability theorem was obtained. The exact missing implications are in §8. | Open |
| **W2.1** | *Multiplicative block lemma:* $M_rU_{4r}-U_{4r+4}=b_3(b_1b_2+1)-c_r\in\mathbb Z$ globally (for signed residuals), so $\mathrm{den}\,U_{4r+4}=\mathrm{den}\,U_{4r}/\gcd(\mathrm{den}\,U_{4r},M_r)$. Whenever the successor is positive ($0<U_{4r+4}<1$, guaranteed unconditionally for all transitions $1\le r\le424$ by the positivity horizon $r^*=426$), $U_{4r+4}=\{M_rU_{4r}\}$; beyond $r=425$ negative residuals occur even for attained rationals (e.g. $U_{1704}=-9/80$ in R-B-Inf), so global rational search uses the signed divisor tree of R-B. | Paper proof; Finite certificate (73 789 positive blocks, V4) |
| **W2.2** | *First-block barrier:* the set $E^{(0)}$ of rationals all of whose admissible first blocks end in a state of denominator dividing 24 (or have none) is **exactly** $\{\tfrac7{12},\tfrac9{16},\tfrac{13}{24},\tfrac{19}{32},\tfrac{25}{48},\tfrac{29}{48},\tfrac{39}{64},\tfrac{55}{96},\tfrac{59}{96},\tfrac{113}{192},\tfrac{115}{192},\tfrac{119}{192}\}$; every denominator divides 192. The bound $q\le1872$ is proved elementarily; the list is an exhaustive check to $q\le2000$. | Paper proof (bound); Finite certificate (list) |
| **W2.3** | *Forced-window pullback:* on $W_6=[\tfrac{281}{480},\tfrac{47}{80}]$ and $W_7=(\tfrac{341}{576},\tfrac{19}{32})$ the first block is forced, $f=\tfrac7{12}+\tfrac w{48}$ resp. $f=\tfrac{33}{56}+\tfrac w{56}$, and $f\in\mathcal S\iff$ the level-1 state $w$ is alive. So $E\cap W_m$ is an affine copy of the set of **dead level-1 states**. | Paper proof; re-checked pointwise in V11 |
| **W2.4** | *Bounded-depth finiteness (conditional beyond $k=0$):* for each budget $0\le k\le424$, the regular-point finiteness theorem (using exact-length-$(k+1)$ prefixes and Phase 47 Thm D2.2) is a complete argument; the singular-point step (Lemma S) remains an open outline, so global finiteness of $E^{(k)}$ for $1\le k\le424$ is **Conditional** on Lemma S and left unregistered (only $E^{(0)}$ finiteness is unconditional). | **Conditional** on Lemma S (Paper proof for regular points; unconditional only at $k=0$) |
| **C1** | **Roster of certified exclusions enlarged from 42 to 95** distinct rationals (53 new), largest denominator $258\,048$, one with the prime $11$ ($\tfrac{2977}{4928}$). Every one has certificate budget $\delta\le3$. | Finite certificate (this engine; Neon's classifier independently agrees wherever its depth $\le3$ suffices: 64 of 65 in V6, 57 of 62 in V11; all 95 independently re-verified by R-B-Inf) |
| **C2** | Complete zero-undecided partitions: $q\le1200$: $54\,698/29/0$; all $q\in[1201,2400]$: $164\,171/11/0$; 7-smooth $q\in[1201,16384]$: $71\,835/35/0$; $\{11,13\}$-smooth-not-7-smooth $q\in[1201,8192]$: $48\,891/1/0$ (Included/Excluded/Undecided). | Finite certificate |
| **C3** | Dead level-1 states in the forced windows to $B\le3000$ ($W_6$) and $B\le6000$ ($W_7$): 21 + 41; their per-block discovery rate decays $18,7,6,3,2,1,1,1,1,0,1,0,0$ (heuristic observation only). | Finite certificate |
| **N1** | *Negative:* by construction the engine's leaves are range failure ("no admissible block") and $\mathrm{den}\mid24$, so all 95 exclusions are certified **without** any impossible stabilized $D_*$ outside the divisors of 24, and no sweep produced an undecided root classification. The infinite-$D_*$ idea (IDEA A) adds nothing beyond W2.2 at budget 0. | Finite certificate + Neon B3.1 (24-Divisor Completeness) |

**Included / Excluded / Undecided stay separate throughout.** *Certified Included* = engine reached a universal fixed point (Sol B2.1 / Neon B4.1), returning immediately once one valid witness succeeds. *Certified Excluded* = every admissible branch dies by range or by $\mathrm{den}\mid24$ within the stated budget. *Undecided* = budget exhausted without a root classification; **there are zero undecided root classifications in any run below**. Rationals outside the swept ranges are *unclassified*, not undecided.

---

## 1. Setting (recap, fixed notation)

$a_1=2$, $a_{k+1}=m_ka_k$ ($m_k\ge2$), $x(\mathbf m)=\sum_k(2^{a_k}-1)^{-1}$, $f(\mathbf m)=\tfrac12+\sum_{k\ge1}(1-t_k)/a_{k+1}$, $\mathcal S=\{f(\mathbf m)\}\subset(\tfrac12,\tfrac58)$. We use the Wave-1 results unchanged (all *Paper proof*, reviewed by R-B Astra): ruler law $t_k=v_2(3k-1+3Y)$ and the class $c_r=t_{4r+3}-1$ ($c=1$ for odd $r$, $c=2$ for $4\mid r$, variable $c\ge3$ for $r\equiv2\bmod4$); positivity $U_{4r}>0$ for $1\le r\le425$ (horizon $r^*=426$) and strict enclosure $\tfrac1{b_0}<U_{4r}<\tfrac5{4b_0}$ for $1\le r\le425$ with $r\not\equiv2\bmod4$ (for $r\equiv2\bmod4$, the lower bound drops to $(10-c_r)/(8b_0)$); the block recursion

$$U_{4r}=\frac1{b_0}+\frac1{b_0p}\Big(1-\frac{c-U_{4r+4}}{b_3}\Big),\qquad p=b_1b_2\ \text{composite};$$

the first block $f=\tfrac12+\tfrac1{2p_0}-\tfrac{2-U_4}{2p_0m_3}$ ($p_0=m_1m_2$ composite, $U_4=2-m_3d$, $d=1-2p_0(f-\tfrac12)$); **24-Divisor Completeness** (Neon B3.1: all divisors of $N$ are impossible stabilized denominators iff $N\mid24$, hence a state with denominator dividing 24 is dead); and the universal fixed-point criterion (Sol B2.1 / Neon B4.1).

**Engine and budget.** A state is $U=A/B$ at level $r$ ($U=U_{4r}$). Children are all blocks with $U'=(cB-b_3H)/B\in(0,\tfrac58)$, $H=B-p(b_0A-B)>0$. *Leaves:* no admissible block; $B\mid24$. *Included:* $U$ is a universal fixed point. The **budget** $\delta(f)$ is the least $D$ for which the engine, expanding levels $r\le D$, certifies "Excluded"; $\delta=0$ means every first-block child $U_4$ is already a leaf. The engine is a re-implementation of Opus's branch-and-bound with (a) the $\mathrm{den}\mid24$ leaf and (b) the generalized fixed point; it reproduces the Wave-1 partition $1512/18/0$ ($q\le200$) and agrees with Neon's independent classifier on all 6081 fractions with $q\le400$, replaying all 6057 Neon "Included" witnesses by exact telescoping (V1, V2).

---

## 2. The multiplicative block lemma (W2.1)

**Lemma W2.1 (Paper proof).** Let $U=U_{4r}$, $U'=U_{4r+4}$ be linked by the block $(b_0,b_1,b_2,b_3;c)$, $p=b_1b_2$, $M=b_0p\,b_3$. Then
$$MU-U'=b_3(p+1)-c\in\mathbb Z,\qquad\text{so}\qquad U'=\{MU\}\ \ (0<U'<1).$$
*Proof.* Solving the block equation for $U'$ gives $U'=c-b_3\big(1-p(b_0U-1)\big)=c-b_3(1+p)+b_3pb_0U$. $\square$

**Corollary W2.1a (repaired scope per R-B-Inf).** Write $U=A/B$ reduced and $C=BU'$ (the unreduced numerator over $B$). Globally (for signed residuals), $C\equiv MA\pmod B$, and with $g=\gcd(B,M)$ the reduced fraction is $(C/g)/(B/g)$, giving $\mathrm{den}\,U_{4r+4}=B/g\mid\mathrm{den}\,U_{4r}$ (Sol B2.4). Within the certified positive horizon ($1\le r\le424$, where $0<U_{4r+4}<\tfrac58$), every state lies in the finite positive set $\tfrac1{\mathrm{den}\,U_4}\mathbb Z\cap(0,\tfrac58)$ and $U'=\{MU\}$; beyond $r=425$, negative residuals can occur even for attained rational frequencies (for example, R-B-Inf constructs an attained rational $f$ with prefix $m_1=5$, $m_2=\dots=m_{1707}=2$ and universal tail $1/5$ at $r=427$, giving $U_{1704}=-9/80$ while $\{MU_{1700}\}=71/80$), so global rational membership uses the level-dependent signed divisor tree of R-B rather than the positive-only finite graph. With $(b_0,p)$ fixed and $H=B-p(b_0A-B)>0$, a positive block from $A/B$ to the child with unreduced numerator $C$ exists iff $H\mid cB-C$ and $b_3=(cB-C)/H\ge2$, with $0<C<\tfrac58B$; the case $H=1$ makes every target $C$ reachable with $b_3=cB-C$ for **every** $c\ge1$ (take $C=A$: the universal fixed-point criterion of Sol B2.1 / Neon B4.1). *(V4 checks the identity and $U'=\{MU\}$ on 73 789 positive blocks with $B\le40$, $c\le4$.)*

This reformulation explains why the problem is hard: the decision procedure used throughout (Wave 1 and here) is a search against a 2-adic oracle, and universal fixed points supply a large sufficient family of states surviving every oracle answer (not the only surviving states: R-B-Inf notes $3/10$ reaches universal $1/5$ via $(4,2,2,5c-1)$ for every $c\ge1$ without fixing itself).

---

## 3. The first-block barrier (W2.2)

For reduced $f=P/q\in(\tfrac12,\tfrac58)$ let $s=2P-q$ (so $0<4s<q$, $\gcd(s,q)\mid2$) and $x=q/s>4$. A pair $(p_0,m_3)$ is *admissible* if $p_0\ge4$ is composite, $p_0s<q$, and $0<U_4<\tfrac58$ where
$$U_4=\frac{2q-m_3N}{q},\qquad N=q-p_0s,\qquad\text{i.e. } \tfrac{11q}{8N}<m_3<\tfrac{2q}N .$$
Put $E^{(0)}=\{f:\ \mathrm{den}(U_4)\mid24\text{ for every admissible }(p_0,m_3)\}$ (vacuous truth allowed). Since $\mathrm{den}(U_4)=q/\gcd(q,m_3N)$, the condition is $q\mid24\gcd(q,m_3N)$. Every $f\in E^{(0)}$ is excluded (all first-block children are leaves).

**Theorem W2.2 (Paper proof + Finite certificate).** $E^{(0)}$ has exactly the 12 elements listed in §0; all denominators divide 192.

*Proof of the bound $q\le1872$.*

1. **Two consecutive $m_3$.** If $m,m+1$ are both admissible for $p_0$, then with $x_1=\gcd(q,mN)$, $x_2=\gcd(q,(m+1)N)$ we get $q\mid24x_1$, $q\mid24x_2$, so $q\mid24\gcd(x_1,x_2)$ and $\gcd(x_1,x_2)\mid\gcd(q,N)$. Now $\gcd(q,N)=\gcd(q,p_0s)\mid\gcd(q,p_0)\gcd(q,s)\mid2\gcd(q,p_0)$. Hence **$q\mid48p_0$**.
2. **When two consecutive $m_3$ exist.** The admissible $m_3$ form the open interval $(\tfrac{11q}{8N},\tfrac{2q}N)$ of length $\tfrac{5q}{8N}$, which exceeds 2 iff $p_0s>\tfrac{11q}{16}$, i.e. $p_0\in W:=(\tfrac{11x}{16},x)$.
3. **Case $x\ge8$.** $W$ has length $\ge\tfrac52$ and left end $\ge5.5$, so it contains two consecutive integers $\ge6$, one of which is an even composite $p_0$; thus $q\mid48p_0$. If $x<40$ then $p_0\le39$ and $q\le48\cdot39=1872$. If $x\ge40$, $W$ has length $\ge12.5$ and left end $>27$; among any six consecutive integers $\ge8$ there are two consecutive composites (residues $2,3$ or $3,4$ mod 6; checked up to 30000 in V5(a)), so $q\mid48p_0$ and $q\mid48(p_0+1)$, i.e. $q\mid48$.
4. **Case $4<x<8$.** If $6<x<8$, then $p_0=6\in W$ and $q\mid288$. If $4<x<\tfrac{64}{11}$, then $p_0=4\in W$ and $q\mid192$. If $\tfrac{64}{11}\le x\le6$, only $p_0=4$ is available, $4\notin W$, and $\rho=q/N\in[3,3.2]$, so $m_3=5$ is admissible ($\tfrac{11\rho}8\le4.4<5<6\le2\rho$); then $q\mid24\gcd(q,5N)\mid120\gcd(q,N)$ and $\gcd(q,N)=\gcd(q,4s)\mid8$, so $q\mid960$.

All cases give $q\le\max(1872,960,288,192,48)=1872$. $\square$ The exhaustive check of all reduced $P/q$ with $q\le2000$ (independent criterion, cross-checked against the engine at budget 0 for $q\le300$) returns exactly the 12 fractions; the elementary lemmas (six-window, consecutive-$m$, gcd, $m_3=5$, length) are re-verified numerically in V5.

*Remarks.* (i) $E^{(0)}$ contains Opus's depth-1 barrier $\{\tfrac9{16},\tfrac7{12},\tfrac{19}{32}\}$. (ii) The theorem is the exact limit of "kill at the first block" under the stated leaf rules: the enclosure and the 24-divisor leaf produce 12 rationals and no more (a sharper enclosure than $0<U_4<\tfrac58$ can only enlarge the set, never remove an element).

---

## 4. Forced windows: $E$ is an affine copy of dead states (W2.3)

**Theorem W2.3 (Paper proof; re-derivation of Neon Pullback Laws 1–2 with a stricter check).**

* $f\in W_6=[\tfrac{281}{480},\tfrac{47}{80}]$: $p_0=4$ is the only composite with $p_0<\tfrac1{2(f-1/2)}\in[\tfrac{40}{7},\tfrac{240}{41}]$; $d=5-8f\in[\tfrac3{10},\tfrac{19}{60}]$. Then $m_3\le4$ gives $U_4>\tfrac58$; $m_3=5$ gives $U_4\in[\tfrac5{12},\tfrac12]$, which lies outside the allowed zone $G_0=\bigcup_{b_0\ge2}(\tfrac1{b_0},\tfrac5{4b_0})$; $m_3\ge7$ gives $U_4<0$. So the first block is forced: $(m_1,m_2,m_3)=(2,2,6)$, $w:=U_4=48f-28\in[\tfrac1{10},\tfrac15]$.
* $f\in W_7=(\tfrac{341}{576},\tfrac{19}{32})$: $\tfrac1{2(f-1/2)}\in(5.33,5.44)$ so again $p_0=4$; $d\in(\tfrac14,\tfrac{19}{72})$. $m_3\le5$: $U_4>\tfrac58$; $m_3=6$: $U_4\in(\tfrac5{12},\tfrac12)$ (outside $G_0$); $m_3\ge8$: $U_4<0$. Forced $(2,2,7)$, $w=U_4=56f-33\in(\tfrac{11}{72},\tfrac14)$.

Consequently, for $f$ in either window, **$f\in\mathcal S\iff$ the state $w$ at level 1 with prefix class $(2,2,m_3)$ is alive**, and $f\notin\mathcal S$ iff $w$ is dead; $w\mapsto f$ is the affine bijection above. $\square$

V11 re-checks, for every stored dead state, that (a) the state is dead at level 1 with the correct prefix class, (b) the pulled-back $f$ lies in its window, (c) its only zone-admissible first block is $(4,m_3)$, (d) the engine classifies $f$ itself as Excluded, and (e) Neon's classifier never returns Included (it returns Excluded for 57 of the 62 pulled-back $f$; the rest need depth $>3$, beyond that classifier).

**How the five hint fractions died** (V7; death trees have $\le4$ nodes):

| $f$ | window, $w$ | leaves |
| --- | --- | --- |
| $\tfrac{199}{336}$ | $W_7$, $w=\tfrac16$ | $\mathrm{den}=6\mid24$; the other first block ($m_3=6$) has $U_4=\tfrac37$ with no admissible block |
| $\tfrac{997}{1680}$ | $W_7$, $w=\tfrac7{30}$ | one block $(5,2,2,2)$ to $U_8=\tfrac13$, $3\mid24$ |
| $\tfrac{1329}{2240}$ | $W_7$, $w=\tfrac9{40}$ | leaves of denominators $2,4$ |
| $\tfrac{1577}{2688}$ | $W_6$, $w=\tfrac9{56}$ | leaves of denominators $2,4$ |
| $\tfrac{2279}{3840}$ | $W_7$, $w=\tfrac{113}{480}$ | leaves of denominators $8,12$ |

So the "dead stabilized $D_*$" mechanism behind these five is exactly the divisors of 24 (N1); the larger impossible $D_*\in\{14,18,20,30,42,\dots\}$ never occur as leaves.

**Corollary W2.3a.** If infinitely many rational states $w\in(\tfrac{11}{72},\tfrac14)$ (resp. $[\tfrac1{10},\tfrac15]$) are dead at level 1, then $E$ is infinite. Conversely finitely many dead window states say nothing about $E$ outside the windows. *(This is the exact content of "pulling back dead $U_4$ residuals".)*

---

## 5. Bounded-depth finiteness (W2.4)

For $k\ge0$ let $E^{(k)}$ be the set of reduced rationals $f\in(\tfrac12,\tfrac58)$ certified excluded by the engine within budget $k$ (all admissible chains die by range or $\mathrm{den}\mid24$ at some level $\le k+1$). Soundness: $E^{(k)}\subset E$ for $k\le424$ (positivity horizon). $E^{(0)}$ is §3.

For a block-prefix $\pi$ of **exact length $k+1$** (carrying its actual causal ruler class) let $O_\pi\subset I:=(\tfrac12,\tfrac58)$ be the set of **real** $f\in I$ for which all levels $U_{4r}(f;\pi)$, $1\le r\le k+1$, lie in $(0,\tfrac58)$. For fixed $\pi$ each $U_{4r}(f;\pi)$ is a non-constant affine function of $f$, so $O_\pi$ is an **open interval**. Call $f^*\in[\tfrac12,\tfrac58]$ *$k$-regular* if some relative open neighbourhood $U\ni f^*$ in $[\tfrac12,\tfrac58]$ meets only finitely many $O_\pi$.

**(IR) — External input** (Phase 47 Thm D2.2 plus the Wave-1 horizon): every irrational $y\in I=(\tfrac12,\tfrac58)$ equals $f(\mathbf m)$ for some chain; its states satisfy $0<U_{4r}<\tfrac58$ for $r\le425$. Hence every irrational $f\in I$ lies in some exact-length-$(k+1)$ cylinder $O_\pi$, for every $0\le k\le424$.

**Theorem W2.4(a) (Paper proof, given (IR); repaired per R-B-Inf).** If $U\subset[\tfrac12,\tfrac58]$ is a relative open set meeting only finitely many exact-length-$(k+1)$ cylinders $O_\pi$ ($\pi\in\Pi$), then $E^{(k)}\cap U$ is finite.

*Proof.* Set $U_0:=U\cap I$ and $V:=\bigcup_{\pi\in\Pi}O_\pi$ (a finite union of open subintervals of $I$). Every point $f\in U_0\setminus V$ must be an endpoint of one of the finitely many intervals in $\Pi$ (otherwise a nonempty open subinterval of $U_0$ would miss $V$, contradicting irrational coverage (IR)), so $U_0\setminus V$ is finite. For any rational $f\in U_0\cap V$, $f$ lies in some full-length cylinder $O_\pi$, so every range test through level $k+1$ passes along $\pi$; hence $f\in E^{(k)}$ forces $U_{4r}(f;\pi)\in\tfrac1{24}\mathbb Z\cap(0,\tfrac58)$ for some $1\le r\le k+1$. Because that target set is finite and each $U_{4r}(\cdot;\pi)$ is non-constant affine, each $\pi\in\Pi$ contributes finitely many $f$. $\square$

**Lemma S (singular points; Outline — Open, not proved here).** Every point $x\in[\tfrac12,\tfrac58]$ that is not $k$-regular has a punctured neighbourhood containing no element of $E^{(k)}$.
*Outline.* Non-regularity comes from three mechanisms: $p_0$ unbounded ($x=\tfrac12$), $m_3$ unbounded ($x=\tfrac12+\tfrac1{2p}$ from below, $d\to0^+$), and their deeper-level analogues ($H\to0^+$, $b_0$ unbounded as $U\to0^+$). Proving Lemma S requires constructing a surviving continuation for every sufficiently close input on each applicable side (including where a singular prefix becomes unavailable), controlling $u\to0$, $b_0u\to1$ with $p$ unbounded, $H/B\to0$, and the varying $c$-classes uniformly. This is **not** carried out here.

**Corollary W2.4b (Conditional on Lemma S; left unregistered beyond $k=0$).** Assuming Lemma S, $E^{(k)}$ is finite for every $0\le k\le424$ (by compactness of $[\tfrac12,\tfrac58]$), and hence their finite union $E_{\rm cert}^{(424)}=\bigcup_{k=0}^{424}E^{(k)}$ is also finite. (Any inference about unbounded budgets beyond $424$ would additionally require a sound signed search engine and an all-budget finiteness theorem.) Note that finiteness of each $E^{(k)}$ via compactness is non-effective.

Unconditional part: $E^{(0)}$ finite (W2.2, elementary and effective).

---

## 6. Finite certificates

All rows are reproducible with the verifier (`--sweep MODE D LO HI`, `--window M LO HI`, `--full`). "Depth budget" is the engine's $D$; all runs have **0 Undecided**.

### 6.1 Complete partitions (Included / Excluded / Undecided)

| range | budget | Included | Excluded | Undecided | exclusions beyond Wave 1 |
| --- | --- | --- | --- | --- | --- |
| $q\le200$ | 6 | 1512 | 18 | 0 | — (equals Wave-1 partition) |
| $q\le600$ | 6 | 13 661 | 26 | 0 | none |
| $q\le1200$ | 8 | 54 698 | 29 | 0 | none (all 29 are Wave-1 exclusions) |
| all $q\in[1201,2400]$ | 5 | 164 171 | 11 | 0 | $\tfrac{797}{1344},\tfrac{1015}{1728},\tfrac{1129}{1920},\tfrac{1153}{1920},\tfrac{1195}{2016}$ |
| 7-smooth $q\in[1201,8192]$ | 5 | 28 801 | 29 | 0 | 17 new (list below) |
| 7-smooth $q\in[8193,16384]$ | 5 | 43 034 | 6 | 0 | $\tfrac{5319}{8960},\tfrac{7979}{13440},\tfrac{8119}{13824},\tfrac{9463}{16128},\tfrac{9559}{16128}$ |
| $\{11,13\}$-smooth, not 7-smooth, $q\in[1201,8192]$ | 5 | 48 891 | 1 | 0 | $\tfrac{2977}{4928}$ ($4928=2^6\cdot7\cdot11$) |

The 17 new exclusions in the 7-smooth sweep $[1201,8192]$: $\tfrac{797}{1344},\tfrac{1015}{1728},\tfrac{1129}{1920},\tfrac{1153}{1920},\tfrac{1195}{2016},\tfrac{1595}{2688},\tfrac{1857}{3136},\tfrac{1993}{3360},\tfrac{2029}{3456},\tfrac{2293}{3840},\tfrac{2389}{4032},\tfrac{2659}{4480},\tfrac{3187}{5376},\tfrac{3191}{5376},\tfrac{3989}{6720},\tfrac{4519}{7680},\tfrac{4559}{7680}$. All 17 were also re-certified by Neon's independent classifier (EXCLUDED at its depth $\le3$). The rows $q=3\cdot2^n$ reproduce Opus's observation (exactly one exclusion at $1536,3072,6144,12288$, none at $24576$; with `--full` also none at $32768,49152$) and the tested power-of-two rows $q\in\{1024,2048,4096,8192,16384\}$ (plus $32768$ in `--full`) have no exclusions (whereas smaller powers of two $16,32,64,128,256,512$ do have exclusions; V8). These row facts are *row-specific*: they do not bound the exclusion denominators (§6.3).

### 6.2 Where the exclusions live

* All exclusions with $q\le2400$ are 7-smooth; the only exclusion in the whole sweep with a prime factor $\ge11$ is $\tfrac{2977}{4928}$; the odd parts of the 95 denominators are $\{1,3,7,9,15,21,27,35,49,63,77,81,105,147,189,315\}$ (V12).
* $\min f=\tfrac{25}{48}$ and $\max f=\tfrac{119}{192}$ over the roster; the 66 exclusions with $q>1200$ all lie in $[\tfrac{1349}{2304},\tfrac{2977}{4928}]\subset(0.585,0.605)$, i.e. around the dead points $\tfrac7{12}$ and $\tfrac{19}{32}$ (the windows $W_6,W_7$ and their neighbourhood).

### 6.3 The forced-window census (W2.3 data)

Dead level-1 states $w=A/B$ (engine budget 6, 0 undecided) with $B\le3000$ for $m_3=6$ and $B\le6000$ for $m_3=7$:

* $m_3=7$ ($W_7$, dead states per $B$-block): $2\text{–}400$: 18; $401\text{–}800$: 7; $801\text{–}1200$: 6; $1201\text{–}1600$: 3; $1601\text{–}2000$: 2; $2001\text{–}2500$: 1; $2501\text{–}3000$: 1; $3001\text{–}3500$: 1; $3501\text{–}4000$: 1; $4001\text{–}4500$: 0; $4501\text{–}5000$: 1; $5001\text{–}5500$: 0; $5501\text{–}6000$: 0.
* $m_3=6$ ($W_6$): $2\text{–}400$: 12; $401\text{–}800$: 3; $801\text{–}1200$: 3; $1201\text{–}1800$: 2; $1801\text{–}2400$: 1; $2401\text{–}3000$: 0.

The dead states are
$m_3=6$: $\tfrac16,\tfrac18,\tfrac3{16},\tfrac7{36},\tfrac5{48},\tfrac9{56},\tfrac9{64},\tfrac{13}{72},\tfrac{13}{96},\tfrac{19}{96},\tfrac{55}{288},\tfrac{55}{336},\tfrac{103}{576},\tfrac{113}{576},\tfrac{115}{576},\tfrac{169}{864},\tfrac{227}{1152},\tfrac{229}{1152},\tfrac{307}{1536},\tfrac{337}{1728},\tfrac{457}{2304}$;
$m_3=7$: $\tfrac16,\tfrac3{16},\tfrac5{24},\tfrac7{30},\tfrac7{36},\tfrac9{40},\tfrac{11}{48},\tfrac9{56},\tfrac{13}{60},\tfrac{13}{72},\tfrac{19}{80},\tfrac{19}{96},\tfrac{23}{96},\tfrac{29}{120},\tfrac{39}{160},\tfrac{59}{240},\tfrac{55}{288},\tfrac{55}{336},\tfrac{103}{480},\tfrac{113}{480},\tfrac{119}{480},\tfrac{103}{576},\tfrac{113}{576},\tfrac{115}{576},\tfrac{169}{720},\tfrac{169}{864},\tfrac{227}{960},\tfrac{229}{960},\tfrac{233}{960},\tfrac{227}{1152},\tfrac{229}{1152},\tfrac{307}{1280},\tfrac{337}{1440},\tfrac{307}{1536},\tfrac{337}{1728},\tfrac{457}{1920},\tfrac{457}{2304},\tfrac{677}{2880},\tfrac{677}{3456},\tfrac{911}{3840},\tfrac{911}{4608}$.
Budget profile ($\delta$ of the state): $m_3=6$: $\delta=0,1,2,3\to2,12,6,1$; $m_3=7$: $2,20,15,4$. Largest: $w=\tfrac{911}{4608}$ pulls back to $\tfrac{152975}{258048}$ ($\delta=3$).

**Observation (not a theorem).** The discovery rate of dead states decays but has not reached a proven last element; the Wave-1 phrase "last $3\cdot2^n$ exclusion at 12288" must **not** be read as a bound on $E$: pulled-back exclusions exist up to $q=258048$.

### 6.4 The roster of certified Excluded rationals (95; $\delta$ in parentheses)

$\tfrac7{12}(0),\tfrac9{16}(0),\tfrac{13}{24}(0),\tfrac{19}{32}(0),\tfrac{25}{48}(0),\tfrac{29}{48}(0),\tfrac{39}{64}(0),\tfrac{55}{96}(0),\tfrac{59}{96}(0),\tfrac{113}{192}(0),\tfrac{115}{192}(0),\tfrac{119}{192}(0)$ — these are $E^{(0)}$; then $\delta=1$ unless stated:
$\tfrac{73}{128},\tfrac{75}{128},\tfrac{77}{128},\tfrac{103}{192},\tfrac{107}{192},\tfrac{109}{192},\tfrac{155}{256},\tfrac{169}{288},\tfrac{199}{336},\tfrac{227}{384},\tfrac{229}{384},\tfrac{233}{384},\tfrac{303}{512},\tfrac{337}{576},\tfrac{451}{768},\tfrac{457}{768},\tfrac{531}{896}$ (Wave 1, $q\le896$);
$\tfrac{797}{1344},\tfrac{917}{1536},\tfrac{997}{1680},\tfrac{1015}{1728},\tfrac{1129}{1920},\tfrac{1153}{1920},\tfrac{1195}{2016},\tfrac{1329}{2240},\tfrac{1349}{2304},\tfrac{1375}{2304},\tfrac{1385}{2304}(2),\tfrac{1577}{2688},\tfrac{1595}{2688},\tfrac{1801}{3072},\tfrac{1857}{3136},\tfrac{1993}{3360},\tfrac{2029}{3456},\tfrac{2279}{3840},\tfrac{2293}{3840},\tfrac{2389}{4032},\tfrac{2659}{4480},\tfrac{2701}{4608},\tfrac{2707}{4608},\tfrac{2977}{4928},\tfrac{3187}{5376},\tfrac{3191}{5376},\tfrac{3667}{6144},\tfrac{3989}{6720},\tfrac{4519}{7680}(2),\tfrac{4559}{7680}(2),\tfrac{5319}{8960},\tfrac{7285}{12288}(3),\tfrac{7979}{13440},\tfrac{8119}{13824},\tfrac{9463}{16128},\tfrac{9559}{16128}$;
window-derived, $q>16384$: $\tfrac{10927}{18432}(2),\tfrac{11143}{18816},\tfrac{15943}{26880}(2),\tfrac{15959}{26880},\tfrac{16231}{27648}(2),\tfrac{16241}{27648},\tfrac{16243}{27648},\tfrac{18233}{30720}(3),\tfrac{19111}{32256}(2),\tfrac{19121}{32256},\tfrac{19123}{32256},\tfrac{23929}{40320}(2),\tfrac{24361}{41472}(2),\tfrac{28681}{48384}(2),\tfrac{31907}{53760}(2),\tfrac{31909}{53760}(2),\tfrac{32483}{55296}(2),\tfrac{32485}{55296}(2),\tfrac{38243}{64512}(2),\tfrac{38245}{64512}(2),\tfrac{42547}{71680}(3),\tfrac{43315}{73728}(3),\tfrac{47857}{80640}(2),\tfrac{48721}{82944}(2),\tfrac{57361}{96768}(2),\tfrac{63817}{107520}(2),\tfrac{64969}{110592}(2),\tfrac{95717}{161280}(2),\tfrac{114725}{193536}(2),\tfrac{152975}{258048}(3)$.

Budget profile of the 95: $\delta=0$: 12; $1$: 55; $2$: 23; $3$: 5; no $\delta\ge4$.

---

## 7. The suggested attack lines, tested

* **IDEA A (infinite family of impossible stabilized $D_*$).** Not available as a mechanism. Neon B3.1(2) shows that killing by denominators alone is exactly "$\mathrm{den}\mid24$", and W2.2 shows this produces 12 rationals at the first block. Every leaf in the displayed death trees (V7) and across all 95 certificates is either a range-failure leaf or a $\mathrm{den}\mid24$ leaf; the 21 impossible $D_*\le2000$ beyond divisors of 24 are never needed as leaves, and every sweep ended with 0 undecided root classifications.
* **IDEA B (pullbacks of dead $U_4$ residuals; solo-branch windows).** Made exact by W2.3. Pullbacks do produce *many* new exclusions (62 pulled-back $f$, 48 outside Wave 1), but they do not give an infinite family because iterating a solo-branch contraction inside $(\tfrac7{12},\tfrac58)$ is impossible (Neon's same-high-interval obstruction) and the dead-state census decays. A proof of infinitude would need an explicit infinite sequence of dead states $w_n$ with $B_n\to\infty$; none was found.
* **Large $m_4$, large $m_5m_6$, large $m_7$.** Within its finite sieve range (sufficient for all executed sweeps; larger inputs would require enlarging the sieve), the engine enumerates *all* admissible blocks without multiplier cap, so any exclusion with large later multipliers inside those sweeps is covered; no new mechanism appeared.
* **Boundary / large-prime realizability (H2).** Not proved. The evidence is one-sided: among all $q\le2400$ and all $\{11,13\}$-smooth $q\le8192$ the only exclusion with a prime factor $\ge11$ is $\tfrac{2977}{4928}$. A theorem "every rational with a prime factor $\ge P_0$ lies in $\mathcal S$" would require an equidistribution/covering lemma for numerators modulo $B$ under the dynamics of W2.1; none is available.

---

## 8. What is open — exact quantifiers and the first missing implication

Let $E_{\rm cert}^{(424)}=\bigcup_{k=0}^{424}E^{(k)}\subset E$.

* **Known:** $|E|\ge95$; $E\cap(\tfrac12,\tfrac58)$ contains rationals with $q$ up to $258\,048$; $E^{(0)}$ has exactly 12 elements; every known exclusion has $\delta\le3$.
* **Not known:** whether $E$ is finite; whether $E=E_{\rm cert}^{(424)}$ (an excluded rational might require depth $>424$ via the global signed tree).
* **For finiteness the first missing implication is a *uniform budget*:** there is $K$ such that for every rational $f$, "alive at budget $K$" $\Rightarrow$ $f\in\mathcal S$ (a viable-kernel / covering statement: every state alive for $K$ levels lies in the basin of a universal good state), together with a complete proof of Lemma S. W2.4 (conditional on Lemma S) only gives $|E^{(k)}|<\infty$ for each fixed $k\le424$.
* **For infiniteness the first missing implication is an *explicit infinite family*** of dead level-1 states (or of any $\delta$-bounded dead states) with denominators $\to\infty$, together with a proof of death for the whole family.
* **Observed (heuristic, not evidence):** 95 exclusions all with $\delta\le3$, a decaying discovery rate in the window census, and exclusions whose denominator odd parts belong to $\{1,3,7,9,15,21,27,35,49,63,77,81,105,147,189,315\}$ (§6.2), all consistent with finiteness *and* with a very large last element.

---

## 9. Reproduction

```
python scripts/phase48_w2_b_lambert_deep_sonnet.py            # V1-V9, V11, V12 (default)
python -O scripts/phase48_w2_b_lambert_deep_sonnet.py          # identical output
python scripts/phase48_w2_b_lambert_deep_sonnet.py --full      # adds V10 (q<=1200 partition, 7-smooth 1201..8192) and q=32768,49152 rows
python scripts/phase48_w2_b_lambert_deep_sonnet.py --sweep all 5 1201 2400
python scripts/phase48_w2_b_lambert_deep_sonnet.py --sweep s7 5 8193 16384
python scripts/phase48_w2_b_lambert_deep_sonnet.py --sweep s13only 5 1201 8192
python scripts/phase48_w2_b_lambert_deep_sonnet.py --window 7 3001 3500   # one census block (m3 = 6 or 7)
```

**Replay status (all through the verifier's own CLI):** default run and `-O` run produce byte-identical output; `--full` under `python` and `python -O` produce byte-identical output (V10: $q\le1200$ gives $54\,698/29/0$, 7-smooth $[1201,8192]$ gives $29$ exclusions $=12$ Wave-1 $+$ 17 new, rows $q=32768,49152$ have no exclusion); `--sweep all 5 1201 2400` $\to$ $164\,171/11/0$; `--sweep s7 5 8193 16384` $\to$ $43\,034/6/0$; `--sweep s13only 5 1201 8192` $\to$ $48\,891/1/0$; and **every census block of §6.3 was replayed through `--window`** and matches the stored lists: $m_3=7$, $B\in[2,800]$ (default V11), $[801,1600]$ (`--full` V11), then the blocks $[1601,2000]$, $[2001,2500]$, $[2501,3000]$, $[3001,3500]$, $[3501,4000]$, $[4001,4500]$, $[4501,5000]$, $[5001,5500]$, $[5501,6000]$ individually (dead states $\{\tfrac{337}{1728},\tfrac{457}{1920}\}$, $\{\tfrac{457}{2304}\}$, $\{\tfrac{677}{2880}\}$, $\{\tfrac{677}{3456}\}$, $\{\tfrac{911}{3840}\}$, $\emptyset$, $\{\tfrac{911}{4608}\}$, $\emptyset$, $\emptyset$); $m_3=6$, $B\in[2,1600]$ (`--full` V11), then $[1201,1800]$, $[1801,2400]$, $[2401,3000]$ (dead states $\{\tfrac{307}{1536},\tfrac{337}{1728}\}$, $\{\tfrac{457}{2304}\}$, $\emptyset$). The first versions of these counts came from a scratch copy of the same engine; the committed verifier reproduced them exactly.

The verifier imports `phase48_b3_lambert_landscape_neon.py` for the independent cross-checks (V2, V6, V11). This lane touched only this note and the verifier; no registry, benchmark, README, Lean or git state was modified.

## 10. Review requests

1. **Lemma S / W2.4:** the singular-point step is only outlined; a reviewer should either complete it or confirm that the unconditional claim is only $E^{(0)}$ finite.
2. **(IR):** confirm that Phase 47 Thm D2.2 plus the horizon $r^*=426$ gives "every irrational lies in some $O_\pi$" for $k\le424$ exactly as used.
3. **Soundness of the engine's $\mathrm{den}\mid24$ leaf** rests on Neon B3.1; the 95 exclusions inherit that dependence (all 95 pass Neon's classifier or need depth $>3$ there).
4. **Registry impact:** the enlarged roster (95) supersedes "42 certified" in any entry quoting Wave 1; no benchmark status changes from this lane (finite computations never change a benchmark status).
