# Phase 59 Wave II · Pell moving cuts and ternary return gaps

**Paper proof.** At a selected moving Pell cut, a return ending in `2` inside the common grid with the smaller multiplier has a next-gap ceiling strictly below the threshold for A1's backward `1` or `10` trigger. Beyond the common prefix, A1's positive norm and backward ceiling remove two disjoint classes from the Phase 58 avoiding cover in field 5. The classes leave the prescribed A2 prefix intact and survive A2's rational-endpoint exclusions. Both tests fit on an infinite subfamily. A bounded search also gives genuine target hits and a shared outer-digit prefix that avoids the raw target at its anchor.

This exchange uses the mathematical baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2` and receipt checkout `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`. Trit positions are one-based. [A1 linked norms and backward ceiling](w1-a1-ternary-multicut-sol.md) · [A2 moving Pell cuts and signed CRT lift](w1-a2-pell-early-astra.md)

## 1. The same numerator at all three cuts

**Paper proof.** Let $x=\sqrt d$, with $d=2$ or $5$, and let $\alpha=\lfloor x\rfloor+x$. Write $\alpha^k=P+qx$, $\sigma=(-1)^k$, and $\alpha^{2k}=p+Qx$. Then $Q=2Pq$, $p=2P^2-\sigma=2dq^2+\sigma$, and $p^2-dQ^2=1$. The actual seed is $p\bmod R$ with $R=Q/3^v$ and $v=v_3(Q)$. Its lift to modulus $Q$ is specified by $p\equiv-\sigma\pmod{2P}$ and $p\equiv\sigma\pmod{2q}$. Take the moving cut $m=\lfloor\log_3(2P)\rfloor$, $h=3^m$, and $T=2P-h$. A selected index satisfies $kT\le3P$ and $20T\le q$.

For any cut $t=m+r$ let $W=3^t$, $N_t=\lfloor Wp/Q\rfloor$ and $A_t=Wp-QN_t$. At $t\ge v$, $A_t/3^v=[3^{t-v}p]_R$ is the actual reduced numerator. The signed error on the real lift is $-e_t=-W/(Q\alpha^{2k})$. Write

$$
\varepsilon_t=\frac{W}{Q(p+\lfloor x\rfloor Q)},\qquad 0<e_t<\varepsilon_t.
$$

When $A_t/Q\ge\varepsilon_t$ the true phase lies between $A_t/Q-\varepsilon_t$ and $A_t/Q$. In the whole cover, including its terminal cut, $W\le hR$ and $\varepsilon_t\le h/(p+\lfloor x\rfloor Q)<1$. The last inequality holds since $h\le2P$, $Q=2Pq$ and $p>0$. The exact one-sided floor correction can therefore be made by integer arithmetic, even when the signed bracket straddles zero. Put

$$
\begin{aligned}
F_t&=2pWA_t-A_t^2-W^2, &\delta_t&=\mathbf 1_{F_t<0},\\
P_t&=N_t-\delta_t, &C_t&=A_t+Q\delta_t,\\
D_t&=\frac{2pWC_t-C_t^2-W^2}{Q^2}. &&
\end{aligned}
$$

Indeed $F_t=Q^2(dW^2-N_t^2)$ is nonzero and $Wx\in(Wp/Q-1,Wp/Q)$. Thus $P_t=\lfloor Wx\rfloor$, $D_t=dW^2-P_t^2$, and $u_t=\{Wx\}=C_t/Q-e_t$. For a block of value $w$ and length $j$ we have

$$
C_{t+j}=3^j C_t-Qw,\qquad
P_{t+j}=3^jP_t+w,\qquad
D_{t+j}=3^{2j}D_t-2\cdot3^j wP_t-w^2.
$$

Suppose cut $a=m+r$ itself ends in a nonzero trit ($3 \nmid P_a$), the next nonzero return is a `2` at $n=a+j$, and the following nonzero trit is at $n+\ell$. Put $A=3^j$ and $K=AD_a-4P_a$. Then $D_n+4=AK$, $K>0$, and $v_3(D_n+4)=j$, since $P_a$ is a unit modulo 3. Also $D_n<6x3^{n-\ell}$ because $u_n<3^{1-\ell}$. This gives $K<6x3^{a-\ell}+4/A$.

If $w'$ is the nonzero digit at $n+\ell$, set $A'=3^\ell$, $\Delta_1=D_n-A^2D_a$ and $\Delta_2=D_{n+\ell}-(A')^2D_n$. Eliminating $P_a$ gives $2\Delta_2-A'w'\Delta_1=-2w'(2A'+w')$. All three norms here are obtained from the same lifted Pell numerator at their respective powers of 3.

For $j\ge3$, put $b=a-j$, $H_0=3^{\max(b,0)}$, $g=\gcd(D_a,4)$, and set $U=3^{\max(-b,0)}D_a/g$ and $V=4H_0/g$. These are coprime, since $D_a\equiv2\pmod3$. The upper error is $(K-4u_a)/(4\cdot 3^a)>0$, since $u_a=(2+u_n)/A$ and $K\ge1$. Also $U/V<3x/2$, and $K\le D_n/(A-4)$. Factoring $U^2-dV^2$ gives the exact integer test

$$
0<(U^2-dV^2)g^2(A-4)3^\ell<60dA H_0^2. \tag{1}
$$

In field 5 this implies $\ell\le2\max(b,0)+5$ for both values of $g$. If $b\ge0$ and $\ell\ge b+c_d$ with $c_5=3$, $c_2=2$, the bound on $K/A$ gives $0<D_a-4\cdot3^b x<1$. Thus

$$
D_a=\lceil4\cdot3^b x\rceil,\qquad P_b=\left\lfloor\frac{D_a-1}{4}\right\rfloor. \tag{2}
$$

For $b\le m$ and $4h<p+\lfloor x\rfloor Q$, the required right-hand ceiling equals $\lceil4\cdot3^b p/Q\rceil$. Its rational argument has denominator dividing $Q$, and the downward shift is strictly less than $1/Q$. Likewise $P_b=\lfloor3^b p/Q\rfloor$, since $Q$ is even and coprime to $p$, making this rational argument nonintegral. These computations use the same $p/Q$ as the return. From $D_a\equiv2\pmod3$, the two field-5 classes $D_a\equiv0,1\pmod4$ both give $P_b\equiv1\pmod3$. In field 2, odd $P_a$ gives the same trit. Even $P_a$ with $P_a\equiv\pm2\pmod9$ gives $P_b\equiv3\pmod9$, which reads `10` when $b\ge2$. If $P_a\equiv2\pmod4$, then $D_a\equiv6\pmod8$ and $P_b=(D_a-2)/4$ is odd. The parity change from $P_b$ to $P_a$ requires a `1` in positions $b+1,\ldots,a$. [A1 parity and gap hypotheses](w1-a1-ternary-multicut-sol.md#exact-floor-lock-and-direct-digit-trigger)

## 2. The common grid excludes the backward-trigger gaps

**Paper proof.** Set $B=3^{r+j}$ at the return ending in `2`, and put $L_B=\lceil BTx\rceil$, $J_B=L_B^2-dB^2T^2>0$. The signed displacements of the two real lifts from $-BTx$ are

$$
\frac{\sigma B}{q}-\frac{B}{q\alpha^{2k}},\qquad
\frac{\sigma B}{q}-\frac{BT}{Q\alpha^{2k}}
$$

for the true and rational lifts, respectively. The first follows from $2xq=\alpha^k-\sigma\alpha^{-k}$, and the second uses $2Pp/Q=2dq+\sigma/q$. Both displacements have magnitude less than $6B/(5q)$, since $T\le q/20$ and $\alpha^{2k}>5$. For the closest integer $a_0$ to $BTx$, the nonzero norm $|a_0^2-dB^2T^2|\ge1$ gives $\|BTx\|>1/(5BT)$. If $10B^2T\le q$, the displacements are smaller than this distance. No lift crosses an integer. In particular the true next-gap tail is exactly

$$
u_n=\frac{J_B}{L_B+BTx}+\frac{\sigma B}{q}-\frac{B}{q\alpha^{2k}}>\frac{2}{25BT}. \tag{3}
$$

The next gap satisfies $3^{\ell-1}<25BT/2\le5q/(4B)$. Since $3^b=h3^{2r}/B$ and $h\ge2P-q/20$, we get $\ell\le b$ in field 2 and $\ell\le b-1$ in field 5. For the latter comparison use $P\ge2q$, so $h/3\ge79q/60>5q/4$. Thus the backward trigger cannot occur for a return whose endpoint lies in the grid-certified prefix. A2's agreement can still read a `1` directly when that trit appears in the prefix.

The same no-crossing proof at an arbitrary integer dilation $D$ with $10D^2T\le q$ puts the two phases at $m$ and $\{-Tx\}$ in one open cell of the $1/D$ grid. For $20D^2T\le q$, subtracting the displacement from the distance bound also gives $\min(\|D u_m\|,\|D A_m/Q\|)>1/(10DT)$. A length-$L$ cylinder whose closure contains $i/D$ would instead give a distance at most $D/3^L$. This proves the rational-endpoint exclusion at $3^L\ge10D^2T$ used below.

Without the common-grid hypothesis, the distance inequality still gives $1/(5BT)<u_n+6B/(5q)$. Therefore any A1 trigger with $\ell\ge b+c_d$ requires

$$
B^2T>\frac{q}{6+5q\,3^{1-c_d}/(h3^{2r})},\qquad
r+j+\ell\ge m+2r+c_d. \tag{4}
$$

The first inequality puts the return endpoint outside $10B^2T\le q$. The second gives the minimum depth needed to witness the complete pair of gaps. In particular the certified depth $\lfloor\log_3\sqrt{q/(10T)}\rfloor$ is at most $m/2$ on this family, since $T\ge1$ and $h>q$. It is only $O(\log k)$ on the subfamily below. Neither a trit agreement by itself nor a norm bound supplies a long gap at the required depth.

## 3. Two extra exclusions inside the avoiding cover

**Paper proof.** There are infinitely many selected $k$ in each field with the additional lower bound $4kT\ge P$. Put $\theta=\log_3\alpha$, which is irrational by taking norms in a proposed identity $\alpha^a=3^b$. The continued-fraction recurrence gives the alternating determinant $n_i k_{i-1}-n_{i-1}k_i=(-1)^{i-1}$. Writing $\theta=(n_i t+n_{i-1})/(k_i t+k_{i-1})$ for its next complete quotient $t>1$ shows that the errors alternate, with magnitude $|k_i\theta-n_i|=1/(k_i t+k_{i-1})<1/k_i$. On the lower approximations $0<e=k\theta-n<1/k$, take $l=\lfloor(ke)^{-1/2}\rfloor$. The multiples $(N,K)=(ln,lk)$ satisfy $1/(4K)<K\theta-N\le1/K$. Relabel them $(n,k)$. Then

$$
k(2P-3^n)=k\alpha^k(1-3^{-(k\theta-n)})+k\sigma\alpha^{-k}.
$$

Dividing by $P$ gives a liminf at least $(\log 3)/2$ and limsup at most $2\log 3$. For large $k$, $3^n$ is the moving power $h$, $P/4\le kT\le3P$, and $20T\le q$ follows from $P/q<3$. These indices are unbounded. We call these the selected indices with the lower bound on $kT$.

Now use field 5. Let $J=\lfloor\log_{81} R\rfloor$, $H=4J$, and $f=\min(J,\lfloor\log_{81}\sqrt{q/(10T)}\rfloor)$. For large $k$ the valuation bound $3^v\le18k$ gives $m\ge v$ and $H=2m+O(\log k)$. Indeed for odd $k$ the coefficient of $x$ in $(\alpha^2)^k$ is nonzero modulo 3, as $\alpha^2\bmod3$ is a nonzero multiple of $x$. For even $k$, the coefficient in $\alpha^4$ has 3-adic order $2$ in field 5 and $1$ in field 2. Raising to an exponent prime to 3 preserves that valuation by the binomial formula. Cubing raises it by one, as the new coefficient is $B_0(3A_0^2+dB_0^2)$ for a pair $A_0+B_0x$ with $3\nmid A_0$ and $3\mid B_0$. This proves the bound in both fields. As $P$ and $q$ are comparable with $h$, $Q=2Pq$ is comparable with $h^2$. The lower bound on $kT$ gives $f=O(\log k)$ and $T\ge h/(8k)$.

Let the $f$ blocks prescribed by the true A2 numerator avoid values 11 and 12. A block here has four trits and a value from 0 to 80. The initial cover now has $79^{J-f}$ cylinders. If one of the prescribed blocks instead has value 11 or 12, it gives a genuine hit by the signed transfer below. To refine the avoiding case put

$$
B_* = \left\lfloor\sqrt{q/(20T)}\right\rfloor,\qquad M=B_*(B_*+3)/2,
$$

and choose the least $g\ge1$ with $79^g>2M+1$. Among the $79^g$ allowed $g$-block extensions of the prescribed head, keep those whose **closed** cell contains no $i/b_0$ with $1\le b_0\le B_*$ and $0\le i\le b_0$. There are $M$ listed fractions with multiplicity. Each can meet at most two cells, so the number $G$ kept is at least $79^g-2M$. Write $r_0=4(f+g)$ and $r=r_0+4$. For large $k$ on the subfamily, $3^{r_0}\le10T$ because $g=O(\log k)$ and $T\ge h/(8k)$. Consequently every refinement of a kept cell survives A2's rational-endpoint exclusion. A forbidden prefix on account of $i/b_0$ would have length $L\ge r_0$ since $3^L\ge10b_0^2T$, so its closure would be within the kept closed cell.

Append `0002` to each kept cell to put a nonzero trit at $a=m+r$. In each of the following templates append a `2` after $j-1$ zeros and another `2` after $\ell-1$ zeros, then pad with zeros through the next block boundary. All appended blocks avoid 11 and 12, which each contain a `1`. Write $L_i=\lceil(r+j+\ell)/4\rceil$ for the total number of blocks specified by template $i$. Note that even if a downward floor wrap $\delta_{m+4L_i} = 1$ occurs between the rational and true roots at depth $4L_i$, since $e_{m+4L_i} < 1$ and the template's terminal `2 0^p` absorbs any unit borrow at $n+\ell$ (changing `2 0^p` to `1 2^p`), all earlier prefixes $P_a$, $P_n$ and the upper tail inequality $u_n < 3^{1-\ell}$ remain completely preserved.

1. Take $j=\ell=\lfloor3a/4\rfloor$. For large $a$, $\ell>2(a-j)+5$. Every one of the $G$ words fails (1). The gaps are below the individual one-cut ceilings in size and the obstruction here uses the two gaps together.
2. Take $b=\lfloor a/2\rfloor$, $j=a-b$, and $\ell=b+3$. These lengths lie within the coarse bound $\ell\le2b+5$ and force (2). The true anchor integer $P_m=\lfloor hp/Q\rfloor$ is fixed. The possible $P_a$ from the kept cells are distinct positive integers. Thus their values $d3^{2a}-P_a^2$ are strictly decreasing and at most one kept cell can give the ceiling $\lceil4\cdot3^b p/Q\rceil$. If the same Pell numerator reads $P_b\bmod3\ne1$, every cell in this template fails. Here $1\le b\le m$ and $4h<p+\lfloor x\rfloor Q$ for large $k$, so the comparison at the smaller cut is exact.

Both templates fit since $r=O(\log k)$, $4L_1\le3m/2+O(\log k)$ and $4L_2=m+O(\log k)$, whereas $H=2m-O(\log k)$. They are disjoint since their first return lengths are different. If $G_0$ is the number of kept cells passing the exact ceiling test for template 2, the combined surviving cover has at most

$$
79^{J-f}-G\,79^{J-L_1}-(G-G_0)\,79^{J-L_2},\qquad 0\le G_0\le1. \tag{5}
$$

This upper bound counts cylinders. It is a restriction on where the prescribed seed can lie, with no averaging over replacement numerators. For any sufficiently large member of the subfamily the early block test either hits or the two explicit classes are barred. With 11 and 12 absent from the certified head, any kept cell can also be followed by `0002` and then blocks `2222`. The gaps of this symbolic continuation that start at or after $m$ are at most $r+1=O(\log k)$, so they pass the length ceilings and avoid the backward-trigger antecedents. The actual norm and floor equalities still require the fixed root.

## 4. Targets, adverse controls, and verification

**Paper proof.** Let $z=A_t/Q$. A rational hit $z\in[1/8,1/6]$ with $\varepsilon_t\le1/128$ gives $u_t\in[15/128,1/6]$ in field 5. On this interval $1/2<2xu_t-u_t^2/3^t<77/81$, using $11/5<x<9/4$. Hence the true raw residue $(P_t^2\bmod3^t)/3^t=1-2xu_t+u_t^2/3^t$ lies in $[4/81,1/2]$, and the next two trits are `01`. A block 11 or 12 gives $z\in[11/81,13/81)\subset[1/8,1/6]$. For large selected indices, throughout the cover $\varepsilon_t\le h/(p+\lfloor x\rfloor Q)$ tends to zero. In field 2, $19/27<z-\varepsilon_t$ and $z<13/18$ give `201` in the root and `102` in its double. [A2 signed target intervals](w1-a2-pell-early-astra.md#wave-ii-handoff)

- The unit replacement $1$ gives anchor phase $h/Q<1/q\le1/(20T)$ after saturation. It fails the separation $\|u_m\|,\|z\|>1/(10T)$ since true and actual Pell phases satisfy it for $20T\le q$. The opposite CRT signs also reject this replacement. For large $k$, if $\sigma=1$ the class modulo $2P$ fails, and if $\sigma=-1$ the class modulo $2q$ fails.
- The control $2889/1292$ is the actual $d=5$, $k=3$ numerator. Its moving cut is 3 and it fails $20T\le q$. A genuine early miss in the larger accuracy horizon is compatible with the moving-cut proof, whose shortening hypothesis fails at this row.
- BA-267 uses a positive root of a varying polynomial $X^2+B_0X-C_0$. The trits `2` in positions $2,4,\ldots,2k,6k$ and the zeros through $8k$ give exact floors for those polynomials. For either fixed square root this word would give $0<D_{2k}<6\sqrt d\,3^{-2k}<1$ when $k\ge2$, since the next nonzero is $4k$ positions later. The fixed Pell seed and the positive integral square norm both matter to the exchange. [BA-267 construction](../phase58/w2-ex-ternary-ac-sol.md#optimality-of-the-carry-calculation-and-its-scope)

**Finite certificate.** The [exact verifier](../../scripts/phase59_w2_ex_ternary_a1a2_sol.py) enumerates $1\le k\le16000$ in each field. Nine indices per field pass the A2 filters. Seven field-2 and eight field-5 rows also pass $4kT\ge P$. It examines every pair of successive nonzero gaps with a `2` at the first endpoint and all three cuts present from $m$ through $m+\min(96,H)$. Independent terminal `isqrt` floors check all three signed Pell floors. In fields 2 and 5 respectively, 255 and 274 links pass, one and two first endpoints lie in the certified grid, and no backward-trigger gap occurs. The signed floor correction is exercised separately by $d=5$, $k=2$, $t=8$, where the true floor is one less than the rational floor.

- In field 5, the genuine anchors $(k,m)=(6155,8088),(14281,18766)$ hit $[4/81,1/2]$ and give `10` and `01`. The verifier checks both the raw square residue and the signed rational error within a single inverse branch of the band. The aligned hit at cut 485 from $k=363$ also passes. In field 2, cut 710 from $k=885$ passes the signed joint interval and gives `201` and `102`.
- For $d=5$, $k=373277$, the genuine seed at $m=490506$ shares `0220` with the shorter multiplier and starts `0220121112`. The raw union is avoided at offsets 0, 1 and 2 among offsets 0 through 4. The unit phase instead starts `0000` and fails the separation test.
- For field-5 rows $k=363,14281,373277$, the kept cell counts $G$ are respectively 76, 5,953 and 6,227, with $G_0=0$ in all three. The corresponding triples $(J,L_1,L_2)$ are $(238,184,124)$, $(9382,7045,4699)$ and $(245252,183950,122636)$. The last row exercises a nonempty prescribed head with $f=1$.
- The genuine convergent $2889/1292$ has period 144, with $[1/8,1/6]$ visits at offsets 16, 113, 115 and 122 from cut zero. The enlarged horizon $3^t\le Q^2$ ends at 13. For BA-267, $k=2,4,12,32$ give the adjacent floor signs and alternating carries for the varying quadratics, and the fixed-square positive-norm contradiction at the earlier cut.

```sh
python -I -B scripts/phase59_w2_ex_ternary_a1a2_sol.py
python -I -B -O scripts/phase59_w2_ex_ternary_a1a2_sol.py
```

Both commands exited 0 with empty stderr on Windows x86-64 CPython 3.13.13. Hail Linux x86-64 CPython 3.14.4 ran the same source bytes from an anonymous file descriptor with both flag sets and also exited 0 with empty stderr. All four runs produced byte-identical 915-byte LF-terminated stdout. The source was unchanged during the runs. The embedded AST audit rejects floating-point and complex expressions and identifiers, true division (`ast.Div`), and assertions. Nine negative fixtures exercise the audit. The verifier uses no randomness.

- Script SHA-256 (16,818 bytes) `cc2b87f0d2a4f88f552658e1deacec47f43219c1875f30cd54060555cce8abf8` (updated after moving `mesh = 81**(f+g)` before its first reference in `check_guard` per `R2-Ex-TernaryA1A2-Neon`; stdout unchanged)
- Raw stdout SHA-256 `6a9d0c60281ac418ceba31ad02d9c758411905b98593004e332002916878da1b`

**External input.** The raw residue targets and the BA-267 varying-polynomial control come from earlier project work. The Phase 58 aligned cover uses four-trit block values 11 and 12 as certificates. The signed transfer and both gap exclusions used here follow from the identities above. [Phase 58 raw bands](../phase58/w1-a1-ternary-union-sol.md#1-forcing-endpoints-and-exact-nonvanishing) · [Phase 58 Pell controls](../phase58/w1-a2-pell-convergents-astra.md)

**Conditional.** If all sufficiently late field-5 trits are outer, every sufficiently late smaller cut $b$ also excludes all of template 2 by the backward `1` trigger. Cofinal certified early hits would instead give cofinal raw-union hits. The field-2 interval would give joint cofinal occurrence if visited at unbounded cuts.

**Open.** Neither the smaller-multiplier prefix nor the two extra exclusions show that the prescribed seed escapes the remaining cylinders cofinally. The missing implication is a visit by the specific signed Pell numerator, or a forced gap outside the common grid with a cofinal smaller-cut trigger. Even the latter would give a digit without by itself placing the raw residue in $[0,1/20000]\cup[4/81,1/2]$.

Self-review checked the floor correction at rational boundaries, the two signs in (3), the denominator ranges in (5), and the distinction between symbolic completions and genuine floors. Cross-model review is not independent human peer review.
