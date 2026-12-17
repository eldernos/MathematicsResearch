# E-lift · Restricted 2-adic lifting sublemma for the Euler–Padé denominators, and its use for adjacent binary changes

Phase 66, team E. Standalone note, nothing in the repository was edited. Evidence labels follow `AGENTS.md`.
Replay: `E-checks.py` (sections B, C, D, E); results quoted below are from `E-checks-fast.out` / `E-checks-full.out`.

Notation. $Q_0=Q_1=1$, $Q_{k+1}=(4k+2)Q_k+Q_{k-1}$, $E_0=1,E_1=3$ likewise; extend by $Q_{-m-1}=-Q_m$ (so $Q_{-1}=-Q_0=-1$, $Q_{-2}=-Q_1=-1$). Write $v_2$ for the 2-adic valuation. For $\rho\in\{0,1,2,3\}$ put $\varepsilon_0=\varepsilon_1=1$, $\varepsilon_2=\varepsilon_3=7$ (residues mod 8), $f_\rho(t)=Q_{4t+\rho}$ and $g_\rho(t)=Q_{4t+\rho+1}$ (so $g_3(t)=f_0(t+1)$). $V=\{(k \bmod 4,\,Q_k): k\in\mathbb Z\}$ is the *value set*.

## 0. Scope correction of W2 Theorem 3.3

The formula $v_2(Q_k-Q_l)=1+v_2(k-l)$ holds **only for $k\equiv l \pmod 4$**. Off class it is false already at $Q_0=Q_1$ (valuation $\infty$). Check: `E-checks.py` B1 (100,800 same-class pairs with $-300\le k<l<600$, 0 violations) and B2 (40,000 of 60,000 off-class pairs violate it). Classes $\{0,1\}$ lie in $1+8\mathbb Z$ and classes $\{2,3\}$ in $7+8\mathbb Z$ (B3), so cross-pairs have valuation exactly 1 unless a coincidence occurs inside $\{0,1\}$ or $\{2,3\}$ (e.g. $Q_0=Q_1$, $Q_{-1}=Q_{-2}$).

## 1. Statement

**Sublemma L** (`Paper proof`; proof below; numerics `Finite certificate`).

1. *(Coefficient table.)* Let $P_\rho(t)=\sum_{n\le 4}T_{\rho,n}(t)$ with $T_{\rho,n}(t)=\frac{(-1)^{n+\rho}}{n!}\prod_{u=1-n}^{n}(4t+\rho+u)$. Then $f_\rho(t)=\sum_{j\ge0}c_{\rho,j}t^j$ with $c_{\rho,j}\in\mathbb Z_2$, $c_{\rho,j}\to0$, $c_{\rho,j}\equiv p_{\rho,j}\pmod{16}$ where $P_\rho=\sum p_{\rho,j}t^j$, and
 $(p_{\rho,0},p_{\rho,1})=(1,-40),(1,-56),(7,-120),(71,56)$ for $\rho=0,1,2,3$; $v_2(p_{\rho,1})=3$, $v_2(p_{\rho,j})\ge4$ for $2\le j\le 8$.
2. *(Isometry.)* For $r,s\in\mathbb Z_2$: $v_2(f_\rho(r)-f_\rho(s))=3+v_2(r-s)$, and the same for $g_\rho$. Equivalently for integers $k\equiv l\ (4)$: $v_2(Q_k-Q_l)=v_2(Q_{k+1}-Q_{l+1})=1+v_2(k-l)$.
3. *(Lifting.)* $f_\rho:\mathbb Z_2\to\varepsilon_\rho+8\mathbb Z_2$ is a bijection. Hence for every odd $r\equiv\varepsilon_\rho \ (8)$ there is a unique $t_{\rho,r}\in\mathbb Z_2$ with $f_\rho(t_{\rho,r})=r$, and for all integers $n\ge0$
 $$v_2\big(Q_{4n+\rho}-r\big)=3+v_2\big(n-t_{\rho,r}\big).$$
 If $(\rho,r)\in V$, say $r=Q_m$ with $m\equiv\rho\ (4)$, then $t_{\rho,r}=(m-\rho)/4\in\mathbb Z$ and $v_2(Q_k-r)=1+v_2(k-m)\le 1+\log_2(k+|m|)$ for every $k\equiv\rho\ (4)$, $k\ne m$. If $(\rho,r)\notin V$ then $t_{\rho,r}\notin\mathbb Z$.
4. *(Same-index second column.)* $\varphi_\rho:=g_\rho\circ f_\rho^{-1}:\varepsilon_\rho+8\mathbb Z_2\to\varepsilon_{\rho+1}+8\mathbb Z_2$ is a bijection with $v_2(\varphi_\rho(R)-\varphi_\rho(R'))=v_2(R-R')$, and $(Q_k,Q_{k+1})=(R,\varphi_\rho(R))$ exactly for $k\equiv\rho\ (4)$, $R=Q_k$. Consequently for every $g\ge 3$ the pair of residues $(Q_k,Q_{k+1})\bmod 2^g$ is determined by either coordinate alone; imposing a second congruence at the true index adds **no** independent 2-adic information (it adds an *Archimedean* size condition, see §3).
5. *(Reduced index.)* If $0\le k,k'<2^{g-1}$, $k\equiv k'\ (4)$ and $Q_k\equiv Q_{k'}\pmod{2^g}$ then $k=k'$.

### Proof

(1) For $n\ge0$ the product $\prod_{u=1-n}^{n}(4t+\rho+u)$ is a product of $2n$ linear forms $4t+m$ with $m=\rho+u$ ranging over $2n$ consecutive integers. The content of $4t+m$ in $\mathbb Z[t]$ is $\gcd(4,m)=2^{\min(2,v_2(m))}$. Gauss's lemma makes the content multiplicative. Among $2n$ consecutive integers exactly $n$ are even and at least $\lfloor n/2\rfloor$ are multiples of 4. So the product lies in $2^{n+\lfloor n/2\rfloor}\mathbb Z[t]$. With $v_2(n!)=n-s_2(n)$ every coefficient of $T_{\rho,n}$ has valuation at least $B_n=\lfloor n/2\rfloor+s_2(n)$. Since $B_5,B_6,B_7=4,5,6$ and $B_n\ge5$ for $n\ge8$, every term with $n\ge5$ is $\equiv0 \pmod{16}$ coefficientwise. $T_{\rho,n}$ has degree $2n$, so $c_{\rho,j}$ collects terms with $n\ge j/2$ only, hence $v_2(c_{\rho,j})\ge\lfloor j/4\rfloor\to\infty$. For integer $t\ge0$ the series terminates ($n\le 4t+\rho$), and equals $Q_{4t+\rho}$ by the signed-sum formula (`padeDenominator_eq_signed_sum`, kernel-verified, `GlobalArithmeticBounds.lean#L1133`). The table is an exact rational expansion of $P_\rho$ (`E-checks.py` D4 reproduces it; it also verifies $Q_{4t+\rho}\equiv P_\rho(t)\pmod{16}$ for $t<150$).

(2) $f_\rho(r)-f_\rho(s)=(r-s)\big(c_{\rho,1}+\sum_{j\ge2}c_{\rho,j}\sum_{i=0}^{j-1}r^is^{j-1-i}\big)$. The bracket is $c_{\rho,1}+16(\cdot)$ with $v_2(c_{\rho,1})=3$, so it has valuation exactly 3. The same table argument gives $g_\rho$ (for $\rho=3$ it is $f_0(t+1)$, a translate). Finally $v_2(4r-4s)=2+v_2(r-s)$ turns this into $1+v_2(k-l)$.

(3) By (2), $f_\rho$ induces injective maps $\mathbb Z/2^{m-3}\to(\varepsilon_\rho+8\mathbb Z)/2^m$ between sets of size $2^{m-3}$, so each is bijective (numerics D1, $3\le m\le 13$, all four classes). Pass to the limit for surjectivity. The valuation formula is (2) with $s=t_{\rho,r}$. For $r=Q_m$ with $m\ge0$ the preimage is the integer $(m-\rho)/4$; for $m<0$ use the reflection (e.g. $Q_{-1}=-1$ gives $t_{3,-1}=-1$), the identity $Q_{4t+\rho}=Q_m$ holds on the point $t=(m-\rho)/4\in\mathbb Z$ and uniqueness gives $t_{\rho,r}$. A non-integer $t_{\rho,r}$ occurs iff $r\notin V$ because an integer preimage $t$ means $Q_{4t+\rho}=r$ in the reflected sense.

(4) By (2), $v_2(g_\rho(r)-g_\rho(s))=v_2(f_\rho(r)-f_\rho(s))$, so $\varphi_\rho$ is an isometry. The identity $(Q_k,Q_{k+1})=(R,\varphi_\rho(R))$ is tautological. D2 (44,700 pairs) and D3 test it.

(5) $v_2(Q_k-Q_{k'})=1+v_2(k-k')\le 1+\log_2 2^{g-1}$ would be $<g$ unless $k=k'$. $\square$

### What was checked (exact, no asserts; `E-checks.py`)

| Check | Result |
|---|---|
| A1 Padé determinant $Q_kE_{k+1}-Q_{k+1}E_k=2(-1)^k$, $k<700$ | pass ($k=0$: $3-1=2$; quote this sign, not $2(-1)^{k+1}$, with the indexing $Q_0=Q_1=1$) |
| B1 same-class valuation law, $-300\le k<l<600$ | 100,800 pairs, 0 violations |
| B2 off-class | fails on 40,000/60,000 pairs (formula is restricted) |
| D1 bijection $\Phi_{\rho,m}$, $m\le 13$ (full) / 11 (fast) | pass |
| D2 second-column isometry, $k,l<600$ | 44,700 pairs, pass |
| D4 table of $p_{\rho,j}$ | $(1,-40;\,1,-56;\,7,-120;\,71,56)$, $v_2(p_1)=3$, $\min_{j\ge2}v_2(p_j)=4,5,5,4$ |
| E1 Hensel lift mod $2^{90}$ (full) / $2^{60}$ (fast) of 64 targets $|r|<64$ | verified |
| C2, C3 W2 free-index witnesses $k=375937624308,\ 320274996778$ | reproduced mod $2^{40}$ exactly |

## 2. Application: adjacent binary changes (E1)

Setting of E3a §5, base 2: $u=t_j$, $v=t_{j+1}$, $w=g_{j+1}$, $g=v-u$, $k'$ = balanced index for $v+w$, $c=\sigma_j=\pm1$, $\epsilon=(-1)^{k'}c$. Proposition 5.2: $\beta'\equiv\epsilon Q_{k'}$ and $\alpha'\equiv-\epsilon Q_{k'+1}\pmod{2^g}$, with the **same** sign $\epsilon$ on both columns (G2, 9,656 adjacent pairs of binary $e$ below $2^{19500}$ in fast mode: all pass; G1 integrality, G3 cross determinant also pass). For $\lambda>\sqrt2-1$, $|\beta'|<3\cdot2^{(v-w)/2}$ (G4: max $\beta'^2/2^{v-w}$ is $4.0019$, so the paper's constant 3 has room). `Finite certificate` only: no λ-marked pair with $t\ge64$ occurs below position 19,500 (λ ≥ 0.1), so these checks test the *identities*, not the marked regime.

### Theorem S (tower sparsity of adjacent marked pairs of bounded type) — `Paper proof`, depends on E3a Prop 5.2(3) (paper) and Sublemma L(2)

Fix $\lambda\in(\sqrt2-1,1]$ and an integer $h\ge1$. Call an adjacent λ-marked pair $(j,j+1)$ with $t_j$ large *of type ≤ h* if $|\beta'|<2^h$, which is the same as $|\text{centered residue of }Q_{k'}\bmod 2^g|<2^h$. Put $\gamma(v)=\lambda v/(1+\lambda)$. Then:

1. A pair of type ≤ h determines a class $(\rho,r)$, $\rho=k'\bmod4$, $r=\epsilon\beta'$ odd, $r\equiv\varepsilon_\rho\ (8)$. There are at most $2^{h}+4$ classes.
2. If two distinct pairs $i<i'$ lie in the same class, then $v_{i'}\ \ge\ 2^{\gamma(v_i)-1}-1$.
3. Consequently the number of adjacent λ-marked pairs of type ≤ h with $v\le X$ is at most $(2^h+4)(\log^*X+C_\lambda)$.

*Proof.* (1) $Q_{k'}$ is odd and $Q_{k'}\bmod 8$ is determined by $\rho$ (B3). (2) For a marked change $g_j\ge\lambda u$, so $g\ge\lambda v/(1+\lambda)=\gamma(v)$. A later pair has larger $v$ hence larger $\gamma$, so both $Q_{k'_i}$ and $Q_{k'_{i'}}$ are $\equiv r\pmod{2^{\gamma(v_i)}}$. For $i\ne i'$ the balanced indices differ at large scale: the second end of $i'$ is itself marked, so $t_{j'+2}\ge(1+\lambda)t_{j'+1}\ge(1+\lambda)t_{j+2}$ while $\log_2(Q_{k+1}/Q_k)=O(\log k)=o(t_{j+2})$. Same class mod 4 and L(2) give $1+v_2(k'_{i'}-k'_i)\ge\gamma(v_i)$, hence $k'_{i'}\ge2^{\gamma(v_i)-1}$. Since $Q_k\ge2^k$, $k'\le(v+w)/2$, and $w\le v+1$ (the all-start cap `GF-469`), $k'_{i'}\le v_{i'}$. (3) Within a class the positions at least iterate $v\mapsto2^{\lambda v/(1+\lambda)-1}-1$, which takes $\log^*X+O_\lambda(1)$ steps to pass $X$. $\square$

**What it does and does not say.** It is a rigorous, *new* conclusion about the same-index 2-adic structure: pairs whose second gap is a near doubling ($w\ge v-2h+O(1)$) are tower-sparse once the residue class is fixed, so the exact obstruction for bounded $h$ is a 2-adic Liouville statement (below), far stronger than the logarithmic bound that Thm 3.3 supplies at $h=1,2$. It beats the trivial count $O(\log X)$ of adjacent marked pairs only while $2^h\log^*X=o(\log X)$, i.e. for $h<\log_2\log X-\omega(1)$. It does **not** settle E3a L1 (fixed $M$, all λ), and says nothing for pairs with typical $h\approx(v-w)/2$.

### Which bounded-$h$ targets are closed

With $|r|<8$ ($h=3$) the classes are $(0,1),(1,1),(1,-7),(2,-1),(2,7),(3,-1)\in V$ and $(0,-7),(3,7)\notin V$ (E1 output). Sublemma L(3) closes the six value-set classes **unconditionally**: $g\le1+\log_2(k'+|m|)$ is incompatible with $g\ge\gamma(v)$, $k'\le v$, for large $v$. This extends the $h\le2$ exclusion of W2 Cor 3.4(1) to every bounded-$h$ target in $V$ (for $h=3$ it removes $r=\pm1,\ 7,\ -7$ except the two classes above). The two remaining classes $(3,7)$ and $(0,-7)$, and in general every class $(\rho,r)\notin V$, reduce to:

> **(L$_{\rho,r}$)** $\ \limsup_{n\to\infty}\ v_2(n-t_{\rho,r})/n\ >0$ would be needed for infinitely many such pairs. Because $g\ge\gamma(v)\ge c\,k'$, an infinite family forces $t_{\rho,r}$ to be approximated by integers $n$ to 2-adic precision $2^{-cn}$ (exponentially small in the height $n$), not merely $2^{-C\log n}$.

Numerics (E-section, 64 targets $|r|<2^6$, lifts mod $2^{60}$/$2^{90}$): for every non-value target the minimal admissible index $k'=4(t\bmod2^{g-3})+\rho$ has bit length $54$ at $g=60$ (the unrestricted-lift minimum over targets, vs $\log_2 60\approx5.9$ needed by an actual late pair), and the **second column at the same lift** has centered bit length $\ge53$ of 60: the joint image of $(Q_k,Q_{k+1})$ over *all* lifts misses the box $\{|r|<2^6,\ |s|<2^{50}\}$ modulo $2^{60}$ for every non-value target. This is a finite measurement; it shows the two columns do not conspire at precision 60, and it is a consequence of the isometry plus randomness, not a theorem about larger $g$.

### Free-index witnesses

The two witnesses $375937624308,\ 320274996778\pmod{2^{40}}$ are the lifts of $r=9$ (class 0) and $r=-9$ (class 2) at $g=40$; they have $\log_2 k\approx38.5$ vs $g-1=39$, i.e. maximal height for their precision, exactly as L(5) predicts, and are incompatible with any balanced index ($k'\approx v/\log v$ with $g\ge v/3$). They test only the claim "the single-column image forbids runs", which is false (W2 Cor 3.4(2) already says so). With L(4) they also show the freedom of "choosing the second column afterwards" is not available.

## 3. What the coupling cannot do and what remains

* **Same-lift coupling is a tautology 2-adically.** Imposing both $Q_{k'}\equiv\epsilon\beta'$ and $Q_{k'+1}\equiv-\epsilon\alpha'$ is the single condition $\varphi_\rho(\epsilon\beta')\equiv-\epsilon\alpha'\ (2^g)$; $\alpha'$ is then forced by $\beta'$ and $k'$ through $\alpha'Q_{k'}+\beta'Q_{k'+1}=2^{v+1}$ (real equation), which only re-derives Prop 5.2(1).
* **The new content is Archimedean**: $|\alpha'|\lesssim k'\,2^{h}$ requires $Q_{k'+1}$ to have its own equal-bit run at the same place. By the recurrence $Q_{k'-1}=Q_{k'+1}-(4k'+2)Q_{k'}$ the three columns $Q_{k'-1},Q_{k'},Q_{k'+1}$ all have centered residues of size $\lesssim k'2^h$ (checked as an algebraic consequence, not a restriction beyond the first two). Propagating $m$ steps costs a factor $(4k')^m$, so the run condition is non-void for $m\le (g-h)/\log_2(4k')$ consecutive columns.
* **Unproved gap.** For $(\rho,r)\notin V$ (or unbounded $h$) the claim that $t_{\rho,r}$ is not a 2-adic Liouville-type limit of small integers has no available proof here. A Baker-type bound for $v_2$ of a *P-recursive* (non constant-coefficient) sequence at a fixed target is not in the literature I can cite.
* **Lean.** Not attempted. A Lean-ready decomposition: (i) `padeDenominator` coefficient valuations $v_2(T_{\rho,n}\text{-coeff})\ge\lfloor n/2\rfloor+s_2(n)$ via content of $\prod(4t+m)$; (ii) the finite table by `decide`/`norm_num` on $P_\rho$; (iii) isometry as an `Int` statement ($2^{3+m}\mid f(r)-f(s)\Leftrightarrow 2^m\mid r-s$) by induction using `padeDenominator_shift_congr` (`Phase64DecimalEuler.lean#L98`) for the recurrences mod 16. The statement is restricted-integer ($k\equiv l\bmod4$, $k,l\ge0$) and avoids $\mathbb Z_2$ altogether: *for all $t\ne s$ in $\mathbb N$, $v_2(Q_{4t+\rho}-Q_{4s+\rho})=3+v_2(t-s)$*.
