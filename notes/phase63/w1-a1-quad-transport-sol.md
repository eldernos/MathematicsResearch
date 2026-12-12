# Phase 63 Wave I A1 · Signed-zero transport for the reflected quadratics

**Paper proof.** For each root, the numerical gate is equivalent to the
initialized signed-zero test. Every sufficiently long pass begins at a
pair column that either has two distinct unordered representations or
immediately follows an occupied diagonal. The former columns have
injective positive-shift witnesses. The weight can be recovered from
the clearance after the selected pair column to within an additive
constant per pass. An exact initialized-square equality selects the
columns that enter this estimate.

**Open.** The transport and overlap charges leave the weighted clearance
inequality in §5. Its required coefficient is \(11/200\). The result
below gives an equivalent inequality on the same cuts and a calculation
to exchange with Track C.

## 1. Root initialization and reflection

For \(z=2-\sqrt2\), use \((H,C,\Delta)=(4,2,8)\). For
\(z=2-\varphi\), use \((H,C,\Delta)=(3,1,5)\), with
\(\varphi=(1+\sqrt5)/2\). In each case \(F(v)=v^2-Hv+C\) decreases
strictly on \([0,1]\), \(F(0)>0>F(1)\), and its unique zero there
is \(z=(H-\sqrt\Delta)/2\). The first occupied position \(e\) is 1 in
the first case and 2 in the second, since \(1/2<2-\sqrt2<1\) and
\(1/4<2-\varphi<1/2\).

Write \(d_m\) for the ordinary one-based binary digits of \(z\),
\(E=\{i\ge1:d_i=1\}\), \(S(m)=|E\cap[1,m]|\), and
\(r_s=\#\{(i,j)\in E^2:i+j=s\}\), counting ordered pairs. At every
\(m\ge0\) define
\[
 B=2^m,\qquad A_m=\sum_{i\le m}d_i2^{m-i},\qquad
 L_m=\sum_{s\le m}r_s2^{m-s},\qquad
 D_m=A_m^2-HA_mB+CB^2 .
\]
The exact prefix bracket is
\[
 F(A_m/B)>0>F((A_m+1)/B).
\]
It is equivalent to \(A_m=\lfloor Bz\rfloor\), since the root is
irrational and \(F\) is strictly decreasing on the whole bracket.
The initialization \(T_0=-C\) and the recurrence
\(T_m=2T_{m-1}-r_m+Hd_m\) give \(T_m=HA_m-CB-L_m\). Thus
\[
 BT_m=(A_m^2-BL_m)-D_m.
\]
The normalized old square tail \((A_m^2-BL_m)/B\) is at most \(S(m)\).
For each first member \(i\le m\), even filling every potential partner
\(j=m-i+1,\ldots,m\) contributes only \(1-2^{-i}<1\). Since \(D_m>0\),
\(T_m<S(m)\), including the empty prefix. The full root equation gives
\[
 T_m=\sum_{s>m}2^{m-s}r_s-H\{2^m z\}>-H .
\]
In particular the exact bracket and the global walls hold at all
cuts. Even the walls alone with the stated initialization fix the
infinite word: if a binary support represents \(v\in[0,1]\), then
\(2^{-m}T_m\to-C+Hv-v^2\) by the unrolled recurrence and absolute
convergence. The walls force this limit to be zero, so \(v=z\).
At every finite cut the exact bracket also selects a unique prefix.
These facts explain why the BA-285 support and the BA-289 local
continuations cannot give controls under the retained hypotheses.
Their initialized exits were verified in [Phase 62 Wave II](../phase62/w2-ex-quad-pie-sol.md#1-global-consistency-from-a-fixed-prefix).
See [BA-285](../../docs/atlas/barriers.toml#L4583) and
[BA-289](../../docs/atlas/barriers.toml#L4647).

For either \(x=\sqrt2\) or \(x=\varphi\), irrationality gives
\(\lfloor2^m z\rfloor=2^{m+1}-1-\lfloor2^m x\rfloor\). Subtract twice
the identity at \(m-1\) to get \(d_m(z)=1-d_m(x)\). Hence excess in
ones of \(z\) is excess in ordinary zeros of \(x\), and excess in
ordinary zeros of \(z\) is excess in ones of \(x\). Each root has its
own cut sequence.

## 2. Exact gate and Phase 62 budget

**Paper proof.** For consecutive \(p<R\) of \(E\) with \(R-p\ge3\),
set \(t=R-3\), \(h=\lceil\log_2 S(p)\rceil\), and let \(a_s\) count
ordered pairs from \(E\cap[1,p]\). Put
\[
 U_R(k)=r_R+2r_{R-1}+4r_{R-2}+\sum_{j=1}^k2^{-j}a_{R+j}.
\]
All carries \(T_m\) for \(p\le m\le t\) are nonnegative. If any were
at most \(-1\), the next two cuts have \(d=0\), so
\(T_{m+2}\le-4\le-H\), violating the strict lower wall.

The prefix before \(R\) has value \(v=(A_R-1)/2^R\), and
\(2^R(z-v)=1+u\) for \(u=\{2^Rz\}\). The pair columns through \(R\)
are all old. Expanding the recurrence from \(t\) through \(R\),
and splitting the square of \(v\) at \(R\), gives
\[
 \begin{aligned}
 T_R&=8T_t-4r_{R-2}-2r_{R-1}-r_R+H,\\
 2^RF(v)&=\sum_{s>R}2^{R-s}a_s-T_R+H,\\
 U_R(\infty)&=8T_t+2^RF(v)
             =8T_t+\sqrt\Delta(1+u)+2^{-R}(1+u)^2 .
 \end{aligned}
\]
For each discriminant \(\sqrt\Delta\in(2,3)\) and \(R\ge4\), so the
noncarry term belongs to \((2,7)\). Each \(a_s\le S(p)\), so
\(0\le U_R(\infty)-U_R(h)\le S(p)2^{-h}\le1\). The nonnegative
integer \(T_t\) is zero exactly when \(1<U_R(h)<7\).

If a carry is zero in \([p,t]\), it stays zero to \(t\); the intervening
columns have \(d_m=0\), and nonnegativity forces \(r_m=0\) at each next
cut. Conversely, if \(T_t=0\), double backwards across the vacant
pair columns. With \(\sigma(t)=\max(\{s\le t:r_s>0\}\cup\{0\})\),
the zero cuts in this gap are exactly
\([\max(p,\sigma(t)),t]\). Indeed if \(\sigma(t)>p\), then
\(T_{\sigma(t)-1}=r_{\sigma(t)}/2>0\), and earlier zero cuts would
have persisted. Intersecting with \([1,N]\) gives precisely
\[
 B_R(N)=[\min(N,R-3)-\max(p,\sigma(R-3))+1]_+.
\]
Consequently the numerical-gate sum restricted by the strict
weight threshold and the signed-zero sum in the assignment are
identical for every \(N\), including \(p\le N<R\). The same identity
holds without the weight threshold.

**Conditional.** Under the contrary envelope
\[
 S(n)\le c\sqrt n+K_0 n^{1/10}+O(1),\qquad
 c=\sqrt{8/\pi},\quad K_0=(40\sqrt3)^{-4/5}/(6c\,2^{3/5}),
\]
[GF-539](../../docs/registry/GF.toml#L8251) supplies cofinal cuts
\(N=2X\) with \(\mathcal E(X)=\sum_{s\le X}(r_s-2)^2\ge87X/50\).
Its energy estimate and excess inequality are prior **Paper proof**
inputs. They use the **Kernel-verified** [Abel envelope](../../NormalityChecker/Phase57QuadraticFamily.lean#L521).
For clarity, if the long passing sum were bounded by
\((11/200+o(1))N^{3/5}\) on unbounded qualifying cuts, short passes
would add at most \((2/125+o(1))N^{3/5}\), by \(S(N)\) and
\(c<8/5\). The prior excess inequality would give
\[
 a_*=\limsup\frac{\sum_{s\le N}(r_s-2)_+}{N^{3/5}}
 \le \frac1{67}+4\left(\frac{11}{200}+\frac2{125}\right),
\]
where \(4cK_0<1/67\) follows by fifth powers. The prior energy
estimate is \(\limsup\mathcal E(X)/X\le59/50+2\sqrt{8/5}\,a_*^{5/4}\)
along these cuts. The slack
\[
 (87/50-59/50)^4-
 16(8/5)^2\bigl(1/67+4(11/200+2/125)\bigr)^5
 =\frac{599611688672412176}{1030063710784912109375}>0
\]
would contradict the energy screen. Thus this is the precise
sufficient budget for forcing the ordinary-zero overshoot for \(x\).
It already suffices on an unbounded subsequence of qualifying cuts.
[Phase 62 energy estimate and budget](../phase62/w2-ex-quad-pie-sol.md#2-a-larger-sufficient-budget-on-cofinal-energy-cuts)

## 3. Transport and the first nonzero forcing column

**Paper proof.** Take successive passing ends \(R_1<R_2\), and
write \(a=R_1-3\), \(b=R_2-3\). Both \(T_a\) and \(T_b\) are the
genuine initialized zero. Multiplying each recurrence by \(2^{-m}\)
and telescoping yields, for each \(a<k\le b\),
\[
 2^{b-k}T_k=\sum_{m=a+1}^k2^{b-m}(Hd_m-r_m).
\]
At \(k=b\) this gives the exact positive and negative mass balance
\[
 H\sum_{m=a+1}^b2^{b-m}d_m=\sum_{m=a+1}^b2^{b-m}r_m .
\]
The partial sums on the right of the first formula are constrained
by the walls after division by \(2^{b-k}\). This keeps every genuine
intermediate carry. If \(b<R_1\) the balance forces every pair column
in the transport interval to vanish. If the first nonzero forcing
column \(q\) is before \(R_1\), then \(q=R_1-2\) or \(R_1-1\) and
\(T_q=-r_q\). The gate identity implies
\(4r_{R_1-2}+2r_{R_1-1}+r_{R_1}<7\), so \(r_{R_1-2}\le1\) and
\(r_{R_1-1}\le3\). These bounds allow a diagonal or a column with just one unordered
representation as the first forcing column. If \(R_1\le b\)
and forcing first occurs after \(R_1\), then \(r_{R_1}=H\). This
column already has two unordered representations: two off-diagonal
pairs for \(H=4\), or one off-diagonal pair and a diagonal for \(H=3\).
The same conclusion at column \(R_1\) holds if all the forcing
vanishes through \(b\) with \(R_1\le b\).

For any column \(s\) with \(r_s\ge3\), choose the two smallest
lower endpoints \(i<j\) of its unordered representations, allowing
the diagonal. Then \(i,j\le s/2\). The positive shift \(h'=j-i\)
has two distinct starts \(i,s-j\), with endpoints
\(j,s-i\). The witness \((h',i,s-j)\) recovers \(s=i+(s-j)+h'\),
so a specified witness pays for at most one column globally. For
\(r_s=1\) one can charge the diagonal itself, which determines
\(s\). A column with \(r_s=2\) has just one unordered representation
by parity. A charge requiring two representations of that column
therefore needs a different column. This restriction is already
visible for literal zero-to-zero transport. For \(2-\sqrt2\),
\(T_4=T_6=0\) and the first forcing is the single unordered pair
\((1,4)\) at 5. For \(2-\varphi\), \(T_5=T_{12}=0\) and the
first forcing is the diagonal \((3,3)\) at 6. These are
**Finite certificate** examples for general zero endpoints.
They make no claim about two successive long passing ends.

The unweighted fixed-shift bound also follows directly. If a shift
\(h'>0\) has \(D\) starts with both endpoints at most \(X\), send
distinct starts \(i,j\) to \((i,j+h')\). The map is injective for
fixed \(h'\); swapping the starts yields a distinct unordered
representation of the same sum. At a column with \(r_s\ge4\)
there are at most \(r_s\le2(r_s-2)\) possible images. At \(r_s=3\)
one extra image is allowed, paid by the diagonal, and there are at
most \(S(X)\) such diagonals. Therefore
\[
 D(D-1)\le2\sum_{s\le2X}(r_s-2)_+ + S(X).
\]
These charges count all repeated pair columns between passing ends,
including their first such column. In the interior of any passing
zero run all pair columns are vacant. Also the normalized transport
identity is unchanged when an endpoint slides within its zero run:
all added or removed \(Hd_m-r_m\) vanish. Its equality has no factor
measuring the length of a quiet interval.

## 4. The pair column at the start of a long pass

**Paper proof.** For a pass with \(p>e\) and \(t\ge p+e\), the
column \(p+e\) contains \((p,e)\) and its reverse. Thus
\(q=\sigma(t)\ge p+e\), and \(B_R(N)=[\min(N,t)-q+1]_+\).
Here \(d_q=0\), \(T_q=0\), and \(r_q=2T_{q-1}\ge2\).
There are exactly two cases.

- If \(r_q=2\), then \(T_{q-1}=1\). Reducing the recurrence
  modulo two shows \(r_{q-1}\) is odd. For \(H=4\) the digit
  term is even, and for \(H=3\) we have \(q-1>p\) since \(e=2\).
  The binary square thus has the occupied diagonal
  \(((q-1)/2,(q-1)/2)\) at \(q-1\). The diagonal uniquely
  identifies \(q\).
- If \(r_q\ge4\), its multiplicity is even, so there are two
  off-diagonal representations. Choose the positive-shift witness
  from §3. The last drop from a carry at least 2 to zero in this
  gap is at \(q\), with all subsequent carries to \(t\) zero.

In the first case the last positive carry is at \(q-1\). One can
also locate a descent independently within a transport ending at
this pass. Put \(u=p+e-1\). Nonnegativity and \(r_{u+1}\ge2\)
give \(T_u\ge1\). If \(T_u=1\), then \(q=u+1\) and the diagonal
case applies. Otherwise the first descent to a carry at most 1
after \(u\) has \(r_s\ge3\), so the first such pair column and
every later column with multiplicity at least 3 can be charged
by §3. The last such descent occurs at \(q\) or \(q-1\). Indeed
if it lands at 1, the cut has even index by diagonal parity,
and the next cut before or at \(t\) has even carry and cannot
exceed 1. It therefore lands at zero with \(r=2\).
For a transport from a preceding passing end, \(p\ge R_1\), so the
descent near the receiving pass is within the transport interval.

Let \(\tau(q)=\min\{s>q:r_s>0\}\) and define the clipped pair
clearance
\[
 V_N(q)=\min(N+1,\tau(q))-q\qquad(q\le N).
\]
Since \(q=\sigma(R-3)\), we have \(R-2\le\tau(q)\le R+e\), the
upper bound using \(R+e\) itself. For every included pass with
\(B_R(N)>0\),
\[
 0\le V_N(q)-B_R(N)\le e+2.
\]
The two witness types also bound \(V_N(q)\) by ordinary successor
gaps. In the overlap case let \(g(i)=\min(E\cap(i,\infty))-i\).
For any member \(i\) of either representation of \(q\), advancing
\(i\) to its successor gives a pair column at \(q+g(i)\); hence
\(V_N(q)\le g(i)\) for all four endpoints. In the diagonal case
put \(\gamma(i)=\min(E\cap[i+2,\infty))-i\) for \(i=(q-1)/2\).
Advancing one member of the diagonal gives a pair column
\(q-1+\gamma(i)>q\), so \(V_N(q)\le\gamma(i)-1\).
These are bounds on a weight attached to an injective witness.
The unweighted fixed-shift bound alone supplies no estimate
on those successor lengths.

## 5. Exact surviving inequality and Wave II handoff

**Paper proof.** For a pair column \(q\le N\), use
\(p=p(q)=\max(E\cap[1,q])\) and
\(R=R(q)=\min(E\cap(q,\infty))\). Consider rows satisfying
\[
 r_q>0,\quad p>e,\quad p+e\le q\le R-3,\quad
 k_N(q):=\min(N,R-3)-q+1>N^{1/10}/100 .
\]
The initialized-square filter for these rows can be stated using
only the prefix at \(p\). In fact, with
\(r_s^{(p)}=\#\{(i,j)\in(E\cap[1,p])^2:i+j=s\}\), put
\[
 W_p(q)=\sum_{q<s\le2p} r_s^{(p)}2^{2p-s},\qquad
 D_p=A_p^2-HA_p2^p+C2^{2p}.
\]
Splitting \(A_p^2\) at column \(q\) and using \(A_q=2^{q-p}A_p\)
gives
\[
 T_q=2^{q-2p}\bigl(W_p(q)-D_p\bigr).
\]
Thus the filter is the integer equality \(W_p(q)=D_p\).
For fixed \(p\), \(W_p\) strictly decreases across the occupied
old pair columns, so at most one such column can pass the filter.
For any row that passes, \(T_q=0\) and the global wall implies
that the zero persists and the pair columns vanish through \(R-3\).
Thus this row recovers the original pass and \(q=\sigma(R-3)\).
Conversely each long pass yields exactly such a row when \(N\)
is sufficiently large. The initial gap \(p=e\) has fixed weight,
and any pass with \(R-3<p+e\) has weight at most \(e\).
This establishes the correspondence even when \(R>N\).

Let \(\mathcal Q_N\) denote the rows satisfying these conditions
and the initialized-square equality. Define
\(\tau_p(q)=\min\{s>q:r_s^{(p)}>0\}\). This successor is finite on
the selected rows since \(D_p>0\) and \(W_p(q)=D_p\).
The first new pair using a position beyond \(p\) is at \(R+e\).
Consequently the remaining inequality is
\[
 \sum_{q\in\mathcal Q_N}
   \bigl(\min(N+1,\tau_p(q),R(q)+e)-q\bigr)
 \ \le\ \left(\frac{11}{200}+o(1)\right)N^{3/5}.
 \tag{A1}
\]
The summands can be grouped into the diagonal inputs \(r_q=2\)
and the positive-shift inputs \(r_q\ge4\) of §4. The left side
exceeds the target gate sum by at most \((e+2)S(N)=O(\sqrt N)\)
under the contrary envelope. This error is \(o(N^{3/5})\), so
(A1) is equivalent to the requested coefficient bound on any
sequence of qualifying cuts.

For a second form of (A1), put \(\kappa_p=2p-\operatorname{bitlength}(D_p)\),
where the bit length of a positive integer \(D\) is
\(1+\lfloor\log_2 D\rfloor\). The old prefix value \(v=A_p/2^p\)
satisfies \(2^RF(v)=2^{R-2p}D_p\in(2,7)\) by §2. It follows that
\(R\) is \(\kappa_p+2\) or \(\kappa_p+3\). Evaluate
\(F(v+2^{-(\kappa_p+2)})\) to select it: the sign is positive
precisely for \(R=\kappa_p+2\), by monotonicity and the two
possible ranges of \(z-v\). The bracket comparison is within
\([0,1]\) because \(R-p\ge3\) implies \(\kappa_p\ge p\).
Thus the strict cutoff defining \(\mathcal Q_N\) can be evaluated
from the prefix integer and one exact sign comparison. On the
selected rows,
\[
 0\le k_N(q)-[\min(N+1,\kappa_p)-q]_+\le1 .
\]
The sum of these norm-derived lengths over \(\mathcal Q_N\) has
the same required coefficient, since the total error is at most
\(S(N)\). This form leaves Track C with a matching problem between
the uncarried old square tail and the genuine norm, with an
explicit weight once matched.

**Open.** Track C can use the equality \(W_p(q)=D_p\) to select rows
from the initialized square and seek a bound on the weighted
clearances of just those rows. The corresponding norm is strictly
positive, and the next old pair column on a selected row lies in
\([R-2,2p]\). These tests retain the initialized numerator and the
genuine digit successor. The overlap count has no clearance weight,
and using the Phase 62 excess bound to estimate it introduces a
term proportional to the gate sum itself. The transport reduction
does not close (A1). This is a missing estimate at the literal
roots, with no countermodel under the full prefix and carry
conditions.

## 6. Verification receipt

**Finite certificate.** The [standalone verifier](../../scripts/phase63_w1_a1_quad_transport_sol.py)
checks the exact brackets, reflection direction and carry walls
through position 1,024 for each root. It checks the numerical gate,
its norm identity, the passing intervals including clipping before
the successor, the norm-derived successor and row filter, and
every pair of genuine zero cuts in that range.
The overlap checks cover every column with multiplicity at least
three through 1,024, their clearance bounds, and all fixed shifts
of the support through 192. The verifier also checks the Phase 62
rational slack. Its embedded AST audit exercises 13 rejection
fixtures, and there are six arithmetic rejection fixtures.

| Root | Zero cuts through 1,024 | Gaps tested | Passing \((p,R,B_R(R))\) |
| --- | --- | ---: | --- |
| \(2-\sqrt2\) | \(1,4,6,9,10\) | 122 | \((1,4,1)\) |
| \(2-\varphi\) | \(5,12,21\) | 134 | \((3,8,1)\) |

For \(2-\varphi\), the passing interval starts at pair column 5
and charges the diagonal at 4. For \(2-\sqrt2\), the only sampled
pass is the initial gap. The finite range contains only one
passing end for each root, so the zero-to-zero transport checks
use all genuine zero cuts. The proof of transport between two
passing ends is in §3.

The repository base was `03e83e6d96c58511c3ecadd76b2fac546b3adad3`.
Windows CPython 3.13.13 ran these commands.

~~~sh
python -I -B scripts/phase63_w1_a1_quad_transport_sol.py
python -I -B -O scripts/phase63_w1_a1_quad_transport_sol.py
~~~

Hail Linux CPython 3.14.4 ran `python3 -I -B /proc/self/fd/<fd>`
and `python3 -I -B -O /proc/self/fd/<fd>` with the exact source
bytes in an inherited anonymous memory file. All four runs
exited 0 with byte-identical stdout and empty stderr. The verifier
and the note contain zero CR bytes.

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Verifier | 14,248 | `1b252f2a3314bcc7383574be4a27c07d6f077e1462436bc0aab90b38866902e3` |
| Stdout | 550 | `33e8933edfb4f8832987f5bc9be546ce78635d071cf446abd0527e30b6249285` |
| Stderr | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The local arithmetic research catalogue reported a missing data
root. The verifier uses public mathematical definitions and its
own exact prefix calculations. Cross-model review is not independent
human peer review.
