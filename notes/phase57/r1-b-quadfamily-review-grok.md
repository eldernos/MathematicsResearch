# R1-B-QuadFamily-Grok · Adversarial review of W1-B-QuadFamily

**Verdict: Accept.**

Reviewed [notes/phase57/w1-b-quad-family-sol.md](w1-b-quad-family-sol.md) and [scripts/phase57_w1_b_quad_sol.py](../../scripts/phase57_w1_b_quad_sol.py). The monic family extension, the power-of-two leading-coefficient transfer, the aligned grouping corollary, and the strict base-4 leading-coefficient bound are unconditional paper proofs. The same-root zero excess, odd parts of the leading coefficient, and any exponent past \(1/10\) stay open, with those labels used correctly. No Critical, Major, or Minor finding. Three Nits are recorded below. This cross-provider AI review is not independent human peer review.

On Windows, CPython 3.13.13, both `python -I -B` and `python -I -B -O` exited 0, wrote empty stderr, and produced the same 302-byte LF stdout. The script hash and stdout hash match the lane receipt. Hail was not re-run in this review.

| Object | SHA-256 |
| --- | --- |
| `scripts/phase57_w1_b_quad_sol.py` | `0a0fa605b9562ca86d5bec5081e8b122451866bb7bf984a086e76dd58d34d2df` |
| Verifier stdout | `b00ff2ec30ba11ecdcebc00f74116a8232b7c8ed2cd37d315171868fff65cc1e` |
| Empty stderr | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

An independent syntax walk of the same bytes found no `ast.Assert`, no `ast.Div`, no `float` or `complex` literals, and no forbidden numeric names.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

1. **The words “arbitrary \(C\)” at the initial tail.** The series estimate gives \(T_n\le S(n)+B+2\), and at \(n=0\) this is \(C\le B+2\). Every normalized root in the family satisfies the stronger \(C\le B\), so (3) is unaffected. An integer larger than \(B+2\) is not a value of this tail.

2. **Endpoint epsilons are packed into exact fractions.** The passage from Abel energy \(2\) to the high-column threshold \(19/10\), and from normalized mass \(17/10\) to squared mass \(3/2\), uses the strict gaps \(2-19/10=1/10\) and \(3/2-(1+(7/10)^2)=1/100\). Those gaps absorb the \(o(X)\) contribution of columns with \(r_n\le 2\). The infinitely-often bound with factor \((40\sqrt3)^{-4/5}\) remains valid. The Wave III blueprint already asks for one threshold per eventual estimate.

3. **The base-4 word consequence has no separate evidence label.** The last sentence of §4 assumes \(\Lambda(M)=o(M)\) and concludes a conditional lower density for digits \(1\) and \(2\). The hypothesis is written in the sentence, and the sentence is not an input to (8). A bold **Conditional** label would match the saturation lemma in §2.

## 1. The uniform coefficient \(K_0\)

**Paper proof, unconditional, for monic irreducible quadratics and for primitive leading coefficient \(2^r\).** Let \(c=\sqrt{8/\pi}\), \(\gamma=(40\sqrt3)^{-4/5}2^{-3/5}\), and \(K_0=\gamma/(6c)\). For the larger root, the ones obey (1). For the smaller root, the zeros obey the same bound, because the fractional parts sum to \(1\).

### Normalization, including the cases used as attacks

Let \(f(X)=X^2-sX+p\) be monic and irreducible, with roots \(\alpha>\alpha'\) and discriminant \(\Delta=s^2-4p\). Irreducibility makes \(\Delta\) a positive nonsquare congruent to \(0\) or \(1\) modulo \(4\), so \(\Delta\ge 5\). With \(a=\lfloor\alpha\rfloor\) and \(y=\alpha-a\), the translated coefficients are \(B=2a-s=\sqrt\Delta-2y\) and \(C=-f(a)=y(y+B)\). Then \(0<y<1\), hence \(B>\sqrt\Delta-2>0\) and \(0<C<B+1\), so the integers satisfy \(B\ge 1\) and \(1\le C\le B\).

The same floor identities hold for \(s<0\) and \(\alpha<0\). Indeed \(\alpha'=s-a-y\) gives \(\lfloor\alpha'\rfloor=s-a-1\) and \(\{\alpha'\}=1-y\). An independent floor check on \(X^2+11X+29\) gives \(a=-5\), \(B=C=1\), and \(\lfloor\alpha'\rfloor=-7\), and gives \(\lfloor 2^n\alpha\rfloor+\lfloor 2^n\alpha'\rfloor=s\cdot 2^n-1\) through \(n=11\). The greedy digits are digits of the fractional part in \((0,1)\). There is no separate binary convention for a negative value.

Nonsquarefree radicands stay inside the same argument. Direct floors give \((B,C)=(4,4)\) for \(\sqrt8\), \((6,3)\) for \(\sqrt12\), \((8,2)\) for \(\sqrt18\), and \((10,7)\) for \(\sqrt32\), as stated. The further point \(\sqrt72\) gives \((16,8)\), still with \(C\le B\). The polynomial \(X^2-2X-7\) has larger root \(1+\sqrt8\) and the same pair \((4,4)\), hence the same fractional bits as \(\sqrt8\).

For every base \(b\ge 2\), nonintegrality of \(b^ny\) gives \(\lfloor b^n(1-y)\rfloor=b^n-1-\lfloor b^ny\rfloor\), so the digit of \(\alpha'\) is \(b-1\) minus the digit of \(\alpha\). In base \(2\), \(C_0(N;\alpha',2)=C_1(N;\alpha,2)\) at every \(N\), including \(N=0\). Irrationality removes the terminating expansion, so there is no trailing-ones ambiguity.

For leading coefficient \(A=2^r>0\), \(A\alpha\) is the larger root of the monic irreducible equation \(Z^2+B_0Z+AC_0=0\). Multiplication by \(2^r\) deletes exactly \(r\) fractional bits of \(\alpha\), because \(\{2^r\alpha\}=\{2^ry\}\) and \(y=\{\alpha\}\) even when \(\alpha<0\). A shift by \(r\) and an additive \(O(1)\) change \(N^{1/10}\) by \(o(N^{1/10})\), so the limsup coefficient is the same \(K_0\). The odd-leading example \(3X^2-1\) has prefix `100` and carries \((T_0,T_1,T_2,T_3)=(1,2,1,2)\), with \(T_3=2<2A\). That blocks the naive division by \(A\). Leaving arbitrary odd parts **Open**, and marking the Phase 51 signed input as external to this note, is the correct scope.

### Carries, and why \(B\) and \(C\) stay out of \(K_0\)

The tail \(T_n=\sum_{h\ge 1}2^{-h}(r_{n+h}+Ba_{n+h})\) equals \(C\) at \(n=0\), is an integer, and is at least \(1\) because \(B\ge 1\) and the irrational expansion has a later one. The split of first endpoints gives \(r_{n+h}\le S(n)+h\), and \(\sum_{h\ge 1}h2^{-h}=2\), so \(T_n\le S(n)+B+2\). The endpoint form
\[
r_n-2=2s_{n-1}-s_n-Ba_n,\qquad s_n=T_n-2,
\]
holds for every column. For \(r_n\le 1\), \(s_{n-1}\ge -e_{n-1}\) produces the factor \(2e_{n-1}\). For \(r_n\ge 2\), \(s_n\ge -e_n\), and the extra nonpositive terms only weaken the lower bound. Off-diagonal ordered pairs are even, so an odd positive-index carry forces an occupied digit or an occupied diagonal, for both parities of \(B\). Thus \(\sum_{n=0}^N e_n\le 1+2S(N)\), with index \(0\) unrestricted. Summing and estimating the three indicator copies, the digit sum, and \(2(s_u-s_l)\le 2(S(N)+B+1)\) produces exactly
\[
A_B(N)=(8+2B)S(N)+2B+5.
\]
The identity \(|r-2|=(r-2)+2(2-r)_+\) then gives both halves of (3). Empty intervals hold as zeros.

The quarter-circle computation is unchanged: \(c^2\pi/4=2\), so
\[
V(N)\le 2N+2c\sqrt N\,D(N)+D(N)^2
\]
and (4) follows, with the factor \(6c\) equal to \(3\cdot 2c\). Under an eventual envelope \(S(n)\le c\sqrt n+Kn^{1/10}\), one has \(A_B(N)=O_B(\sqrt N)\) and \(D(N)\le KN^{1/10}+M\). Since \(1/2<3/5\),
\[
\limsup_{N\to\infty}\Lambda(N)/N^{3/5}\le 6cK.
\]
The root-dependent onset is the explicit crossover \(N\ge(H/\epsilon)^{10}\) in §2. The quantity \(H\) depends on \(B\) and on the envelope constants \(K,M\); \(C\) affects only the finite initial segment absorbed by \(M\). Neither \(B\) nor \(C\) enters \(K_0\).

The rational comparison is strict. From \(40\sqrt3<70\), \(70^4<30^5\), \(2^{3/5}<8/5\), and \(\pi>72/25\), the product of the majorants is
\[
30\cdot 6\cdot\frac53\cdot\frac85=480,
\]
so \(K_0>1/480\). The chain \(\pi>157/50>25/8>72/25\) is the Machin truncation stated in the note, and the verifier checks that truncation.

### Endpoint input

The saturation lemma is correctly labeled **Conditional · Paper proof**: the hypothesis is \(\Lambda(N)=o(N)\) for an arbitrary \(0\)-\(1\) support, and the quadratic norm is not used. The envelope implies that hypothesis, so (1) is unconditional. The constant arithmetic checks:

- ordered collisions at one shift satisfy \(J(J-1)\le 3\Lambda(2X)\) once each collision column has \(r_n\ge 3\), hence \(J\le 3\sqrt{\Lambda(2X)}\) when \(\Lambda(2X)\ge 2\);
- \(m=16\sqrt{J\sqrt X}\) makes \(4m^2>9SJ\) as soon as \(S/\sqrt X\) is below \(1024/9\), which saturation supplies;
- the high-fiber mass is eventually below \(17/10\) because \(c+9c^2/512<17/10\) at the majorant \(c<8/5\);
- the pointwise bound \(r_n\le 1+2(S(n-1)-S(\lfloor n/2\rfloor))\) has leading factor \((2-\sqrt2)c<1\), using \(\sqrt2>7/5\) and \(c<5/3\);
- intermediate energy at least \(2X/5\), divided by \(m\), is \(X^{3/4}/(40\sqrt J)\); substituting \(\sqrt J\le\sqrt3\,\Lambda^{1/4}\) yields \(\Lambda(2X)\ge(40\sqrt3)^{-4/5}X^{3/5}\).

Dividing by \((2X)^{3/5}\) produces \(\gamma\). Every \(K<K_0\) contradicts the resulting limsup. An infinite limsup of the normalized excess also satisfies (1).

An independent scan of arithmetic progressions and \(500\) random supports found no violation of \(J(J-1)\le 3\Lambda(2X)\). The fixed gaps in Nit 2 are what keep the exact endpoint factor after the \(o(X)\) terms are restored.

## 2. Grouping and the base-4 coefficient

### Aligned blocks

For fixed \(k\ge 2\), each aligned block contributes at most \(k\) ones, so \(k A_k(N;x)\ge C_1(kN;x,2)\). Along cuts with binary excess at least \((K_0-\epsilon)n^{1/10}\), pad by \(N=\lceil n/k\rceil\). Then \(0\le kN-n<k\) and \(\sqrt{kN}-\sqrt n=O_k(n^{-1/2})\). The square-root discrepancy is \(o(N^{1/10})\). The main term contributes
\[
\frac{n^{1/10}}{k\,N^{1/10}}\to k^{1/10}/k=k^{-9/10},
\]
because \(n/N\to k\). Sending \(\epsilon\to 0\) gives (7). The count at the padded length is at least the count at \(n\), so extra bits cannot reduce the limsup.

For the smaller conjugate, \(-\alpha'\) is the larger root of the reflected polynomial, which stays in the same leading-coefficient class. For every non-integer, \(\{-\alpha'\}=1-\{\alpha'\}\), so the nonzero base-\(2^k\) digits of \(-\alpha'\) are exactly the digits of \(\alpha'\) that differ from \(2^k-1\). Integer trace is not required for that identity. When the trace is an integer, \(-\alpha'\) and \(\alpha\) also share a fractional part, and the two descriptions agree.

### The strict base-4 bound

Write \(M=2N\), let \(U\) be the number of base-4 digits in \(\{1,2\}\), and let \(P\) be the number of digits \(3\). Then \(S(M)=U+2P\) and \(2A_2(N)=S(M)+U\). Digit \(2\) occupies the odd bit of its block and digit \(1\) the even bit.

Odd columns in \((0,M]\) are the \(N\) indices \(1,3,\ldots,2N-1\). A pair of distinct complete blocks contributes four ordered bit pairs to one odd column. A repeated block contributes two ordered pairs, on the single column \(4i-1\). Singleton bits meet opposite-parity endpoints. The number of odd columns touched by a singleton is at most \(UP+u_ou_e\). Every untouched non-diagonal odd column has pair multiplicity divisible by \(4\), hence absolute defect at least \(2\). Therefore
\[
\Lambda(M)\ge 2(N-P-UP-u_ou_e).
\]
The elementary bound \(u_ou_e\le U^2/4\) rewrites the right-hand side as the second half of (9),
\[
\Lambda(M)\ge M-2P-US(M)+U^2/2.
\]
Both inequalities were checked on all-one, alternating, constant-digit, and mixed block supports through \(96\) bits, and on \(1000\) random supports. No support broke either form. The parity step really is a statement about every binary sequence. A quadratic root is used only afterwards, through (4).

Assume \(\limsup A_2(N)/\sqrt N\le(c+d)/\sqrt2\) with \(d=1/12\). Even lengths give \(S(M)+U\le(c+d+o(1))\sqrt M\), and one-bit padding extends the bound to odd lengths, so \(\limsup D(M)/\sqrt M\le d\). Inequality (1) supplies unbounded even \(M\) with \(S(M)/\sqrt M\) converging to some \(s\ge c\). Passing to a further subsequence, \(U/\sqrt M\to u\) with \(0\le u\le c+d-s\). On \([c,c+d]\) the product \(s(c+d-s)\) decreases because \(c>d\), so \(us\le cd\).

Along that subsequence, \(P/M\to 0\) and (9) give
\[
\liminf\Lambda(M)/M\ge 1-us\ge 1-cd.
\]
The nonnegative term \(u^2/2\) was dropped here; keeping it would only raise the liminf. From (4),
\[
\limsup\Lambda(M)/M\le 6cd+3d^2.
\]
Hence \(1\le 7cd+3d^2\). At the strict majorant \(c<8/5\),
\[
7\cdot\frac85\cdot\frac1{12}+3\cdot\frac1{12^2}=\frac{229}{240}<1,
\]
with gap \(11/240\). The same gap absorbs the \(o(1)\) terms, so the limsup cannot sit at the endpoint \((c+1/12)/\sqrt2\) either. The strict inequality (8) follows.

For \(A=2^r\), pairs that meet one of the deleted \(r\) bits number at most \(2rS(M)\), and every pair of sum at most \(2r\) meets that initial window. Thus
\[
\Lambda(M)\le 4r+2rS(M)+\Lambda_*(M-2r)
\]
for the monic bits of \(A\alpha\). Also \(D_*(M-2r)\le D(M)+c\sqrt r\), because \(\sqrt{j+r}-\sqrt j\le\sqrt r\). Under \(S(M)\le(c+d+o(1))\sqrt M\) and \(\limsup D(M)/\sqrt M\le d\), the shift errors are \(o(M)\) for fixed \(r\), and \(\limsup\Lambda(M)/M\le 6cd+3d^2\) persists. The constant \(1/12\) is therefore available in both classes of (1).

Because (8) lifts the square-root coefficient strictly above \(c/\sqrt2\), the \(N^{1/10}\) limsup in (7) at \(k=2\) is infinite. That is a strengthening of the grouping corollary at this one width.

The separate sentence “if \(\Lambda(M)=o(M)\)” is conditional, as in Nit 3. Under that extra hypothesis the Abel profile forces \(s=c\), and (9) forces every limit of \(U/\sqrt M\) to be at least \(1/c\). At least one of the two singleton digits then has limsup at least \(1/(2c)\) after division by \(\sqrt{2N}\). A fixed quadratic is not known to satisfy \(\Lambda(M)=o(M)\).

## 3. Zero carries, shared columns, and labels

For \(z=1-y\), the ones solve \(z^2-Lz=-(B+1-C)\) with \(L=B+2\). The signed tail satisfies \(-L\le T_n\le S(n)+2\) and \(T_n\ge -L\{2^nz\}\), because future pair columns are nonnegative. A negative carry is an integer at most \(-1\), so the fractional part is at least \(1/L\). With \(h_L=\min\{h\ge 1:2^h\ge L\}\), the next \(h_L\) bits cannot all vanish. Charging each negative carry to a nearby one or to the terminal window of length \(h_L\) gives at most \(h_L(S(N)+1)\) negative carries. The count of carries equal to \(1\) remains \(1+2S(N)\).

Excluding digits, negative carries, and carries equal to \(1\) costs at most \(L+4\) per excluded column and at most \(5S(N)+2+2h_L(S(N)+1)\) columns. A remaining zero carry costs at most \(4\). The resulting bound is (5), and \(\Lambda_I\le 3(V_I-2|I|)+8Z_I+2R_L(N)\) follows from \(\Lambda_I=(V_I-2|I|)+2H_I\). Combined with the same Abel majorant, this is the dichotomy (6). An envelope with \(K<K_0\) forces \(\limsup Z(N)/N^{3/5}\ge(\gamma-6cK)/8\). The rearrangement \(\limsup(a_n+b_n)\le\limsup a_n+\limsup b_n\) supplies that subtraction. Zero-bit stretches number at most \(S(N)+1\), and inside one stretch the zero carries form a single run, because a zero bit cannot leave a nonpositive carry for a positive carry or a negative carry for zero. The longest run is then infinitely often of order \(N^{1/10}\). The implied constant depends on \(K\) and \(c\). For each fixed \(L\) the \(O_L(S(N))\) error is still \(o(N^{3/5})\).

The matching upper coefficient \(8\) is attained. For \(m\ge 2\) and \(L=2^m\), the smaller root of \(X^2-LX+1\) lies in \((1/L,2/L)\), and \(0<z-1/L=z^2/L<4/L^3\le 1/L^2\). Through position \(2m-1\) the only one is at \(m\), the carry is \(0\) on \((m,2m-1]\), and \(\Lambda_I-3(V_I-2|I|)=8Z_I\). An independent recurrence check for \(2\le m\le 12\) reproduced the single one, the zero run, and the factor \(8\). The length grows only because \(L\) grows. For one fixed root, including \(\sqrt2\) and \(\varphi\), a bound \(Z(N)=o(N^{3/5})\) remains **Open**, and the note does not claim the same-root zero excess.

The shared-hole support is a finite geometry statement. For \(t\) divisible by \(8\), the old points available below the window are \(v\) and \(5t\); the partner of \(5t\) lands in the filled interval \([11t+1,15t]\); the partner of \(v\) is an inserted site precisely on odd offsets. That gives pair columns \((2,2)\) on even offsets and \((4,2)\) on odd offsets, with \(t/8\) regular steps, all sharing the empty column \(H=20t+1\), inside the window \(H-2m=g_{2m}-1\le 2g_m\). The verifier confirms the geometry at \(t=8,16,32,64\). The note correctly leaves any higher exponent, under saturation or a clean-carry identity, **Open**. The label **Paper proof · Finite geometric obstruction** matches the claim that was proved.

Headline (1), (7), and (8) are **Paper proof**. The finite replay is a **Finite certificate** and does not promote any asymptotic. Odd leading coefficients and the fixed-root zero-carry bound are **Open**. No Ridout input enters (1)–(9).

## 4. Replay

The standalone verifier’s own AST gate and the independent walk agree. The printed counts match the loop bounds: \(15\) monic polynomials, both orientations, \(\sum_{u=0}^{128}(u+1)=8385\) intervals per orientation, and \(15\cdot 2\cdot 8385=251550\); two-cut norms \(\sum_{m=1}^{64}m=2080\) per orientation and \(30\cdot 2080=62400\); \(15\cdot 2\cdot 4=120\) packing cuts. The monic list includes the nonsquarefree values \(8,12,18,32\), the negative traces \(-11\) and \(-17\), the negative integer part \(-1234567\), and the large pair \((B,C)=(10^{18},5\cdot 10^{17})\). All of those runs passed the positive-carry bound, the signed charge (5), the trace identity, and the two-cut norm. Four power-of-two leading coefficients passed the bit-shift and defect-shift checks. The odd-leading control reproduced \((1,2,1,2)\). Seven signed zero-runs attained the factor \(8\).

## 5. Wave III blueprint

The blueprint is a formalization plan for the paper argument, with the final statement in the frequent quantifier \(\exists^\mathrm{f}\). That quantifier is the limsup in (1). The proposed carry is `quadraticCarry (binaryCoefficient y) (-B) (-C)`. In `ClassicalDigitBounds.lean` the recurrence is \(T_0=-c\) and \(T_{k+1}=2T_k-r_{k+1}+L a_{k+1}\), for the equation \(y^2-Ly+c=0\). Substituting \(L=-B\) and \(c=-C\) recovers \(T_0=C\) and \(T_n=2T_{n-1}-r_n-Ba_n\). The existing parity lemma, tail identification, and `wordAt_neg_add` have the same shape; the blueprint marks the new interval, envelope, and endpoint lemmas as obligations. The private popcount identity in `DigitMassTransfer.lean` is named as private, with an instruction to extract it or rederive it. The dependency order runs from the translated root through the carry inequality and the Abel envelope, in parallel with the saturation chain, into the excess statement, and only then into complementation, dyadic shift, and base-\(4\) alignment. The signed dichotomy is placed downstream and does not declare a zero-count theorem. The plan consumes no Ridout hypothesis, no quadrature certificate, and no unproved saturation axiom.
