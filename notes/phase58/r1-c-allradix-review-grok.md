# Phase 58 W1-C review · Grok 4.7 xhigh

**Verdict: Accept.**

Audited, read-only: `notes/phase58/w1-c-allradix-quad-sol.md` and `scripts/phase58_w1_c_allradix_sol.py`. This file is the only write. No commit.

No Critical, Major, or Minor findings. Two Nits are recorded at the end; neither changes a stated constant, the interval inequality, or a proposed Lean statement. Cross-provider AI review is not independent human peer review.

## Replay receipt

Windows CPython 3.13.13. Both isolated commands exited 0, with empty stderr and byte-identical stdout:

```sh
python -I -B scripts/phase58_w1_c_allradix_sol.py
python -I -B -O scripts/phase58_w1_c_allradix_sol.py
```

- Script SHA-256: `74980f433835141012bbb8669ba5578d044e1238b6ce5b3fb06d424b7fd17494` (13505 bytes), matching the note.
- Stdout SHA-256: `c1f141d0f6bef6a29c9d659976acc4c34c5e92f05c5692ad4faa22b5e4baad7d` (413 bytes, 6 CRLF lines), matching the note.
- Reported counts match the source loops: 10808 cuts is \(8\times7\times193\), and 224 zero carries is \(8(2+3+7+16)\).

An independent `ast.walk` of the script bytes, separate from the script's own checker, found no `ast.Div`, no `ast.Assert`, no `float` or `complex` constant, name, or attribute. The self-check and the independent walk agree.

## Normalization, tails, parity

For a monic irreducible integer quadratic \(X^2-sX+p\) with larger root \(x\), write \(d=\lfloor x\rfloor\) and \(y=x-d\). Then \(B=2d-s=\sqrt\Delta-2y\) and \(C=y(y+B)\). Since \(\Delta=s^2-4p\) is positive, nonsquare, and \(0\) or \(1\) modulo \(4\), the smallest admissible value is \(5\), so \(B>\sqrt5-2>0\). The coefficient \(B\) is an integer, hence \(B\ge1\). The case \(B=0\) does not occur after the integer translation. The radical equation \(X^2-d_0=0\) has vanishing linear coefficient only before that translation; afterwards \(B=2\lfloor\sqrt{d_0}\rfloor\ge2\).

\(C\) is a positive integer and \(C<B+1\), so \(1\le C\le B\). Checked values: \(\sqrt8\) gives \((B,C)=(4,4)\), \(\sqrt{12}\) gives \((6,3)\), and \(X^2+11X+29\) (larger root \(\varphi-6\), negative trace) gives \((1,1)\). A scan of all nonsquare positive discriminants with trace and product in \([-12,12]\) produced 417 ordered pairs, every one with \(B\ge1\) and \(1\le C\le B\).

The tail identity \(T_m=bT_{m-1}-r_m-Ba_m\), with \(T_0=C\), matches the generating function. Each coefficient \(r_m+Ba_m\) is a nonnegative integer, and \(T_m=0\) would force every later digit to vanish, contradicting irrationality. Thus \(T_m\ge1\). The stated upper bound \(T_m\le(b-1)A(m)+b+B\) follows from \(r_{m+j}\le(b-1)^2(A(m)+j)\) and \(\sum_{j\ge1}a_{m+j}b^{-j}<1\), using \(\sum b^{-j}=1/(b-1)\) and \(\sum jb^{-j}=b/(b-1)^2\). A slightly sharper count, at most \(A(m)+j-1\) nonzero first indices, gives \(T_m\le(b-1)A(m)+B\); the note's bound remains valid. Both bounds hold at \(m=0\).

In an even base the factor \(bT_{m-1}\) is even, off-diagonal products appear twice, and \(a^2\equiv a\pmod2\), so
\[
T_m\equiv Ba_m+\mathbf1_{2\mid m}a_{m/2}\pmod2.
\]
Odd carries are the symmetric difference of \(\{m:Ba_m\text{ odd}\}\) and \(\{2j:a_j\text{ odd}\}\). Carries equal to \(1\) on \([0,N]\) are at most
\[
\mathbf1_{C=1}+A(N)+A(\lfloor N/2\rfloor)\le2A(N)+1.
\]
When both parities are odd they cancel, and an even carry is at least \(2\). The script's check that an even nonzero diagonal digit contributes \(0\) rather than \(1\) modulo \(2\) is the right edge of this congruence. For odd \(b\), \(h=1\) at every positive carry.

## Window constant and the post-run charge

Unordered and ordered counts satisfy \(2U=P+\#\{j:2j\in I,\ a_j\ne0\}\), so \(2U\le P+A(N)\). Nested empty windows give \(W_m=hb^i\), and an occupied column spoils at most \(j\) cuts of a length-\(j\) window, hence \(\sum W_m\ge hb^L|I|-\Gamma Z\).

A good cut \(m\ge u+L+2\) has \([m-L-1,m]\) free of nonzero digits and, in an even base, free of columns \(2j\) with \(a_j\) odd. That window is exactly long enough for \(T_{m-j}\ge h\) on \(0\le j\le L+1\), and it lies inside \(I\). The bound
\[
M\le(L+1)+(L+2)\bigl(A(N)+A(\lfloor N/2\rfloor)\bigr)\le3(L+2)(A(N)+1)
\]
is a valid union bound; the odd-base form may drop the diagonal term. Bad cuts near \(m=1\) are the \(L+1\) initial indices. The endpoint identity (5) was re-summed from the recurrence, including \(T_u\) and \(T_v\), and the cap
\[
b\bigl((b-1)A(N)+b+B\bigr)+B(b-1)A(N)
\]
matches the sign of \(b(T_u-T_v)-B\sum a_m\).

The strengthened charge does not double-count. At a good cut the digit gap forces \(a_m=0\), so the linear term \(Ba_m\) is absent from the recurrence on the whole window. If the previous \(L\) pair-columns are empty, then \(T_{m-1}=b^LT_{m-L-1}\ge hb^L\).

- If \(q_m=0\), then \(T_m\ge hb^{L+1}\) and \(W_m=hb^L\), a surplus of at least \(h(b-1)b^L\).
- If \(q_m=1\), the unique unordered pair contributes at most \(2(b-1)^2\), and a diagonal contributes only \(a_j^2\le(b-1)^2\). With \(a_m=0\) and \(W_m=h\), the surplus is at least \(h(b^{L+1}-1)-2(b-1)^2\).
- If \(q_m\ge2\), then \(W_m=h\) and \(T_m\ge h\), so \((q_m-1)_+\) pays for the indicator.

Thus \(D=\max\{0,\min(h(b-1)b^L,\ h(b^{L+1}-1)-2(b-1)^2)\}\) gives \(T_m-W_m+D(q_m-1)_+\ge DJ_m\) at every good cut. A bad cut costs at most \(hb^L+D\). Summing uses the exact identity \(\sum(q_m-1)_+=U-Z\) once, and at most \(LZ\) indices have \(J_m=0\). Replacing \(Z\) by \(U\) needs \(L\ge1\) and produces (4). Weighted columns satisfy \(\sum r_m\le(b-1)^2P\), and clearing the factor \(1/2\) from \(U\le(P+A(N))/2\) produces
\[
K(b,L,D)=\frac{hb^L+D}{(b-1)+(\Gamma+DL)/2}.
\]
The explicit blueprint factor \((b-1)(Q+6G(L+2))+2V\), with \(Q=\Gamma+DL\), \(G=hb^L+D\), and \(V\) the cap at \(A(N)=1\), dominates this error on every tested interval, including \((0,0]\), \((0,1]\), \((0,N]\), and \((N-1,N]\).

The same \(D\) at the minimizing depths is \(4(b-1)\) for even \(b\) and \(D_b=b^3-2(b-1)^2-1\) for odd \(b\). Substitution recovers the displayed \(K_b^+\). In particular \(K_4^+=5/3\), \(K_5^+=117/118\), \(K_8^+=11/7\), and \(K_{10}^+=14/9\). The baseline optimization was checked for every \(b\le30\): the sign of \(f(L+1)-f(L)\) is the sign of \(h-(2(b-1)^2+h)/b^{L+1}\); even bases minimize at depth \(1\) (tying depth \(0\) only at \(b=2\)); odd bases minimize at depth \(2\) (tying depth \(1\) only at \(b=3\)). For odd \(b>3\), \(b^2<(b-1)(2b+3)/2\), so adding the same positive \(D_b\) to the numerator and the denominator strictly raises the baseline fraction. The two families agree at \(b=2,3\) and \(K_b^+>K_b\) for every \(b\ge4\). The table's elementary limits \(\sqrt{K_b^+}\) and \(2\sqrt{K_b^+/\pi}\) follow, including \(\sqrt{5/3}\) and \(2\sqrt{5/(3\pi)}\) in base \(4\).

The digit gap is necessary for this \(D\), which does not budget a term \(Ba_m\). On the positive root of \(Y^2+512Y-1=0\) in base \(4\), an empty pair-column can sit on a nonzero digit with \(Ba_m=512\), already larger than \(D=12\). Those positions are bad cuts under the stated definition, and the \(O(A(N)+1)\) penalty absorbs them. An even-base odd diagonal is likewise excluded: the column \(2j\) itself meets the parity prohibition, so the \(q_m=1\) diagonal that remains at a good cut has even \(a_j\).

The shipped fixture, through \(N=4000\) on the note's seven roots in bases \(3,4,5,6,8,10\), never places \(q_m\ge1\) on a good cut immediately after an empty run (Nit 1). The branch is nonempty for other quadratics, and the inequality holds on it:

| Base | Equation | Cut | \(L\) | \(q_m\) | \(r_m\) | \(D\) | Slack |
|---|---|---:|---:|---:|---:|---:|---:|
| \(4\) | \(Y^2+262144Y=8193\) | \(6\), diagonal digit \(2\) | \(1\) | \(1\) | \(4\) | \(12\) | \(4078\) |
| \(10\) | \(Y^2+10^9Y=2000001\) | \(6\), diagonal digit \(2\) | \(1\) | \(1\) | \(4\) | \(36\) | \(999958\) |
| \(5\) | \(Y^2+5^{12}Y=390626\) | \(8\), diagonal digit \(1\) | \(2\) | \(1\) | \(1\) | \(92\) | \(390531\) |
| \(4\) | \(Y^2+262144Y=4161\) | \(9\), off-diagonal | \(1\) | \(1\) | \(2\) | \(12\) | \(262064\) |
| \(4\) | \(Y^2+4^{18}Y=2\cdot4^{14}+2\cdot4^{12}+2\cdot4^{10}+1\) | \(12\), two pairs | \(1\) | \(2\) | \(12\) | \(12\) | \(16776050\) |

In each occupied row, \(a_m=0\), the empty-run multiplication \(T_{m-1}=b^LT_{m-L-1}\) is exact, and \(r_m\le2(b-1)^2\) when \(q_m=1\). The same checker found no negative slack on \(\sqrt2,\sqrt3,\sqrt5,\sqrt8,\sqrt{12},\varphi\), \(X^2+11X+29\), or the two roots with linear coefficient \(10^6\), in bases \(3,4,5,6,8,10\).

## Limits, Ridout, and the multiplier

From \(P(N)\ge K_b^+N-F(A(N)+1)\) and \(P(N)\le A(N)^2\), the square \((A+F+1)^2\) dominates \(A^2+F(A+1)\), so \(A(N)\ge\sqrt{K_b^+N}-F-1\) and the liminf is at least \(\sqrt{K_b^+}\). The limsup argument is the quarter-circle identity
\[
\sum_{i\in E,\ i\le N}\sqrt{N-i}=\int_0^{\sqrt N}A(\lfloor N-t^2\rfloor)\,dt\le H\pi N/4+M_0\sqrt N,
\]
with the \(N\) of direct radix digits. Any finite limsup is at least \(2\sqrt{K_b^+/\pi}\).

The \(\beta_2\) upgrade uses the uniform interval bound. Along a finite liminf the error \(O(A(N))/N\) vanishes. For a closed subinterval the portmanteau inequality \(\mu(F)\ge\limsup\mu_n(F)\) passes the pair lower bound to the weak limit, and regularity extends it to \(\mu*\mu\ge K_b^+\,dt\) on \([0,1]\). Scaling by \(1/\sqrt{K_b^+}\) yields \(\sqrt{\beta_2 K_b^+}\). The strict comparison with \(585561/500000\) is the cited Phase 57 paper-and-certificate input; this review did not re-verify the 435 leaves. The note's evidence label matches that division of labor.

In the opposite orientation, \(B_{\mathrm{rev}}=-B-2\) and \(C_{\mathrm{rev}}=C-B-1\), and the renamed linear coefficient satisfies \(T_m\ge-|B|\) and \(|T_m|\le(b-1)A(m)+b+|B|\). For consecutive nonzero places \(p<R\), the fixed-prime form of Ridout gives \(R/p\to1\). On \(p\le m<p+q\), with \(q\) the last nonzero place at most \(R-p-g\) and \(b^g>b|B|\), the pair \((p,q)\) contributes at least \(b^{m-(p+q)}\) and dominates the future linear tail, whose absolute value is \(<|B|b^{1+m-R}\). The resulting nonpositive cuts are \(o(N)\) when \(A(N)=o(N)\), which is the right error for a finite liminf or limsup and is weaker than \(O(A(N)+1)\). The label **External input** is accurate, and the claim that a zero-loss proof in this orientation is open is accurate. The control \(X^2-b^mX+1\), smaller root, has its only early nonzero digit \(1\) at place \(m\) and \(T_m=\cdots=T_{2m-1}=0\). Replayed for \(b=4\), \(m=5\): digits \((0,0,0,0,0,1,0,0,0,0)\) and carries \((-1,-4,-16,-64,-256,0,0,0,0,0)\).

If \(a\mid b^t\), multiplication by \(b^t\) deletes \(t\) fractional digits exactly, including for negative integer parts, and both limits are unchanged. For arbitrary \(a>0\), \(s=\lceil\log_b a\rceil\) gives \(A(N;ax)\le(s+1)A(N+s;x)\) because a nonzero output digit at \(m\) requires a nonzero input digit in \([m,m+s]\). The weight \(W_b(a)\) is subadditive under addition of one digit column: an overflow clears a run of maximal digits and creates at most one new nonzero digit. Reduction modulo \(b^N\) discards high digits. Checked values: \(W_2(9)=2\), \(W_{10}(10)=1\), \(W_{10}(12)=2\), and \(W_b(a)\le s+1\). The liminf and limsup of the larger root are divided by \(W_b(a)\) once. If \(a\mid mb^t\), the polynomial of \(mx\) has leading coefficient \(a/\gcd(a,m)\) after removing the common factor, and that coefficient divides \(b^t\), so the zero-loss theorem applies to \(mx\) and the loss on the way back is \(W_b(m)\). One thousand six hundred eighty independent prefix comparisons, including the negative root of \(X^2+11X+29\), produced no failure. The universal sharpness example is correctly kept off the quadratic claim.

## Phase 57 comparison and the Lean blueprint

The aligned constant re-sums to
\[
K_{k,L}=\frac{2k}{2k+L-3+(k^2-2k+3)2^{-L}}.
\]
Depth \(\max(1,\lceil\log_2(k^2-2k+3)\rceil-1)\) is a maximizer, with a tie at the next depth when \(k^2-2k+3=2^{L+1}\). It equals \(8/7\) at \(k=2\) and \(12/13\) at \(k=3\). For \(k\ge3\) the denominator exceeds \(2k\) at every depth, so \(K_{k,L}<1\). Direct radix \(2^k\) has baseline \(2^k/(2^k-1)>1\), and \(4/3>8/7\), so the direct bound is strictly stronger at every \(k\ge2\). Block sums occupy \([k(i+j-2)+2,\ k(i+j)]\), and \(i+j=N+1\) can meet the cut \(kN\). A block pair spoils at most \(2k+j_0-2\) windows of width \(j_0\). The shift by \(r\) bits is an integral number of base-\(2^k\) digits only after replacing the multiplier by \((2^k)^{\lceil r/k\rceil}\).

The kernel coefficient \((\sqrt{8/\pi}+17/200)/\sqrt2\) is the constant in `monic_base4_nonzero_frequently`. With \(333/106<\pi<22/7\), its square is strictly less than \(16/11\), which is a lower bound for \(4\cdot(8/7)/\pi\). Combined with \(8/7<4/3<5/3\), the kernel limsup coefficient is weaker than \(2\sqrt{8/(7\pi)}\), which is weaker than \(2\sqrt{4/(3\pi)}\) and \(2\sqrt{5/(3\pi)}\). The note is right that the Phase 57 kernel does not verify either new coefficient.

The proposed statements were checked against `intervalPairMass`, `squareCoefficient`, `nonzeroCount`, `nonmaxCount`, `root_translate_positive`, and `trace_digit_complement`.

- `radixCarry` at index \(m\) is the integer tail, and `nonzeroCount b y m` counts digits \(1\) through \(m\). The bounds \(1\le T_m\le(b-1)A(m)+b+B\) are true.
- `radixCarry_even_of_regular` is the parity congruence for an arbitrary integer sequence: with \(a_m=0\) and even diagonal, the antidiagonal off-pairs cancel modulo \(2\). It is true for \(b=2\), \(m=1\), and the zero sequence, so it is not vacuous.
- `pairNum/pairDen` equals \(K(b,L,D)\). Natural subtraction in `postRunBump` matches \(\max\{0,\min(\cdots)\}\). The interval theorem is true for every \(L\ge1\) and every \(D\le\mathrm{postRunBump}\), because a smaller \(D\) still sits under both surpluses. `pairInterval` counts support pairs through `Ico`, which is \((u,v]\), the same length \(v-u\).
- `radixK` evaluates to \(2\), \(1\), \(5/3\), and \(117/118\) at bases \(2,3,4,5\).
- `sqrtCountBounds` is the strict-filter form of liminf \(\ge\sqrt K\) and limsup \(\ge2\sqrt{K/\pi}\). For \(c\le0\) the filter `atTop` only needs large \(N\), where the inequality is strict.
- `monic_allRadix_bounds` is the direct orientation: nonzero digits of the larger root and nonmaximal digits of the smaller root, which are the same count by complementation. It applies to \(\sqrt2\). It does not claim the Ridout orientation.
- `localized_monic_allRadix_bounds` is the zero-loss shift under \(a\mid b^t\). The general factor \(W_b(a)\) is correctly left out of this statement.

`SaturationEndpoint` is not an input to (6). The sketch's final arithmetic closes: with intermediate defect at least \((2/5)N/m_N\), \(m_N=16\sqrt{D_N\sqrt N}\), and \(D_N\le3\sqrt\Lambda\),
\[
\Lambda\ge\frac{N^{3/4}}{40\sqrt3\,\Lambda^{1/4}},
\]
which is `endpointConstant` times \(N^{3/5}\) at scale \(2N\). The factor \(2\) has to remain. Nit 2 below is only about the sentence that introduces the mass \(1.7\).

## Findings

**Critical.** None.

**Major.** None.

**Minor.** None.

**Nit 1.** On the seven roots and bases in the shipped replay, no good cut through \(N=4000\) has \(q_m\ge1\) immediately after an empty run. The occupied branch of the new charge is therefore not exhibited by that fixture. It does occur for other integer quadratics, and the inequality holds on the witnesses in the table above. The argument does not depend on the fixture hitting the branch.

**Nit 2.** In the separate saturation sketch, \(S(N)+9S(N)^2/(512\sqrt N)<1.7\sqrt N\) does not follow from \(S/\sqrt N<2\), which only yields a bound near \(2.07\sqrt N\). It does follow from the saturation limit \(\sqrt{8/\pi}<8/5\) already obtained in step 1 of that sketch. The endpoint constant is unchanged once that limit is used.

## Evidence labels

The new interval inequality and the direct-orientation limits are a paper proof with no external arithmetic input. Ridout is an external input and is used only for the opposite orientation. The \(\beta_2\) comparison is the existing Phase 57 paper proof with its finite certificate. The finite replay is a finite certificate. The blueprint is not kernel-verified. No benchmark or registry status changes. Cross-provider AI review is not independent human peer review.
