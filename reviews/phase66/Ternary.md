# Ternary returns, corrected cuts and a limitation of finite Padé windows

**Open.** Neither ternary 1 in $e$ nor ternary 1 in $2e$ has been proved recurrent here. The latter would give both outer trits of $e$ by the [Phase 56 doubling equivalence](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/NormalityChecker/Phase56ClassicalRecurrence.lean#L212-L239). A disjunction does not specify a coordinate.

## C1 and C2

For $y=se$, $s=1,2$, use $P_i=\lfloor3^i y+1/2\rfloor$, $u_i=3^iy-P_i$, $c_i=P_{i+1}-3P_i$. The sign of $u_i$ is the sign of the first nonzero correction from index $i$, by summing the geometric tail. Trit 1 occurs at $i+1$ exactly if $|3u_i|>1$, equivalently if $c_i\ne0$ and the next nonzero correction has that same sign. In particular $|\sum c_i|\ge2$ on a block suffices. These are valid refinements of GF-480.

**C1's single return equation is false for the avoidance model.** Below $1/4$ a magnitude can still exceed $1/6$. Under omission of ordinary 1, a magnitude in $(2/9,1/4)$ gives a nonzero correction followed by an immediate hit. For consecutive hits $p,p+h$ above $1/4$, $h\ge2$, put $v=|u_{p+h}|$. Then

$$
|u_p|=1/3-3^{-h}w,\qquad
w=v\ \text{for opposite signs},\qquad w=1-v\ \text{for equal signs}.
$$

Indeed the first step gives $1-3|u_p|$, the intermediate steps multiply by three until at most one further correction, and this last correction can occur only immediately before the return. Both choices are realized by the inverse contractions in [T2 §1](T2.md). This corrects a general deduction under avoidance. It does not claim eventual avoidance for either multiplier.

With the Padé rows in [Euler.md](Euler.md), $Q_k$ is odd and its residues modulo 3 repeat $1,1,1,-1,-1,-1$ by induction. Write $A_{k,i}=s3^iE_k\bmod Q_k$. For $6s3^i<Q_{k+1}$ the scaled error is below $1/(3Q_k)$. Neither boundary of the middle third can be closer to $A_{k,i}/Q_k$ than this, so the proposed strict inequalities are correct. Multiplying by $Q_{k+1}$ gives $A_{k,i}Q_{k+1}\equiv2(-1)^{k+1}s3^i\bmod Q_k$. Using both columns on the same cut leaves the same trit. The [factorial comparison](check.txt) found 206 and 221 middle digits on 614 cuts each. This is a finite certificate.

## A precise obstruction with growing precision

**Paper proof using an External input.** This version supersedes [T1 §4.2](T1.md) and the unverified exponential-sum step in [T-repair.md](T-repair.md). Retain an actual $q=Q_k$ and a modulus $M$ divisible by 6 and coprime to $q$, for example $6^a$ with $a\ge1$. Let $i_0$ be the first nonnegative cut with $q\le6\cdot3^{i_0}$. Fix $\epsilon>0$ and any positive length $L$ with $M3^L\le q^{1/2-\epsilon}$. For all sufficiently large $k$, **any** prescribed ternary word of length $L$ at this cut can be realized by an irrational $x'$ whose Padé-like rows have all the following properties.

* $Q'_k=q$ and $4k+2<Q'_{k+1}/q<4k+3$.
* Both rows agree with the Euler rows modulo $M$ from $k$ onwards. They satisfy the exact recurrence from the next index, the determinant identity and the alternating error bounds.
* Only the finite prescribed block is controlled. In particular a word avoiding 1 gives parity constancy only over those digits. The surrogate varies with the word and scale. The earlier initialization and the exact integer $Q_{k+1}$ are not retained.

**Proof.** Write $W$ for the base-three integer of the word, $r_e=Q_{k-1}$, and $\lambda=2(-1)^{k+1}3^{i_0}$. Seek $0<r<q$, $r\equiv r_e\bmod M$, and an integer $A$ strictly between $Wq/3^L+1$ and $(W+1)q/3^L-1$, satisfying $rA\equiv\lambda\bmod q$. The one-unit margin on **both** sides is important. As $r$ runs through the progression, $rM^{-1}\bmod q$ runs through a consecutive interval modulo $q$, of length $q/M+O(1)$. The second coordinate lies in an interval of length $q/3^L+O(1)$. Choose integral translates of these intervals modulo $q$. Apply [Shparlinski, Modular Hyperbolas, Theorem 13 and equation (10), pp. 13–14](https://arxiv.org/pdf/1103.2879#page=13) with modulus $q$ and unit product $\lambda M^{-1}$. The count equals $\varphi(q)$ times the two lengths divided by $q^2$, plus $O(q^{1/2+o(1)})$. Since $\varphi(q)\ge q/(1+\log_2 q)$ by ordering the distinct prime factors, the main term dominates. This direct change of variable avoids a progression-specific Kloosterman estimate.

Set $Q'_{k+1}=(4k+2)q+r$. Choose a positive $E'_k$ congruent to $2(-1)^{k+1}r^{-1}\bmod q$ and to $E_k\bmod M$ by CRT. It is already odd. Define $E'_{k+1}=(Q'_{k+1}E'_k+2(-1)^k)/q$. Integrality and both congruences follow immediately, the latter by dividing modulo $M$. Continue both rows by the recurrence. The determinant alternates, so successive fractions differ by $2(-1)^j/(Q'_j Q'_{j+1})$. Their limit $x'$ has $0<(-1)^j(Q'_j x'-E'_j)<2/Q'_{j+1}$ by the alternating series estimate. This excludes a rational limit. Also $3^{i_0}E'_k\bmod q=A$. Since $2\cdot3^{i_0}<q$ eventually, the scaled approximation error is below $1/q$. The two-sided margin now gives the desired word.

The first $m$ complete **original** ranges have $3^L\le 3Q_{k+m}/q$. For $m\le k/8$ the recurrence and $Q_k\ge k!$ give $3^L\le q^{1/8+o(1)}$. Thus even $M\le q^{1/4}$ of the specified type works. The surrogate's range boundaries may move. Extending the prescribed word by one more digit suffices to cover the possible last cut because the ratios of corresponding denominators stay between $1/2$ and 2 by the positive recurrence. For $s=2$ use its own first cut $q\le12\cdot3^{i_0}$ and multiply $\lambda$ by 2. The same argument applies separately, with the new scaled error below $1/q$. There is no simultaneous prescription for both coordinates.

This excludes proofs using just these local hypotheses to force a visit in **every** such window. It leaves arguments using global initialization or a property specific to the actual sequence of residues.

## A sharper transfer

[T2 §3](T2.md) verifies all eight incoming carries for 111 in $8x$. If $W(N)$ counts starts at offsets below $N$, then $W(N)\le4\min_d C_d(N+4;x)$, where $C_d$ counts occurrences of native trit $d$. Assign each start to the first such trit in its five-place window. Five assignments to one position would require a prefix and successor excluded by the table. The perturbed period-four examples prove sharpness. The same note's translation by $1/2$ leaves every even multiple unchanged modulo one, illustrating the need for information about the carry. No required infinite visit property has been established for $8e$.
