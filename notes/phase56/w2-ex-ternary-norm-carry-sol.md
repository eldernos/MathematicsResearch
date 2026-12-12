# Phase 56 W2-Ex-TernQ — Two-cut residues and same-cut carries

**Paper proof with finite certificate.** At every depth $n\ge14$, every outer-digit core after a genuine prefix of $\varphi,\sqrt2,\sqrt5,\sqrt8$ loses at least $38,63,80,15$ nine-trit suffixes followed by 0 to a square-residue test at $2n$. Under eventual omission of 1 in the companion, the same-cut carry lifts its norm residue to modulus $2\cdot3^m$. At depth $n\ge18$ this gives ten-trit branching caps $939,960$ for the pairs with $\sqrt5,\sqrt8$ as the avoiding companion. Joint omission of 1 by the two members of either pair is impossible. An explicit irrational outer-digit word passes both required residue arcs and the balanced congruences at every cut, with infinitely many eligible even cuts.

**Open.** OB-02 remains open. The proof requires recurrence of the genuine branch in a region where the norm test charges a 1. [Occurrence benchmarks](../../docs/benchmarks/occurrence-benchmarks.toml)

Fractional trits are numbered from 1. We use $t=\varphi-1$ for its norms and residues. Integer translation preserves fractional digits, centered tails, and square residues modulo $3^m$. [Wave I](w1-ternary-quadratics-astra.md) · [R1 repair](r1-ternq-review-grok.md) · [Phase 52, Theorems G and T](../phase52/w1-t-ternary-phi-opus.md) · [Phase 55, §4](../phase55/w2-ex-q-conv-exchange-astra.md)

## 1. Two-cut identity and ordinary-digit test

**Paper proof.** Let $t$ be the larger root of $X^2+BX+C$, $D=2t+B$, and set $q=3^n,\ h=q^2$, $P=\lfloor qt\rfloor,\ M=\lfloor ht\rfloor$, $u=qt-P,\ v=ht-M,\ V=M-qP$. Then $qu=V+v$, $0\le V<q$, and

$$
2Pu+u^2=-P^2-B(M+v)-Ch,\qquad
M^2\bmod h=(2qPV+V^2)\bmod h.
$$

The square congruence follows for every floor sequence. The first identity uses the polynomial. For $\sqrt d$ with $d=2,5,8$, the mixed term is exactly $dq^2-P^2$. For $\varphi-1$ it has fractional part $1-v$ and floor $q^2-P^2-M-1$.

At an arbitrary cut $m\ge4$, now let $h=3^m,\ M=\lfloor ht\rfloor,\ v=\{ht\}$ and $r=(M^2\bmod h)/h$. Evaluating the polynomial at the floor gives

$$
 M^2+B hM+Ch^2=-hDv+v^2,\qquad
 r=\{-w\},\qquad w=Dv-v^2/h.
$$

If digit $m+1$ is 0, then $0<v<1/3$. The following closed arcs for $r$ imply digit **1** at $m+2$, in the order $\varphi,\sqrt2,\sqrt5,\sqrt8$.

$$
 [52,73]/100,\qquad [39,67]/100,\qquad [5,45]/100,\qquad [1,11]/100 .
$$

For an arc $[a,b]/100$, $w$ belongs to a nonnegative integral translate of $J=[1-b/100,1-a/100]$. In all four cases,

$$
 D/9<\inf J,\qquad
 \sup J<2D/9-1/(9\cdot81),\qquad
 D/3<1+\inf J.
$$

These inequalities follow by squaring rational brackets for $D=\sqrt5,2\sqrt2,2\sqrt5,4\sqrt2$. The last inequality excludes the wrapped translate of $J$, including for $\sqrt8$ where $w$ can exceed 1. The first two then give $1/9<v<2/9$, hence digit 1 at $m+2$.

If the two digits at $m,m+1$ are `20`, the carry drops, the balanced digit at $m$ is $-1$ and the centered tail equals $v$. The next balanced gap $g$ is 1 or 2 since $v>1/9$. In the Wave I normalization $R_m=3^g w/D$. The brackets also give $3\sup J/D<2/3-1/162$ and $9\inf J/D>1+1/162$. For $g=1$ this is a low flag charging $m+2$, and for $g=2$ it is a high flag charging the same endpoint. The residue test only needs the next digit 0. The preceding digit 2 supplies the balanced start for the flag interpretation.

## 2. Uniform suffix loss and branching caps

**Paper proof.** Fix a genuine depth-$n$ prefix, choose $m\ge n+9$, and take any intervening outer-digit core of length $m-n-9$. Let $M_0$ reserve nine zeroes and replace them by a suffix of integer value $z$ ending in 2. Append a 0 at $m+1$. Both $M_0/h$ and $(M_0+z)/h$ lie in the same depth-$n$ interval as $t$. The square perturbation is bounded by

$$
\left|\frac{(M_0+z)^2-M_0^2}{h}-\lambda z\right|
\le z\left(\left|\frac{M_0}{h}-t\right|+
           \left|\frac{M_0+z}{h}-t\right|+|2t-\lambda|\right)
<\frac{2z}{3^n}+\frac{z}{10^8}.
$$

Here $\lambda$ has numerator $123606797,282842712,447213595,565685424$, respectively, over $10^8$, and $\lambda<2t<\lambda+10^{-8}$. The second endpoint in the bound retains $z^2/h$. Since $z\le19682$, the error is less than $9/1000$ at depth 14 and $3/10000$ at depth 18. The estimate works on circles of period 1 and 2. At $m=2n$, each core has length $n-9$.

**Finite certificate.** For the 256 suffixes ending in 2, count translated $\lambda z$ in the trimmed arc over every translation. All entries below use the root order from §1.

- At $n\ge14$ the minima are $38,63,80,15$. Restricting the dictionary to words without `000` or `222`, the 28 words starting with 0 give $3,5,8,0$, and the 27 starting with 2 give $3,4,7,0$. A core whose runs have length at most two can use the dictionary starting opposite its last trit.
- At $n\ge18$ the unrestricted minima are $43,67,83,20$.

Each arc is trimmed by the certified error at both ends. For a point $p$ translated by $s$ modulo period $T$, membership in the half-open trimmed arc $[l,u)$ starts at $l-p$ and ends at $u-p$ modulo $T$. The checker tallies coincident endpoints, includes the wrap cell, and reproduces the minimum by a separate midpoint census. Residues and boundaries use denominator $10^8$.

**Paper proof with finite certificate.** Each counted suffix forces digit 1 at $m+2$ in a genuine extension. Thus the outer-only trees have at most $986^k,961^k,944^k,1009^k$ surviving words of length $10k$, respectively. Apply the test at the penultimate position of each block and allow one extra trit past the final block for a finite avoidance interval. The square estimate uses the fixed genuine anchor for all cores. A rejected word remains extendible as an irrational outer-only word in the unrestricted symbolic tree.

## 3. Same-cut coupling and additional exclusions

**Paper proof.** Use $x=\varphi-1,\ y=2x+1=\sqrt5$ or $x=\sqrt2,\ y=2x=\sqrt8$, writing $y=2x+K$. At $h=3^m$ let $M_x,M_y$ be the floors, $A_x,A_y$ the nearest integers, $\tau=hx-A_x,\ \sigma=hy-A_y$, and $c=\lfloor2\{hx\}\rfloor$. Set $Q_x(H)=H^2+BhH+Ch^2$, and define $Q_y(H)$ with the companion polynomial. The exact transport is

$$
\begin{aligned}
M_y&=2M_x+Kh+c,&
Q_y(M_y)&=4Q_x(M_x)+c(4M_x+2Bh)+c,\\
\delta&=\lfloor2\tau+1/2\rfloor,&
A_y&=2A_x+Kh+\delta,\\
\sigma&=2\tau-\delta,&
Q_y(A_y)&=4Q_x(A_x)+\delta(4A_x+2Bh)+\delta^2.
\end{aligned}
$$

Use $F_y(2X+K)=4F_x(X)$ for the two polynomials and expand at the integer shifts. At every cut $Q_x(A_x)/h=-D_x\tau+\tau^2/h$ and $Q_y(A_y)/h=-2D_x\sigma+\sigma^2/h$. The centered norms couple even when the roots have different next balanced gaps. If $|\tau|<1/4$, then $\delta=0,\ \sigma=2\tau$, and $Q_y(A_y)=4Q_x(A_x)$. The digit-1 regions at position $m+1$ are $|\tau|>1/3$ for $x$ and $1/6<|\tau|<1/3$ for $y$. Irrationality excludes the rational boundary points. Joint eventual omission of 1 makes $|\tau|<1/6$ at every late cut. Then every late balanced digit is zero, since the next one is the nearest integer to $3\tau$, which would make $x$ rational.

The carry table shows that the support of $b_j=A_{x,j}-3A_{x,j-1}$ is the disjoint union of the one-endpoints in $x$ and $y$. A 1 in $x$ gives a balanced nonzero with unchanged carry. A 1 in $y$ is a flip and also gives a balanced nonzero. In all other cases $b_j=0$. Under eventual omission of 1 in either root, all late nonzero $b_j$ are ones in the other. Indexing each high flag by its charged endpoint, the two sets of high flags are disjoint. In either avoidance case the remaining root charges all such endpoints up to Wave I's effective bound on misses and boundary terms.

Let $S_x(N)$ count nonzero $b_j$ for $1\le j\le N$ and let $H_t(N)$ count high flags in complete four-position windows of $t$ through $N$. Summing Wave I's effective miss bounds gives

$$
 0\le S_x(N)-H_x(N)-H_y(N)\le 6+4(1+\lfloor\log_2 N\rfloor)
 \qquad(N\ge1).
$$

**External input.** Ridout's power-denominator estimate is $\|3^m t\|>c(t,\epsilon)3^{-\epsilon m}$ for real algebraic irrational $t$. Wave I uses it to make the missed high endpoints finite for each quadratic. It also gives $j-i=o(i)$ at consecutive nonzero balanced positions by $|\tau_i|<\tfrac32\,3^{i-j}$. Hence in either avoidance case the remaining root's late charged endpoints have successive gaps $o(i)$ when the earlier endpoint is $i$. [Bennett–Bugeaud, equation (1.2), p. 259](https://personal.math.ubc.ca/~bennett/BeBu-Acta-2012.pdf#page=1) · [Wave I, §3](w1-ternary-quadratics-astra.md)

### When the companion avoids 1

**Paper proof.** The carry is eventually constant. With carry 0 the two $y$-digits $0,2$ correspond to $x$-digits $0,1$, and with carry 1 they correspond to $1,2$. Eventual omission of 1 in $y$ is equivalent to eventual omission of either 2 or 0 in $x$. The companion tree gives the coupled tree by a bijective letter map. At the same cut,

$$
Q_y(M_y)\equiv c\pmod2,\qquad
Q_y(M_y)\equiv M_y^2\pmod h .
$$

Since $h$ is odd, the square residue and the carry recover the lift to modulus $2h$. At a `20` cut, $0<-Q_y(M_y)/h=w<2$, so $s=(Q_y(M_y)\bmod2h)/h$ determines $w=2-s$. The lift is also available directly from the companion prefix.

Use additional closed $w$-arcs $[50,54]/100,[96,99]/100$ for $\sqrt5$, and $[65,85]/100,[104,124]/100$ for $\sqrt8$. They lie strictly between $D_y/9$ and $2D_y/9-1/(9\cdot81)$, so they force digit 1 at $m+2$ when $m+1$ is 0. Their reductions $\{-w\}$ are disjoint from the primary arcs. For counting, translate the suffix family on the circle of period 2, adding $C_y h$ to $M_y^2/h$. Both companions have $B_y=0$. Trim the reflected arcs $s=2-w$ by $3/10000$.

**Finite certificate.** At $n\ge18$ the lifted dictionaries lose at least 2 and 44 further extensions, in addition to the primary minima 83 and 20. The ten-trit caps are $1024-83-2=939$ and $1024-20-44=960$. This improves the bounds $941^k,1004^k$ at the same anchor depth to $939^k,960^k$ after $k$ blocks, with upper exponential rates $(\log939)/10,(\log960)/10$ per trit.

### When $x$ avoids 1

**Paper proof.** On an outer-only $x$-tail, the trit at $m+1$ fixes the carry at $m$, equal to 0 for a 0 and 1 for a 2. A proposed `2000` at positions $m,\ldots,m+3$ fixes $c_m=0$ and both companion trits at $m+1,m+2$ to 0. If $r_x=(M_x^2\bmod h)/h$, the floor coupling gives $r_y=\{4r_x\}$. The companion arc then rejects `2000` whenever $\{4r_x\}$ lies in that arc. For a genuine outer-only extension of `200`, it forces digit 2 at $m+3$.

**Finite certificate.** At $n\ge18$ intersect the four preimages of the companion arc under multiplication by 4 on the circle with the complement of the primary $x$-arc. Trim each component by $3/10000$. The same 256-word dictionaries give minima of 54 for $\varphi$ and 11 for $\sqrt2$, disjoint from the primary exclusions at the same square cut. At a twelve-trit horizon each primary loss accounts for four words and each new loss accounts for one. The caps at this horizon are $4096-4\cdot43-54=3870$ and $4096-4\cdot67-11=3817$. This compares the two sets of exclusions at the same horizon.

## 4. Control and first missing implication

**Finite certificate.** The inherited Thue–Morse gap control starts with nearest integer 1, balanced trit $+1$ at position 1, alternating signs and nonzero positions given by the cumulative sums from $k=0$ of $1+(\operatorname{popcount}(k)\bmod2)$. It passes the balanced congruence for all four polynomial rows. Over $14\le n\le2047$ the four primary arcs reject it at 140, 191, 276 and 62 cuts, respectively, with first rejections at $n=24,15,18,63$. [Phase 55 control](../phase55/w1-q-allbase-priority-astra.md)

**Paper proof.** A surviving control is
$$
 \xi=\sum_{k\ge0}2\cdot3^{-m_k},\qquad m_k=28\cdot2^k .
$$
Its ordinary digits are 2 exactly at the $m_k$ and 0 elsewhere. The unbounded gaps and infinitely many 2s exclude eventual periodicity, hence $\xi$ is irrational. At a cut $i$ its carry is 1 exactly when digit $i+1$ is 2. Thus its balanced nonzeros are $+1$ at $m_k-1$ and $-1$ at $m_k$. For successive nonzeros $i<j$ with $g=j-i$, the nearest numerator satisfies $A_j\equiv b_j+3^g b_i\pmod{3^{g+1}}$. Since $i\ge1$, terms $B3^j A_j+C3^{2j}$ vanish in the modulus. Squaring with $b_j b_i=-1$ gives $(Q_j-1)\bmod3^{g+1}=3^g$ for every pair and all four polynomials evaluated on the control.

Every `20` cut is $m=m_k$, and all are even. Let $S$ be the sum strictly before $m$ and $h=3^m$. Then $M=hS+2$, and $hS^2$ is integral since $m\ge2m_{k-1}$ for $k\ge1$, with $S=0$ in the first case. Since $S<3^{1-28}$,
$$
 r=\{M^2/h\}=4S+4/h<16/3^{28}<1/100 .
$$
This passes both requested primary arcs at every $n\ge14$ and all four primary arcs even with odd later cuts included. Also $4r<1/100$, so the companion-circle exclusions for an outer-only $x$ pass. There are infinitely many eligible cuts, starting at $n=14$. The control's gaps violate the sublinear restriction from Ridout. Imposing the exact mixed-term identity on a candidate word at arbitrarily large cuts would already force the root equation, by dividing by $q^2$ and taking the limit.

**Open.** A concrete sufficient implication is that the genuine root has `20` at arbitrarily large $m=2n$ with $r_m$ in its primary arc. The uniform suffix loss gives no criterion that sends the genuine branch into an excluded cylinder. The equivalent high-flag target, using Ridout, is unbounded charged endpoints on each actual root whose middle digit is sought. OB-02 in full requires this for both $\sqrt2$ and $\sqrt8$ on their own subsequences. The $\sqrt2$ flags supply the middle digit and the $\sqrt8$ flags supply the two outer digits by alternating carries.

## 5. Wave III Lean specification

**Paper proof.** Reuse `wordAt 3 1 x n` and `wordCount 3 1 x d N` in `NormalityChecker.SimpleNormalityKernel`. Lean's index $n$ represents paper position $n+1$.

~~~lean
open NormalityChecker.SimpleNormalityKernel

noncomputable def ternaryPrefix (x : ℝ) (n : ℕ) : ℤ :=
  ⌊(3 : ℝ) ^ n * x⌋

noncomputable def ternaryDoubleCarry (x : ℝ) (n : ℕ) : ℤ :=
  ternaryPrefix (2 * x) n - 2 * ternaryPrefix x n

def TernaryRecurs (x : ℝ) (d : ℕ) : Prop :=
  ∀ K : ℕ, ∃ n : ℕ, K ≤ n ∧ wordAt 3 1 x n = d
~~~

1. Prove $c_n\in\{0,1\}$ from $0\le\operatorname{fract}<1$ and floor translation. Prove $(\texttt{wordAt 3 1 x n}:\mathbb Z)=p_{n+1}-3p_n$ by expanding `shift`. At index $n$ with $a=d_{n+1}(x), e=d_{n+1}(2x)$, obtain $e=2a+c_{n+1}-3c_n$. Enumerate the six cases using $a,e<3$ and the carry bits. Upward flips have $(a,e)=(0,1)$ and downward flips $(2,1)$. Equal carries give $e\ne1$. Constant carry 0 permits $a=0,1$, and constant carry 1 permits $a=1,2$.
2. In `Finset.range N` count upward and downward flips as naturals $F_0,F_2$. With $M=\texttt{wordCount 3 1 (2*x) 1 N}$, prove $F_0+F_2=M$ and $(F_0:\mathbb Z)-(F_2:\mathbb Z)=c_N-c_0$ by telescoping $\sum_{n<N}(c_{n+1}-c_n)$. The exact endpoint equalities are $2(F_0:\mathbb Z)=(M:\mathbb Z)+c_N-c_0$ and $2(F_2:\mathbb Z)=(M:\mathbb Z)+c_0-c_N$. These hold at $N=0$. As the endpoint difference is between $-1$ and 1, the smaller flip count is $M/2$ in natural division. Each $F_d\le\texttt{wordCount 3 1 x d N}$ for $d=0,2$, giving the minimum bound.
3. Prove the suffix endpoint identity on $[K,N)$ by subtracting prefixes. Arbitrarily late flips force arbitrarily late flips of both orientations, since a suffix permitting only one orientation has at most one flip. Conversely if digit 1 stops in $2x$, the carry is eventually constant and excludes one of 0 and 2 in $x$. Thus $(\texttt{TernaryRecurs x 0}\land\texttt{TernaryRecurs x 2})\leftrightarrow\texttt{TernaryRecurs (2*x) 1}$. Conjoin $\texttt{TernaryRecurs x 1}$ for the full-alphabet equivalence.
4. Specialize using $2\,\texttt{goldenRatio}=1+\sqrt5$ and $2\sqrt2=\sqrt8$. Normalize the integer shift in the first identity by floor translation. The existing `wordAt_add_int` lemma in `GlobalArithmeticBounds.lean` is private. Supply a local proof or expose it in the Wave III implementation. For $\varphi$, $c_0=1$ and the odd companion ones select 2, the even ones 0. For $\sqrt2$, $c_0=0$ and the odd ones select 0, the even ones 2. Establish the initial carries by rational square comparisons. The floor transducer works for every real $x$.

[Word definitions](../../NormalityChecker/SimpleNormalityKernel.lean#L65) · [Private integer translation lemma](../../NormalityChecker/GlobalArithmeticBounds.lean#L3370) · [Golden ratio definition](../../NormalityChecker/ClassicalDigitBounds.lean#L1693)

## 6. Finite replay

**Finite certificate.** The verifier uses integers and fractions, has no data files or randomness, and audits its own syntax. Rational enclosures certify the mixed term at every $n=1,\ldots,2047$ on each root, separately from the generic modular decomposition. It checks the same-cut norm coupling, endpoint carries and balanced-support partition through 4096 fractional positions, the finite arc and flag tests, the translated suffix minima, and the two controls. These are finite measurements. Cross-model review is not independent human peer review. [Standalone verifier](../../scripts/phase56_w2_ex_ternary_q_sol.py)

~~~bash
python3 -I -B scripts/phase56_w2_ex_ternary_q_sol.py
python3 -I -B -O scripts/phase56_w2_ex_ternary_q_sol.py
~~~

Both modes exited 0 with byte-identical 1,060-byte stdout and empty stderr on Hail (Linux x86-64, CPython 3.14.4) and Windows (CPython 3.13.13). Hail replayed the exact verifier bytes through a memory-backed file descriptor. The source was stable across runs at base commit `12f22054afed354b832fb07b5944111a8ea523c9`. Only the lane note and verifier were written in the repository.

- Verifier SHA-256 `91ccd04ce9199180624ade2f40205c97b025d2c9c8d86eee6269a487a5d81893`
- Stdout SHA-256 `b36a4762fb0c8a44ce91d2edd4c5d1e9e5edd955f76b41140a642ff725e59634`
- Empty stderr SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
