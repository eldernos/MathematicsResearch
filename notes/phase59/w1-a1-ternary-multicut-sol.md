# Phase 59 Wave I · Ternary return gaps force a trit at a smaller cut

Track `W1-A1-TernaryMultiCut`. The verified mathematics baseline is `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`. The working branch starts from its verification receipt `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`.

**Paper proof.** Let $x=\sqrt d$, $d\in\{5,2\}$, $q_m=3^m$, $P_m=\lfloor q_m x\rfloor$, $u_m=q_m x-P_m$, and $D_m=dq_m^2-P_m^2$. Let $a_i$ be fractional ternary trit $i\ge1$. Suppose cut $m\ge1$ ends in a nonzero trit. The next nonzero trit is a `2` at $n=m+j$, and the next nonzero trit after $n$ is at $n+\ell$. If $3\le j\le m$, set $s=m-j$. Then

$$
\begin{array}{ll}
d=5,\ \ell\ge s+3,\ s\ge1 &\Longrightarrow a_s=1,\\
d=2,\ \ell\ge s+2,\ s\ge1,\ P_m\ \text{odd} &\Longrightarrow a_s=1,\\
d=2,\ \ell\ge s+2,\ s\ge2,\ P_m\ \text{even},\ (a_{m-1},a_m)=(0,2) &\Longrightarrow (a_{s-1},a_s)=(1,0).
\end{array}
$$

For $d=2$, the same gap hypothesis and $P_m\equiv2\pmod4$ give a `1` somewhere in positions $s+1,\ldots,m$. All these conclusions use the exact floor for the fixed root. They give a direct trigger away from the residue bands at the original cuts. A second bound places the smaller-denominator approximation on an explicitly bounded positive Pell norm (its algebra also covers $j \ge m$, though an elementary one-cut mod-4 norm check already excludes $j \ge m$ for all $j \ge 3$ and $d \in \{2, 5\}$, so $3 \le j < m$ is the entire $j \ge 3$ regime).

**Conditional.** If trit `1` is absent after $M$, the displayed triggers exclude those paired gaps whenever $s>M$, or $s-1>M$ for the `10` trigger. For √5 this gives $\ell\le m-j+2$ for every such pair with $j\ge3$ and $m-j>M$, in both norm parities. For √2 and $m-j-1>M$, the only case left at $\ell\ge m-j+2$ has $P_m\equiv0\pmod4$ and $a_{m-1}=2$. These are pointwise restrictions. Their proof does not need to sum a bonus over marked cuts.

**Open.** Cofinal occurrence of `1` in √5 or in √2 remains open here. A ternary expansion can have all its nonzero gaps small compared with their cut indices, so the paired-gap exclusions do not establish cofinal hits of either √5 forcing band or the √2 narrow band. [`OB-02`](../../docs/benchmarks/occurrence-benchmarks.toml#L35) remains open.

## 1. Eliminate the same prefix at three cuts

**Paper proof.** Irrationality gives $0<u_m<1$, $0<D_m<2P_m+1$, and $D_m=(2q_m x-u_m)u_m$. Appending a block of length $j$ and integer value $w$ gives

$$
P_{m+j}=3^jP_m+w,\qquad D_{m+j}=3^{2j}D_m-2\cdot3^j wP_m-w^2.
$$

For successive blocks of lengths $j,k\ge1$ and values $w,v$, put $A=3^j$, $B=3^k$, $\Delta_1=D_{m+j}-A^2D_m$ and $\Delta_2=D_{m+j+k}-B^2D_{m+j}$. Substituting $P_{m+j}=AP_m+w$ and eliminating $P_m$ gives

$$
w\Delta_2-Bv\Delta_1=-wv(Bw+v). \tag{1}
$$

This includes a zero word without division by its value. In an all-zero block $D_{m+j}=3^{2j}D_m$. For any prescribed nested words, the terminal floor bracket already implies every earlier one. The terminal prefix cell lies in each of its ancestor cells, and each floor bracket is equivalent to membership in its cell. Consequently a linear intersection of the nested floor intervals alone adds no test. The useful extra step is to combine the norm identities with a different rational approximation to the same root.

For the two gaps defined above, the first block is $j-1$ zeros followed by a `2`. With $A=3^j$, define the integer $K$ by

$$
K=A D_m-4P_m=\frac{D_n+4}{A}>0,\qquad K\equiv-4P_m\pmod A. \tag{2}
$$

At the nonzero cut $m$, both $P_m$ and $D_m$ are units modulo 3. Consequently $K$ is also a unit modulo 3 and $v_3(D_n+4)=v_3(4P_m+K)=j$ exactly. Since $u_n<3^{1-\ell}$, the floor gives the strict bounds

$$
3^\ell D_n<6x\,3^n,\qquad K<6x\,3^{m-\ell}+\frac4A. \tag{3}
$$

The two bounds in (3) also work when the next nonzero is `1`. If the previous return to $m$ was also `2` after a gap of length $h\ge1$, then $P_m\equiv2\pmod{3^h}$. Thus $K\equiv-8\pmod{3^t}$, where $t=\min(h,j)$. If $t\ge3$, this gives $D_n\ge A(3^t-8)-4>2A3^t/3$. Together with (3) and $9x<27$, it yields the three-gap restriction

$$
\ell\le m-t+2. \tag{4}
$$

There is an exact sieve modulo $8A$. Here $A^{-1}\equiv A\pmod8$, and $K\equiv A[d-(AP_m+2)^2+4]\pmod8$, because $9^n\equiv1\pmod8$. Combine this with (2) by the Chinese remainder theorem. If $K_0$ is the smallest integer in the class with $AK_0>4$, then $3^\ell(AK_0-4)<6x\,3^n$ is necessary. The weaker congruence modulo $3^t$ suffices for (4).

## 2. An upper approximation with a smaller power of 3

**Paper proof.** Take $j\ge3$. Set $H=3^{\max(m-j,0)}$, $J=3^{\max(j-m,0)}$, and $g=\gcd(JD_m,4H)$. The reduced upper approximation has numerator $U=JD_m/g$, denominator $V=4H/g$ and positive integer norm $E=U^2-dV^2$. Indeed,

$$
\frac UV=\frac{AD_m}{4q_m}=\frac{P_m+K/4}{q_m},\qquad
\frac UV-x=\frac{K-4u_m}{4q_m}>0. \tag{5}
$$

For the strict inequality, $u_m=(2+u_n)/A<3/A$, so $4u_m<12/27<1\le K$. Also $D_m=(2q_m x-u_m)u_m<6q_m x/A$, yielding $U/V<3x/2$. The factorization of $E=V^2(U/V-x)(U/V+x)$, (3), and $K=D_n/A+4/A\le D_n/(A-4)$ now give

$$
1\le E < \frac{10xH^2K}{g^2q_m}
       < \frac{60d}{g^2}\frac{A}{A-4}\,3^{2\max(m-j,0)-\ell}. \tag{6}
$$

The bound on $K$ uses $D_n=AK-4\ge A-4>0$. At a nonzero cut $3\nmid P_m$ and $D_m\equiv2\pmod3$, so $g=\gcd(D_m,4)$ even when $j>m$. For √5, odd $P_m$ gives $D_m\equiv4\pmod8$ and $g=4$. An even $P_m$ gives an odd norm and $g=1$. For √2, even $P_m$ gives $D_m\equiv2\pmod4$ and $g=2$. An odd $P_m$ gives an odd norm and $g=1$. In particular $A/(A-4)\le27/23$, and

$$
\begin{aligned}
\ell &\le 2\max(m-j,0)+c,\\
c&=5\ (d=5,\ g=1),\quad 2\ (d=5,\ g=4),\quad
4\ (d=2,\ g=1),\quad 3\ (d=2,\ g=2). \tag{7}
\end{aligned}
$$

For example $m=4t,j=3t,\ell=3t$, $t\ge6$, lies below the separate one-cut gap ceilings and has $\ell<m$. It violates (7) in both fields. (Moreover, $j \ge m$ with $j \ge 3$ is already empty for $d \in \{2, 5\}$: $j > m$ forces $D_m < 6\sqrt{d}/3 < 5$ and $D_m \equiv 2 \pmod 3$, hence $D_m = 2$, excluded mod $4$ for $d = 5$ and forcing $9^m - 1 = 2Q^2 \implies m = 1, j = 2 < 3$ for $d = 2$; $j = m \ge 3$ forces $D_m = 11$ for $d = 5$ or $D_m = 8$ for $d = 2$, both excluded mod $4$.) This exclusion is independent of the earlier gap $h$. If $m\ge j$ and $\ell\ge 2(m-j)-C$ for an integer $C\ge0$, (6) places $E$ in the bounded interval $0<E<(1620d/23g^2)3^C$. This is a finite range of norm values, with no bound claimed on the number of solutions of the resulting equations.

### Exact floor lock and direct digit trigger

For $s=m-j\ge0$, (5) gives $D_m-4\cdot3^s x=(K-4u_m)/A$. By (3), $K/A<6x\,3^{s-\ell}+4/A^2<1$ if √5 has $\ell\ge s+3$, or √2 has $\ell\ge s+2$. The constants follow from $A\ge27$, $6\sqrt5/27+4/729<1$, and $6\sqrt2/9+4/729<1$. Hence

$$
D_m=\lceil4\cdot3^s x\rceil,\qquad P_s=\left\lfloor\frac{D_m-1}{4}\right\rfloor . \tag{8}
$$

The second identity follows by taking floors successively at scales $4\cdot3^s$ and $3^s$. The floor class in (8) reads the original trits as follows.

- If $d=5$, then $D_m\equiv0\text{ or }1\pmod4$ and $D_m\equiv2\pmod3$. In the first case $P_s=(D_m-4)/4$ and in the second $P_s=(D_m-1)/4$. Both give $P_s\equiv1\pmod3$.
- If $d=2$ and $P_m$ is odd, then $D_m\equiv1\pmod4$, and the same calculation gives $P_s\equiv1\pmod3$.
- If $d=2$ and $P_m$ is even, then $P_s=(D_m-2)/4\equiv0\pmod3$. When $a_{m-1}=0$ and $a_m=2$, $P_m\equiv2\pmod9$, so $D_m\equiv-4\pmod9$ and $P_s\equiv3\pmod9$. This is the word `10` at positions $s-1,s$ when $s\ge2$. When $P_m\equiv2\pmod4$, $D_m\equiv6\pmod8$ and $P_s$ is odd. Since $P_i=3P_{i-1}+a_i$, at least one trit in positions $s+1,\ldots,m$ is `1`.

The same `10` trigger holds whenever $P_m\equiv\pm2\pmod9$. Under eventual `1`-omission, every sufficiently late nonzero cut ends in `2`, so a preceding zero supplies this congruence.

For √5, $m=4t,j=2t,\ell=2t+3$ with $t\ge3$ and $2t>M$ illustrates the exclusion under eventual omission even in the range left by (7). Infinitely many instances of the upper floor lock with $s\to\infty$ would force infinitely many `1`s in √5. The doubling carry would then give cofinal `0` and `2` in φ, since $2\varphi=\sqrt5+1$ and adding an integer preserves fractional trits. That use of the Lean theorem is a transfer of recurrence once established. [Doubling carry](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L213)

## 3. Joint divisibility at consecutive returns

**Paper proof.** Suppose the two appended blocks both end in `2` with all preceding trits in each block zero. Thus $n=m+j$, $z=n+k$, $A=3^j$ and $B=3^k$. At any odd common divisor of $D_m,D_n,D_z$, the first norm difference gives $AP_m+1\equiv0$ and the second gives $BP_n+1\equiv0$. Since $P_n=AP_m+2\equiv1$, the divisor divides $B+1$ and $d9^n-1$. Conversely these three congruences imply all three norm congruences. For the converse at $m$, $D_n\equiv0$ and $D_n=A^2D_m-4(AP_m+1)$ imply $D_m\equiv0$, as the divisor of $B+1$ is prime to 3. Thus, writing $\operatorname{odd}(a)$ for the positive odd part of $a>0$,

$$
\begin{aligned}
\operatorname{odd}\gcd(D_m,D_n,D_z)
 &=\operatorname{odd}\gcd(AP_m+1,\ 3^k+1,\ d9^n-1)\\
 &\mid\operatorname{odd}\gcd(3^k+1,\ d^k-1). \tag{9}
\end{aligned}
$$

The final bound follows because $9^k\equiv1$ and $d9^n\equiv1$ modulo the divisor. It retains prime powers. For a longer chain the odd common divisor must divide the bound for every pair of consecutive return gaps. If two of the second gaps have different 2-adic orders, their respective $3^k+1$ have no common odd prime factor. For such a prime, the order of 3 must divide $2k$ without dividing $k$, so its 2-adic order equals $1+v_2(k)$. In √2, the genuine cuts $90,92,95$ have odd common divisor 7, so blanket odd coprimality of three successive return norms would be false.

For any cut $m$, let $e=\min(m,v_3(P_m))$. Since $d\equiv2\pmod3$, the scaled norm has $v_3(D_m)=2e$. At nonzero cuts $m\ge1$, $\gcd(P_m,D_m)=\gcd(P_m,d)$. Every odd prime $p\notin\{3,d\}$ dividing the norm at such a cut satisfies $d\equiv(P_m/3^m)^2\pmod p$. Under eventual omission, all late prefixes have the same parity, and the 2-adic orders stated in §2 hold at every late cut. These facts describe the forced prime-power factors and the allowed odd prime divisors relevant to an `abc` application.

## 4. Adverse controls and the unresolved summation step

- **Dense outer-digit sequences.** The inequalities allow small successive gaps, including the alternating `02` pattern and arbitrary dense words with gaps bounded by 2. This says that the new necessary inequalities alone can hold for those gap patterns. A periodic symbolic word is not a genuine infinite fixed-root trajectory. The genuine √5 windows after cuts 297 and 328 are `0220002202000` and `22222022222002`, and the genuine √2 window after cut 669 is `20022220200202220`. The √5 windows have, respectively, odd and even norms throughout. All their actual cut norms obey the floor inequalities and the linked congruences. The previous modular bridge after an arbitrary genuine anchor supplies arbitrary long finite dense words and fails the unmodded floor. [Phase 58 bridge and dense controls](../phase58/w1-a1-ternary-union-sol.md#3-long-exact-modular-survivors-and-a-cycle-in-the-relaxed-graph)
- **Odd $1,3$ low cycle.** Shift to a cut $M\ge1$ after which all trits are outer and write $a_{M+i}=2b_i$. The polynomial for half the tail gives $U_i=3U_{i-1}-4p_i-4P_M b_i$, where $p_i=\sum_{r+t=i}b_rb_t$ counts ordered pairs. In the odd norm branch $U_i\equiv3^i\pmod4$, since $D_M\equiv1\pmod4$. Its two minimal values alternate $1,3$, on which $3U_{i-1}-U_i$ is zero or eight. Because $P_M>2$, every edge between successive minima has $b_i=0$, with $p_i$ equal to zero or two. Such an edge has no forbidden property by itself. A low run immediately after the return at $n$ is bounded by the next gap and therefore by (4), (7) or the stronger exclusion from (8) when their hypotheses apply. For an actual short original-polynomial control, √5 has $T_1,T_2,T_3=3,1,3$, even full prefixes, and appended trits `20` from cut 1 to cut 3. This unshifted polynomial uses $P_0=2$, so its `2` edge does not meet $P_M>2$. [Phase 58 low-cycle calculation](../phase58/w2-ex-ternary-ac-sol.md#optimality-of-the-carry-calculation-and-its-scope)
- **BA-267 exact floors in varying quadratics.** Put `2`s at $2,4,\ldots,2k,6k$, zeros elsewhere through $8k$, and use Phase 58's positive root of $X^2+BX-C$ with $B,C$ chosen for that $k$. Replaying the exact floors at every cut $6k,\ldots,8k$ gives the genuine alternating $1,3$ run over $2k$ consecutive edges. The prescribed word has a gap $4k$ after cut $2k$. With the same word in either fixed square root, $0<D_{2k}<6\sqrt d\,3^{-2k}<1$ for $k\ge2$. This contradicts integrality already at the earlier return. The fixed-square size test uses the known polynomial and its fixed slope. The construction keeps its exact floors for its actual, varying polynomial. [BA-267 exact-floor construction](../phase58/w2-ex-ternary-ac-sol.md#optimality-of-the-carry-calculation-and-its-scope)

**Open.** The restriction on low runs does not give an interval-uniform positive proportion of carry values above the $1,3$ minima. Injectively charging one bounded bonus per marked third-position `2` costs at most a constant times $C_2(N)+1$, where $C_2(N)$ counts `2`s through $N$. No estimate here removes that loss, and no finite graph is used to infer escape. A viable continuation would need a fixed-polynomial estimate that forces the gap triggers at unbounded lower cuts, or one that forces a positive carry surplus on many short gaps where the present descent gives no exclusion.

## Wave II Handoff

- **C2 (`abc` / Subspace).** At a late `2` after a gap $j$, the exact pair is $D_n+4=3^jK$ and $4P_m+K=3^jD_m$. Both $D_n+4$ and $4P_m+K$ have 3-adic order exactly $j$. The second link retains $K\bmod3^j$ and, when the previous return was `2`, $K\equiv-8\pmod{3^{\min(h,j)}}$. If the next gap is $\ell\ge m-C$ for integer $C\ge0$, then $0<K<6\sqrt d\,3^C+4/3^j$, a fixed finite set of quotient values for each $C$. For the primitive norm equation at a nonzero cut, only $\gcd(P_m,d)$ needs removing from the triple $(P_m^2,D_m,d9^m)$, and (9) bounds the odd overlap of three linked norms by a number depending only on the second gap and $d$. These identities do not themselves bound the radical of the remaining part of $K$ or of either norm.
- **A2 (Pell).** Use the upper approximation (5) with numerator $JD_m/g$ and denominator $(4/g)3^{\max(m-j,0)}$. Equation (6) specifies the admissible $E$ with sign $U^2-dV^2=E>0$, and (8) pins the upper numerator before reducing when the next gap is sufficiently long. Start with the small-$E$ regime $\ell\ge2\max(m-j,0)-C$, where the bound (6) reduces the norm values to a fixed finite set. A cofinal return theorem would still have to put the actual power-of-3 denominators into the relevant norm classes or certify visits to the prior residue windows. The long-gap exclusions do not imply that any such visits occur. [Phase 58 Pell windows](../phase58/w1-a2-pell-convergents-astra.md)
- **Strongest surviving controls.** The dense fixed-root windows above pass all applicable floor, congruence and norm tests, including in the odd branch. The fixed √2 triple $90,92,95$ attains a nontrivial odd divisor. The abstract $1,3$ cycle still gives the local carry ceiling, and BA-267 retains arbitrary long exact-floor realizations when the polynomial may vary. These controls leave short-gap avoidance at arbitrarily late cuts unresolved.

## Exact replay and evidence

**Finite certificate.** The [standalone verifier](../../scripts/phase59_w1_a1_ternary_sol.py) reconstructs genuine prefixes by `isqrt` and independently checks the block identities and strict brackets. For each field it checks all cuts $0,\ldots,1024$ for floor brackets and zero-run factors, and all 8,256 block pairs from initial cuts $0,\ldots,128$ with both lengths $1,\ldots,8$. It checks observed returns to a `2` with two earlier nonzero cuts and one later nonzero cut present in the scan. The resulting counts for √5 and √2 are respectively 331 and 364 returns, 46 and 29 upper norm descents, 160 and 189 three-norm gcds, and zero instances of the longer-gap ceiling-lock antecedent. The digit decoding is tested separately at lower-scale cuts $1,\ldots,128$, yielding 18 relevant ceiling classes and 18 direct digit triggers for √5, and 14 classes and 9 triggers for √2. The finite checks also cover three dense genuine windows, the short original-polynomial low cycle, and BA-267 controls with $k=2,4,12,32$. The checks use no seed or randomized procedure.

```sh
python -I -B scripts/phase59_w1_a1_ternary_sol.py
python -I -B -O scripts/phase59_w1_a1_ternary_sol.py
```

Both commands ran on Windows 11 Pro, AMD Ryzen 7 6800H, 64-bit CPython 3.13.13 (Anaconda). Both exited 0, with empty stderr and byte-identical 675-byte raw stdout (9 CRLF-terminated lines). The script hashes before and after agreed. Its AST audit rejects `float`, `complex`, `ast.Div` and `assert`. Nine negative fixtures exercise the audit.

- Script SHA-256 (11,769 bytes) `052cd2c601a32516934ad783cd6a902f92932af760e8754f0ae1f84793a7847b`
- Raw stdout SHA-256 `2739249cac00d4d5393bee3686331c5785d047d41d0185996c7fcc8e0acf7c76`

**External input.** The new fixed-root deductions have no load-bearing external theorem. The existing residue targets for cuts $m\ge12$ are $[0,1/20000]\cup[4/81,1/2]$ for the normalized square residue $r_m=(P_m^2\bmod3^m)/3^m$ of $\sqrt5$ and $[0,1/350]$ for $\sqrt2$. The two narrow bands give joint full-alphabet windows with $\varphi$ and $\sqrt8$ respectively. The trit trigger (8) instead reads a smaller cut directly. [Phase 58 raw bands](../phase58/w1-a1-ternary-union-sol.md#1-forcing-endpoints-and-exact-nonvanishing) · [Phase 58 companion windows](../phase58/w2-ex-ternary-ac-sol.md#3-a1--a2--exact-rational-budgets-at-a-common-cut)

**Proof audit.** Author self-review checked the sign of the upper approximation, nesting of all floor cells, the $j>m$ denominator case, the dyadic cases and the converse in (9). The `10` case uses the specified `02` at cut $m$, or the norm congruence in the floor-lock proof. The finite replay is bounded evidence. Cross-model review is not independent human peer review.
