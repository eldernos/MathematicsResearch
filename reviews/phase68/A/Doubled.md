# A · Doubled scale $s=2$: reciprocity, overlapping scales and the band tests

> [The sign referee](../Reviews/Signs.md) resolves the discrepancy in Proposition 5.1. Overlap rigidity **requires** the determinant. Only the designated blocks are freely prescribed, with the gaps uncontrolled. See [the decision ledger](../Claims.md).

**Status: Open.** No trit of $2e$ or $e$ is proved recurrent or absent here. Benchmark delta: **zero**.

**Checkpoint, 2026-12-13.** Worker: A-doubled research sub-agent (Claude Opus 5.5) launched by the Phase 68 lead. Baseline `2637db3b8255e4ab45e32ef093d5310ae35d345d` and Phase 67 T1/T2 notes were read only. Self-checked only. No independent human review or cross-model review has been performed. All computations are in [doubled.py](doubled.py). That script uses integers and `Fraction` only and makes 175,257 explicit checks. Its Hail receipt is in §8.

**Strongest results, in order of use to the lead**

1. **The A1 inverse has a closed form (Paper proof, Finite certificate).** For $k\ge2$ the brief's $a_k\equiv(-1)^{k+1}Q_{k-1}^{-1}\pmod{Q_k}$ is exactly
   $$a_k=\frac{P_k-Q_k}{2}=\sum_{i\ \mathrm{odd}}\frac{(2k-i)!}{i!\,(k-i)!},$$
   with $\ell_k=1$ always. The fractions $a_k/Q_k$ are the continued-fraction convergents of $\theta=(e-1)/2=[0;1,6,10,14,\ldots]$, and $2e=4\theta+2$. Hence $u_j(2e)=\sin(4\pi3^j\theta)$ and $u_j(z_k)=\sin(4\pi3^ja_k/Q_k)$, with **no hidden modular inverse**. The continued fraction is classical (Euler). The identification of the A1 phases with it is the contribution here.
2. **Reciprocity is the determinant, with zero wrap (Paper proof).** The phase recurrence is the exact integer identity $a_{k+1}Q_k-a_kQ_{k+1}=(-1)^k$ for all $k\ge1$. Every A2.2 "signed recurrence for phases" restates the original recurrence. The brief's instruction applies: the input has to change.
3. **Overlapping scales add nothing beyond the last row (Paper proof).** The intervals $J_k$ between $z_k$ and $z_{k+1}$ are strictly nested. Consequently, intersecting pivot languages across overlapping rows, with the exact determinant, eliminates no avoiding prefix that row $K$ alone allows. This answers A2.1: the extra condition **follows automatically**. With the other Phase 67 hypotheses including the exact determinant, overlapping anchored windows instead force $e$ (T2 §6–§7). No further exclusion is inferred from the nesting alone.
4. **Test A and the exact-endpoint cosine test are lossless, so each is an exact reformulation (Paper proof).** On the true orbit, each certifies every individual true trit 1 at a suitable admissible row. So "the test succeeds arbitrarily late" is *equivalent* to recurrence. They supply no arithmetic and differ only in margins. The quadratic variant is sufficient but not shown lossless. The brief's threshold $2+10\pi3^{-h}$ is verified. The crude-endpoint version of the cosine test is *not* lossless, which quantifies its cost.
5. **The T2 counterfamily in continued-fraction language (Paper proof of the translation).** T2's window surrogates are exactly real numbers $\theta'$ whose continued fraction contains the Hurwitz blocks $(4t+2)$ on separated index windows, with exact anchor denominators and free partial quotients elsewhere. A proof of recurrence must therefore use partial quotients of $\theta$ from infinitely many gap windows.

**First missing inequality, restated without inverses.** For every $A$, find $j\ge A$ with $\{4\cdot3^j\theta\}\in(1/3,2/3)$, where $\theta=[0;1,6,10,14,\ldots]$. Equivalently, find admissible $k$ and $A\le j<m_k$ with $4\cdot3^ja_k\bmod Q_k$ strictly inside $(Q_k/3,\,2Q_k/3)$ by the margin $Q_k3^{j-m_k}$.

---

## 1. Target, conventions and quantifiers

Fix $s=2$ and $y=2e$. The rows are $P_0=Q_0=Q_1=1$, $P_1=3$ and $Z_{k+1}=(4k+2)Z_k+Z_{k-1}$ for $k\ge1$. Write $z_k=2P_k/Q_k$ and $u_j(x)=\sin(\pi3^jx)$. Places are one-based: $d_{j+1}(x)=\lfloor3\{3^jx\}\rfloor$.

The target is $\forall A\ \exists j\ge A$ with $d_{j+1}(2e)=1$. By the [Phase 56 equivalence](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/NormalityChecker/Phase56ClassicalRecurrence.lean#L212-L239), this target would give both outer trits of $e$. Row $k$ is admissible at depth $m$ with padding $h\ge0$ when $2s3^{m+h}\le Q_kQ_{k+1}$. Write $m_k$ for the largest admissible $m$ at $h=0$. It exists for $k\ge1$, since $Q_1Q_2=7\ge4$. Row $k=0$ has no admissible depth.

**S1 coding (checked).** $\operatorname{sign}u_j(x)=(-1)^{\lfloor3^jx\rfloor}$ and $\lfloor3^{j+1}x\rfloor\equiv\lfloor3^jx\rfloor+d_{j+1}(x)\pmod2$, since 3 is odd. Hence a flip between $u_j$ and $u_{j+1}$ is equivalent to $d_{j+1}=1$. Check C7 confirms this on the true orbit through place 1500 by integer parity.

## 2. A1 verified, and the inverse in closed form

**Lemma 2.1 (Paper proof; C2, C3).** For $k\ge1$ the determinant is $P_kQ_{k-1}-P_{k-1}Q_k=2(-1)^{k+1}$, both rows are odd and $\gcd(Q_{k-1},Q_k)=1$. For $k\ge2$, set $a_k=(P_k-Q_k)/2$. Then

* $a_k$ is an integer with $Q_k/2<a_k<Q_k$, and $P_k=2a_k+Q_k$, so $\ell_k=1$;
* $a_kQ_{k-1}\equiv(-1)^{k+1}\pmod{Q_k}$, so $a_k$ is the brief's least nonnegative representative;
* $a_{k+1}=(4k+2)a_k+a_{k-1}$ with $a_0=0$, $a_1=1$, and $a_{k+1}Q_k-a_kQ_{k+1}=(-1)^k$ for $k\ge1$.

*Proof.* Both rows are odd, so $a_k\in\mathbb Z$. By linearity, $a_k$ satisfies the common recurrence. The $a$-determinant is half the $P$-determinant after the $Q_kQ_{k+1}$ terms cancel:
$$a_{k+1}Q_k-a_kQ_{k+1}=\tfrac12(P_{k+1}Q_k-P_kQ_{k+1})=(-1)^k.$$
Reducing modulo $Q_k$ at the previous index gives the congruence. For $k\ge2$ the alternating error gives $P_k/Q_k\in(2,3)$, hence $2a_k/Q_k=P_k/Q_k-1\in(1,2)$. That gives the range of $a_k$ and $\ell_k=1$. Writing $P_k\pm Q_k$ as even and odd index factorial sums gives the displayed sum over odd $i$ (C1). ∎

**Corollary 2.2 (the phases are convergents).** The pairs $(a_k,Q_k)$ obey the convergent recurrence of $[0;1,6,10,\ldots]$, whose partial quotient at step $k+1$ is $4k+2$, from the same initial values $(0,1)$ and $(1,1)$. Hence the fraction $a_k/Q_k$ has expansion $[0;1,6,10,\ldots,4k-2]$ (C4, $2\le k\le160$). The true value $\theta=(e-1)/2$ lies strictly between consecutive fractions (C4, certified to $k\le120$). This agrees with the classical expansion $(e+1)/(e-1)=\coth(1/2)=[2;6,10,14,\ldots]$, since $2/(e-1)=[1;6,10,14,\ldots]$. A crude search of the repository found no earlier statement of this identification, but no priority claim is made.

**Sign formula (C5).** $3^jz_k=4\cdot3^ja_k/Q_k+2\cdot3^j$. For $s=2$ this gives $u_j(z_k)=\sin(4\pi3^ja_k/Q_k)$. **No parity of $\ell_k$ is used at $s=2$.** For $s=1$, oddness of $\ell_k$ supplies the factor $-1$, which must not be dropped. Changing the representative of $a_k$ by any multiple of $Q_k$ changes neither sign. C5 checks the parity form for 27,220 cases $(s,k,j)$ with five representatives each. The sine never vanishes, because $Q_k$ is coprime to $2s3^ja_k$.

**Which input uses the actual consecutive pair.** The residue $a_k\bmod Q_k$ depends only on $Q_{k-1}\bmod Q_k$, through the determinant. This is T1 §5 in different notation. The closed form shows that this dependence is the convergent structure of $\theta$, and nothing more.

## 3. Reciprocity and moving cuts (A2.2)

Classical reciprocity of $Q_{k-1}^{-1}\bmod Q_k$ and $Q_k^{-1}\bmod Q_{k-1}$ becomes, by Lemma 2.1, the identity
$$\frac{a_{k+1}}{Q_{k+1}}-\frac{a_k}{Q_k}=\frac{(-1)^k}{Q_kQ_{k+1}}\qquad\text{exactly, with no integer wrap, }k\ge1.$$
Multiplying by $4\cdot3^j$ gives the exact real phase recurrence
$$\varphi_{k+1}(j)=\varphi_k(j)+\frac{(-1)^k4\cdot3^j}{Q_kQ_{k+1}},\qquad \varphi_k(j)=\frac{4\cdot3^ja_k}{Q_k}.$$
A wrap modulo 1 occurs only when the shift crosses an integer. At admissible depth the shift is at most $3^{j-m_k}\le1$, which is T1's neighbour rule. Summing the identity telescopes to the convergent series of $\theta$, so this identity restates the recurrence.

**Where the correction matters (C9, Finite certificate).** For $2\le k\le80$, the trits of $z_k$ and $z_{k+1}$ first differ between place $m_k-6$ and place $m_k+1$. Carry chains are the cause. The last few admissible places of row $k$ are where the next row's correction acts. The cut $3^j\asymp Q_k$ used by T2 sits near place $m_k/2$. Once $m_k/2<m_k-6$, rows $k$ and $k+1$ give identical trits there.

**Verdict.** Every moving-cut identity from reciprocity is a rewriting of $a_{k+1}Q_k-a_kQ_{k+1}=(-1)^k$. Sparse averages over $k$ at one fixed depth are trivial, since every admissible row gives the true trit there. A new input has to describe the **full** continued fraction of $\theta$ beyond a finite set of rows (§6).

## 4. Overlapping scales are automatic (A2.1)

**Lemma 4.1 (Paper proof; C6).** For $s\in\{1,2\}$ and $k\ge1$, $z_{k+2}$ lies strictly between $z_k$ and $z_{k+1}$, and $se$ lies strictly between $z_k$ and $z_{k+1}$. Hence the open intervals $J_k$ with endpoints $z_k,z_{k+1}$ satisfy $J_{k+1}\subsetneq J_k$, $|J_k|=2s/(Q_kQ_{k+1})$ and $\bigcap_kJ_k=\{se\}$.

*Proof.* $z_{k+1}-z_k=2s(-1)^k/(Q_kQ_{k+1})$, and these magnitudes strictly decrease. So the partial sums alternate with decreasing steps, and every later partial sum and the limit lie strictly between two consecutive ones. ∎

**Consequence.** Any pivot language at row $k$, at any depth and with sign constraints on shared trits, is a consequence of $x\in J_k$. Since $J_K\subset J_k$ for $k\le K$, the conjunction of the constraints of rows $k_0,\ldots,K$ is implied by $x\in J_K$. That is exactly the information of row $K$ (with $Q_{K+1}$) alone. A class of avoiding prefixes compatible with $J_K$ cannot be eliminated by overlap with earlier rows. Overlap adds only the information of the later row itself.

**Dichotomy.** With the exact determinant across the overlap, the sign requirement on shared trits is implied, as above. With surrogate rows, T2 §6–§7 show that sufficient overlap forces the surrogate to be an integer translate of $e$. There is no regime in which overlap removes a definite class of avoiding prefixes while leaving a non-$e$ orbit. The A2.1 hope therefore reduces exactly to the target.

## 5. Test A, the quadratic test and the cosine test are lossless (A1, A3)

**Proposition 5.1 (Paper proof).** For irrational $y=2e$, each of the following statements is equivalent to recurrence of trit 1 in $2e$.

(a) **Test A** holds for arbitrarily large $a$: there is admissible $(k,m,h)$ with $a<m$ and $V_{a,m}(z_k)-|S_{a,m}(z_k)|>\pi3^{-h}$.

(b) **Quadratic test** holds for arbitrarily large $a$: $\sqrt2B_{a,m}(z_k)-|S_{a,m}(z_k)|>1/4+(1+\sqrt2)\pi3^{-h}/2$.

(c) **Cosine test with exact endpoints** holds for arbitrarily large $j$: there is admissible $(k,m,h)$ with $j<m$ and $g(\{3^jz_k\})>28\pi\,3^{j-m-h}$, where
$$g(t)=G(t)+\cos2\pi t-\cos6\pi t=4\Bigl(-c-\tfrac12\Bigr)(1-c)^2,\qquad c=\cos2\pi t.$$

*Proof.* **Sufficiency.** $|y-z_k|<3^{-m-h}$, and $\sum_{a\le j<m}3^{j-m-h}<3^{-h}/2$ (C10). Each of $V$, $|S|$, $B$ moves by less than $\pi3^{-h}/2$ when $z_k$ is replaced by $y$. For $B$, use $|\tfrac{d}{dt}\sin^2\pi t|\le\pi$. Then (a) gives $V(y)>|S(y)|$, a sign change in the band. Statement (b) gives $\sqrt2B(y)-|S(y)|>1/4$, which by S1.3 excludes a one-signed band. For (c), $|g'|\le20\pi+2\pi+6\pi$ and $8\cdot1_{(1/3,2/3)}\ge g$, with $g>0$ exactly on the open middle third. So $g(\{3^jy\})>0$ forces $d_{j+1}(y)=1$.

**Necessity.** Let $d_{j+1}(y)=1$. Then $u_j,u_{j+1}$ have opposite signs and are both nonzero. On the band $\{j,j+1\}$, $V-|S|=2\min(|u_j|,|u_{j+1}|)>0$. Pick $h$ with $2\pi3^{-h}$ below this, and then any row $k$ admissible at depth $m=j+2$ with padding $h$. Such a row exists since $Q_kQ_{k+1}\to\infty$. Then (a) holds at start $a=j$. For (c), $g(\{3^jy\})>0$. Choose $h$ with $56\pi3^{-h}<g(\{3^jy\})$ and any admissible row at depth $j+1$. For (b), the bound $\sqrt2B-|S|\le1/4$ holds only on one-signed bands. On the two-index band, the true value $\sqrt2(u_j^2+u_{j+1}^2)-|u_j+u_{j+1}|$ is not always above $1/4$. Hence (b) is **sufficient** but its necessity can fail at individual hits. It is lossless only for hits whose two-index band has true excess above $1/4$. A finite measurement was not attempted. ∎

So (a) and (c) are exact reformulations, like T1's Candidate A. They cannot supply the missing arithmetic. Their success at every late start *is* the theorem. Check C8 makes this concrete. Every one of the 135 true ones at places $\le400$ is certified by a single admissible row, $2\le k\le51$, with exact rational margins and between 2 and 16 unused top places. Integer residues were used and no sine was evaluated.

**A3 threshold, verified.** For $G(t)=1-4\cos2\pi t+3\cos4\pi t$, exact algebra gives $G=2(3c+1)(c-1)$ (C10). On the middle third $G\in(3/2,8]$, and on the outer region $G\in[-8/3,3/2]$. With endpoint terms bounded by 2, a true band sum above 2 forces a true one. Since $|G'|\le8\pi+12\pi=20\pi$, a rational sum above $2+10\pi3^{-h}$ suffices. That is the brief's threshold, and it is correct. The telescoping form $8C\ge\sum G-2$ also gives the brief's statement that a rational sum above 10 forces two rational ones, hence one true one.

**Cost of the crude endpoint bound (Paper remark).** On a single index the crude test needs $G(t_j)>2$, which means $3c^2-2c-2>0$, that is $c<(1-\sqrt7)/3\approx-0.549$. Hits in the boundary layer $(1-\sqrt7)/3\le c<-1/2$ of the middle third are invisible to a single-index crude test. Longer bands can add positive mass only from points with $c<-1/3$. On the alternating $02$ background, where $c=0$ and $G=-2$ (C10), longer bands only subtract. The exact-endpoint form $g$ has no boundary layer. **The crude-endpoint test can miss rare events.** A rigorous counterexample orbit for the crude test was not built here and remains a remark.

**S1.3 identity checked (C10).** $\sqrt2v^2-v=-v(v-1/\sqrt2)^2+(v-(3v-4v^3))/4$ holds as a polynomial identity over $\mathbb Q(\sqrt2)$. At the alternating outer orbit $|u_j|=1/\sqrt2$, every interior term vanishes and $\sqrt2B-|S|=0$ exactly. That is the equality case the brief asks to preserve.

## 6. The T2 counterfamily, translated into continued fractions

**Lemma 6.1 (Paper proof).** Take integer rows $E'_t,Q'_t$ on $[j-1,b+1]$ as in [T2 §7](https://github.com/eldernos/MathematicsResearch/blob/2637db3b8255e4ab45e32ef093d5310ae35d345d/reviews/phase67/T2/proof.md). They are odd (they agree with the true rows modulo $6$), strictly increasing and positive, satisfy the recurrence at $j\le t\le b$, have determinant $2(-1)^t$, and satisfy $0<(-1)^t(Q'_tx'-E'_t)<2/Q'_{t+1}$ for $j-1\le t\le b$. Put $\theta'=(x'-1)/2$ and $\alpha'_t=(E'_t-Q'_t)/2$. Then for $j-1\le t\le b-2$, $\alpha'_t/Q'_t$ and $\alpha'_{t+1}/Q'_{t+1}$ are consecutive convergents of $\theta'$. The partial quotients $4t+2$ for $j\le t\le b-2$ occur consecutively in the continued fraction of $\theta'$, ending at a convergent with denominator $Q'_k=Q_k$ at the anchor.

*Proof.* Put $\varepsilon_t=(-1)^t(Q'_t\theta'-\alpha'_t)=(-1)^t(Q'_tx'-E'_t)/2>0$. The determinant is $\alpha'_{t+1}Q'_t-\alpha'_tQ'_{t+1}=(-1)^t$. The recurrence gives $\varepsilon_t=(4t+6)\varepsilon_{t+1}+\varepsilon_{t+2}$ for $t+1\in[j,b]$, $t+2\le b$. Hence $\omega=\varepsilon_t/\varepsilon_{t+1}>1$ and $\theta'=(\omega\alpha'_{t+1}+\alpha'_t)/(\omega Q'_{t+1}+Q'_t)$. With $Q'_{t+1}>Q'_t>0$, Hardy–Wright Theorem 172 gives consecutive convergents. For $t\in[j-1,b-3]$ the convergents at $t,t+1,t+2$ are three consecutive convergents. Comparing $Q'_{t+2}=(4t+6)Q'_{t+1}+Q'_t$ with the convergent recurrence identifies the partial quotient $4(t+1)+2$. ∎

**Illustration (C11, Finite certificate).** At $k=10$, the T2 witnesses $(r,p)$ give $\theta'$ expansions ending $\ldots,1,8,34,38$ and $\ldots,1,36,34,38$. The true value is $[0;1,6,10,\ldots,34,38]$. Only the two-step Hurwitz block $34,38$ is shared, matching $m=2$. The reversed expansion of $r/q$ begins $[0;38,34,\ldots]$ and then departs, while $Q_9/Q_{10}=[0;38,34,30,\ldots,10,7]$.

**Consequence for this workstream.** T2 §7 constructs $\theta'\ne\theta$ whose continued fraction carries Hurwitz blocks on windows of relative length about $3/20$ around anchors with ratio at most 19. Its digits on a positive lower density set of places are arbitrary. Any proposed argument must therefore read partial quotients of $\theta$ from **infinitely many gap windows**. Any finite prefix together with the windowed Hurwitz blocks is insufficient. Each argument in §3–§5 uses either a single row, which is local, or consecutive rows, which the nesting of §4 makes automatic. That is why none crosses this barrier. A positive argument needs a mechanism tied to the global Hurwitz structure. One example would be an identity linking $\{4\cdot3^j\theta\}$ at a scale $3^j\asymp Q_k$ to partial quotients $4t+2$ with $t$ much smaller than $k$, such as through the Bessel-function representation of $\coth(1/2)$. No such identity was found here.

## 7. Use the input twice (A2.3), briefly

The factorial form $a_k=\sum_{i\ \mathrm{odd}}(2k-i)!/(i!(k-i)!)$ (C1) is new notation for an old object. The 3-adic valuation of terms cannot influence $\{3^jz_k\}$, since $3\nmid Q_k$ (T1 §7). A congruence modulo $M$ coprime to $Q_k$ fixes nothing about the floor. No valuation constraint on $3^jsP_k-pQ_k$ was found that fails on the T2 surrogates. Those surrogates already share the residues modulo $6$ and the exact $Q_k$.

## 8. Claim ledger and verification

| # | Statement | Label | Closest prior | New step | Verdict |
|---|---|---|---|---|---|
| A-D1 | $a_k=(P_k-Q_k)/2$, the convergents of $(e-1)/2=[0;1,6,10,\ldots]$, with $\ell_k=1$ | Paper proof; Finite certificate C3–C4 | Brief A1 (supplied); T1 §5; Euler's expansion | closed form; the inverse is not hidden | accepted (self-check) |
| A-D2 | The reciprocity phase recurrence has zero wrap and restates the determinant | Paper proof | Brief A2.2 (supplied) | exact identity | accepted, negative |
| A-D3 | Nesting: overlap of true rows is implied by the last row | Paper proof; C6 | T2 §6–§7 overlap rigidity | dichotomy for A2.1 | accepted, negative |
| A-D4 | Tests (a), (c) are lossless exact reformulations; (b) is sufficient only | Paper proof; C8, C10 | T1 §6 lossless Candidate A; GF-473 | single-index minorant $g$ and losslessness | accepted |
| A-D5 | Threshold $2+10\pi3^{-h}$, $G=2(3c+1)(c-1)$, crude-test boundary layer | Paper proof / remark | Brief A3; GF-473, GF-462 | factorization, boundary layer | accepted (the layer is a remark) |
| A-D6 | T2 windows correspond to $\theta'$ with windowed Hurwitz blocks | Paper proof; C11 | T2 §7 | translation | accepted (self-check) |
| — | Ternary 1 in $2e$, ternary 1 in $e$, outer trits, full alphabet | Open | — | none | Open |

**Finite measurement only (C7).** In places 1–1500 of $2e$ the trit counts are $(509,515,476)$ and the longest 1-free run has length 15, starting at place 350. These counts carry no asymptotic meaning.

**Receipt.** On Hail (`the worker scratch directory`, Python 3.14.4) the following were run.

~~~sh
python3 -I -B doubled.py > normal.log      # rc 0
python3 -I -B -O doubled.py > optimized.log  # rc 0
cmp normal.log optimized.log               # rc 0
~~~

| File | SHA-256 |
|---|---|
| `doubled.py` (local file identical) | `02c0fb28b783a0c1038e77112b4ffc820a7c93d8010ec3c7f93a5e2ba2dd89d3` |
| `normal.log` = `optimized.log` | `8462840bc6458a08718ed4bf518a148276b9857f604eeb83b2b851dc3d6538fc` |

The output ends `ALL 175257 CHECKS PASSED`. Every check calls an explicit `check()` that exits nonzero, so none disappears under `-O`. A scan of the script shows no float literal, `float()` call or `math` trigonometry. The only `/` divides a `Fraction`. The certified enclosure of $e$ is $\sum_{n\le400}1/n!$ plus a tail below $1/(400\cdot400!)$. Coverage: rows to $k=160$, interval checks to $k=120$, and trits to place 1500, cross-checked by Padé bracketing at row 153.

**Not done.** No Lean work. No rigorous interval evaluation of the real-valued sums $V,S,B$; all signs and digits come from integer parity. No literature search beyond the classical expansion. No crude-test counterexample orbit.

## 9. For exchange

* **To B and E.** In residue form, at $s=2$ the only arithmetic object is $\theta=(e-1)/2=[0;1,6,10,\ldots]$, with $\{3^j\cdot2e\}=\{4\cdot3^j\theta\}$. A trit-1 hit at place $j+1$ is the same as $\{4\cdot3^j\theta\}\in[1/3,2/3)$. Each row certifies places below $m_k$ with margin $3^{j-m_k}$.
* **To V.** A-D1–A-D6 are short and checkable. A-D1 is a convenient target for formalization, since it removes `ZMod` inverses from any Test A bridge.
* **To the lead.** Within workstream A, single-row, consecutive-row and reciprocity mechanisms are exhausted at $s=2$. Each is either lossless (equivalent to the target) or automatic (implied by the last row). The remaining route must connect digits at scale $3^j\asymp Q_k$ to the Hurwitz partial quotients in gaps that T2 leaves free.
