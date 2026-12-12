# Phase 63 Wave II · Binary and ternary initialized squares

Exchange W2-Ex-QuadTernary-AC. The inputs are [A1](w1-a1-quad-transport-sol.md),
[A2](w1-a2-quad-dyadic-astra.md), [C1](w1-c1-phi-ternary-sol.md),
[C2](w1-c2-sqrt2-ternary-astra.md), their four frozen verifiers and
[the Track A run record](search-runs.md#track-a--reflected-binary-quadratics).
Write \(\varphi=(1+\sqrt5)/2\). Counts start at fractional position 1.
Each assertion about unbounded cuts applies separately to each number and digit.

* **Lean-supported paper proof.** For \(x=\sqrt2,\varphi\), the number of
  **ones** among the first \(n\) binary digits of \(x\) exceeds
  \[
       \sqrt{8n/\pi}+n^{1/4}/44
  \]
  for unbounded \(n\). Under A2's contrary envelope for \(2-x\), **every**
  sufficiently large even \(N\) has \(G_{\rm long}(N)>N^{3/4}/27\).
  Both strengthen the corresponding A2 exponents. The improvement comes
  from charging the two orientations of a repeated difference together.
* **Conditional.** If \(x\) eventually avoids the ternary digit 1, then
  for **each** of 0 and 2 its count through \(n\) exceeds
  \(\sqrt{4n/\pi}+n^{1/4}/600\) for unbounded \(n\). This implication
  has a **Paper proof** from the initialized square. It uses no
  Diophantine approximation theorem.
* **Paper proof** using **External input** in §6. The moving-prime
  conclusion transfers to the matched binary tails at distinct
  comparable occupied predecessors. Reusing a predecessor invalidates
  the conclusion. The ternary argument gives a positional excess,
  with no necessary excess in the energy of the square bins.
* **Open.** Neither the reflected upper estimate nor individual
  recurrence of the middle trit follows here. In §4 the remaining
  test counts just one type of filtered sum, with a strict rational margin.

The only **Kernel-verified** ingredient invoked for the binary applications
is the Abel envelope identified in A2 §2. Its elementary calculation is
included below for independence. The new combinatorics and carries are
paper arguments. No new Lean check, roster change or change to Candidate P
is claimed. Cross-model review is not independent human peer review.

## 1. Counting both directions of a rectangle

**Paper proof.** For a finite set \(V\) of integers write \(r_s\) for its
ordered sum counts, including the diagonal, \(A_V=\sum_s(r_s-2)_+\),
\(F_s=\{x\in V:s-x\in V\}\) and call \(s\) bad when \(r_s>2\).
Let \(d(x)\) count bad sums incident with \(x\), one per sum.
For \(h>0\) write \(K_h=\{u:u,u+h\in V\}\), \(k_h=|K_h|\).
Then
\[
       3\sum_{h>0}(k_h-2)_+
           \ \le\ \sum_{x\in V}\binom{d(x)}2 .                    \tag{1}
\]
In particular the right side under a degree cap \(\tau\) is at most
\(\tau(2A_V+|V|)/2\). Indeed each bad \(r_s\ge4\) costs at most
\(2(r_s-2)\) incidences and \(r_s=3\) uses an extra diagonal.

For the proof let a rectangle be \((h,u,v)\) with \(u<v\) in \(K_h\).
Put \(d=v-u,\ a=k_h,\ b=k_d\). Both counts are at least two.
Transposition sends this rectangle to \((d,u,u+h)\), interchanges
\(a,b\) and is an involution, including when \(d=h\).
Consider
\[
              L=\sum_{\rm rectangles}\frac{a-2}{b-1}.
\]
Each third start \(x\in K_h\setminus\{u,v\}\) produces
\(s=x+u+h,\ t=x+v+h\). These are distinct bad sums since
\(x+(u+h)=(x+h)+u\) has distinct unordered representations,
and likewise for \(v\). Each of \(x,x+h\) belongs to \(F_s\cap F_t\).
The data \((s,t,x,x+h)\) recover the rectangle and the third start.
The map \(w\mapsto s-w\) on this intersection lands injectively in
\(K_{t-s}\). Thus with \(c_{st}=|F_s\cap F_t|\),
\[
 L\le\sum_{\substack{s<t\ {\rm bad}\\ c_{st}\ge2}}
       \frac{\binom{c_{st}}2}{k_{t-s}-1}
 \le \frac12\sum_{s<t\ {\rm bad}} c_{st}
 =\frac12\sum_x\binom{d(x)}2 .
\]
This keeps the actual shift of A1's witness in the denominator.

For \(a\ge2\) let \(f(a)=(a-2)/\binom a2\le1/3\), by
\((a-3)(a-4)\ge0\) on integers. Unless \(a=b=2\),
\[
       \frac{a-2}{b-1}+\frac{b-2}{a-1}\ge1.
\]
This is immediate if one count is two. Otherwise sum the two reciprocal
ratios of \(a-1,b-1\) and subtract \(1/(a-1)+1/(b-1)\le1\).
Hence \(3(f(a)+f(b))\) is at most twice the displayed sum, also in
the omitted zero case. Sum over all rectangles using transposition.
The sum of \(f(a)\) alone is \(\sum_h(k_h-2)_+\). This gives (1).
Counting orientations with their actual denominators saves one degree
factor compared with A2 (7). No assumption of distinct corner values
was made.

**Paying for deletion.** Let \(C_l(V)\) count pairs \(x<y\) in \(V\)
with \(y-x\le l\), and let \(J=\max_{x\in V}|V\cap[x-l,x+l]|\),
zero for the empty set. Repeatedly remove any vertex of current degree
greater than \(\tau>0\), recomputing degrees each time. Write \(W\)
for the final set. Then
\[
 \begin{split}
 2\tau |V\setminus W|&\le A_V-A_W+2|V|,\\
 C_l(V)&\le 2l+\frac{\tau}{6}(2A_W+|W|)
             +\frac{J}{2\tau}(A_V-A_W+2|V|).                     \tag{2}
 \end{split}
\]
Indeed, each deleted incidence loses two units of excess except for a
possible one-unit shortage when deleting a diagonal or when a bad count
is three. There are at most \(|V|\) diagonal deletions. A particular
sum can leave multiplicity three just once and had an original diagonal.
This proves the first inequality. Pay two pairs per possible positive
shift in \(W\), use (1) for the rest and restore at most \(J\) pairs
per deletion. The two excess budgets in (2) are disjoint.

## 2. From a square-root profile to positive excess

**Paper proof.** For an infinite support in the positive integers let
\(S(i)\) count its elements through \(i\), \(P(n)=\sum_{s\le n}r_s\)
and \(A(n)=\sum_{s\le n}(r_s-2)_+\) with full ordered columns.
Suppose along some unbounded \(X\) that
\[
       S(i)=c\sqrt i+o(\sqrt X)\qquad(0\le i\le X)
                                                                  \tag{3}
\]
uniformly, with \(c>0\). Take \(V=E\cap[1,X]\), \(l=X/k\) and
\(\tau=tX^{1/4}\) for fixed \(k>1,t>0\).
Then \(A_V\le A(2X)\) and \(J\le(c\sqrt{2/k}+o(1))\sqrt X\) by
concavity. The count \(C_l(V)/X\) tends to \(c^2 I(1/k)\), where
\[
 I(a)=\int_0^1\big(\min(1,\sqrt{u^2+a})-u\big)\,du
     =\frac{1-\sqrt{1-a}}2+\frac a2\log\frac{1+\sqrt{1-a}}{\sqrt a}.
\]
Indeed in the coordinate \(u=\sqrt{x/X}\), each fixed interval has
mass tending to \(c\) times its length after division by \(\sqrt X\).
Inner and outer grid approximations to \(u<v,\ v^2-u^2\le a\) agree
in the limit since its boundary has area zero. Integrate first in \(v\)
and split at \(u=\sqrt{1-a}\) for the formula.

If \(A(2X)\le \alpha X^{3/4}\) on a subsequence, (2) gives
\[
    c^2 I(1/k)-2/k\ \le\
           \alpha\max\{t/3,\ c\sqrt{2/k}/(2t)\}.                  \tag{4}
\]
The terms in (2) involving only \(|V|\) cost \(O(X^{3/4})=o(X)\).
The following rows contradict (4), so in each row
**eventually \(A(2X)>\alpha X^{3/4}\)** along (3).

| \(c^2\) | \(k\) | \(t\) | upper bound for \(c\sqrt{2/k}\) | \(\alpha\) | lower margin |
|---|---:|---:|---:|---:|---:|
| \(8/\pi\) | 8 | \(11/10\) | \(4/5\) | \(1/4\) | \(1/330\) |
| \(4/\pi\) | 128 | \(1/2\) | \(1/7\) | \(1/100\) | \(23/211200\) |

For exact margins use \(25/8<\pi<22/7\), \(1-\sqrt{1-a}>a/2\)
and \(\log(\sqrt k+\sqrt{k-1})>5/3,3\) respectively. For the latter
replace the arguments by \(27/5,21\), then keep 4 and 11 terms
respectively of \(2\sum_{j\ge0}z^{2j+1}/(2j+1)\), \(z=(w-1)/(w+1)\)
for \(\log w\). All comparisons are rational after squaring positive
radical bounds. For **every** fixed \(c>0\), taking \(k\) large makes
the left side of (4) positive by the logarithm. This supplies some
\(\alpha(c)>0\) even when neither row applies.

**Profile criterion (`Paper proof` / `Lean-supported paper proof`).** Here is the Abel calculation used with A2 (for $c = \sqrt{8/\pi}$, the pair-mass upper envelope is kernel-verified in `NormalityChecker.Phase57QuadraticFamily.pairMass_le_abel_envelope`, while the integral deficit step (5) → (3) and the general-$c$ case below are paper-proved).
Put \(\mu=\pi c^2/4\). Assume \(S(i)\le c\sqrt i+D\) through \(2X\),
\(0\le D=o(\sqrt X)\), and \(P(i)\ge\mu i-o(X)\) uniformly through \(X\).
Extend \(S\) by floors. Summing \(S(i-x)\) over occupied \(x\le i\)
and integrating the resulting square roots gives
\[
 P(i)\le c\int_0^i\frac{S(v)}{2\sqrt{i-v}}\,dv+D S(i)
       \le\mu i+2c\sqrt i\,D+D^2\quad (i\le2X).                   \tag{5}
\]
Here the integral of \(\sqrt v/(2\sqrt{i-v})\) is \(\pi i/4\).
If \(S(i)\le c\sqrt i-\epsilon\sqrt X\) for some \(i\le X\), the last
\(\epsilon^2 X/(4c^2)\) units before \(i\) lie in the integration
interval. Monotonicity leaves a deficit at least \(\epsilon\sqrt X/2\)
there relative to the upper profile. The integral term loses at least
\(\epsilon^2 X/4\), contradicting the lower bound. This proves (3).

## 3. Ordinary binary ones and a quadratic family

**Lean-supported paper proof** (for power-of-two $a$, combining `NormalityChecker.Phase57QuadraticFamily.pairMass_le_abel_envelope` with the paper-proved transposition and integral-deficit bounds; **Paper proof** for general non-power-of-two $a$ with $\mu < 2$, which uses the general-$c$ calculation (5)). For \(y=x-1\) write \(e_i\) for its
bits. The two equations are \(y^2+B y=1\) with \(B=2,1\) respectively.
Here is a more general statement. Let \(0<y<1\) be irrational with
\[
                a y^2+b y=C,\qquad a,C\in\mathbb Z_{>0},
                \quad b\in\mathbb Z_{\ge0}.
\]
On \(\{1,\ldots,2a\}\) iterate doubling with the positive residue
representative modulo \(2a\). Let \(\mu\) be the least cycle mean
divided by \(a\), and \(c=\sqrt{4\mu/\pi}\).
Then some \(\delta(a)>0\) gives \(S(n)>c\sqrt n+\delta(a)n^{1/4}\)
for unbounded \(n\). For **any power of two** \(a\), including 1,
one can take \(c=\sqrt{8/\pi}\), \(\delta=1/44\). In particular
this applies to the fractional part of \(\sqrt m\) for every positive
nonsquare integer \(m\), by expanding about \(\lfloor\sqrt m\rfloor\).
There is no claim of optimality for general \(a\).

Use the actual integer carries
\[
 U_0=C,\qquad U_i=2U_{i-1}-a r_i-b e_i
     =\sum_{s>i}2^{i-s}(a r_s+b e_s).
\]
They are positive by the infinite support and bounded by
\(a(S(i)+2)+b\) since \(r_{i+j}\le S(i)+j\).
Let \(\lambda_i\) be the positive representative of \(U_i\bmod 2a\),
and \(v_i=U_i-\lambda_i\ge0\). Outside digits and occupied diagonals
there are only even \(r_i\) and \(e_i=0\). Thus \(\lambda_i\) is
obtained by the doubling map, and \(2\lambda_{i-1}-\lambda_i\) is
0 or \(2a\). Through \(n\) there are at most \(2S(n)\) exceptional
steps. On each intervening orbit the sum of representatives is at least
\(a\mu\) times its length less a constant depending only on \(a\),
by removing the initial transient and an incomplete cycle. Hence
\[
 \sum_{i=0}^{n-1}\lambda_i\ge a\mu n-O_a(S(n)+1),\qquad
 aP(n)=\sum_{i=0}^{n-1}U_i+U_0-U_n-bS(n).
\]
On regular steps \(a(r_i-2)_+\le2v_{i-1}\), and on other steps adding
\(4a\) suffices by the same recurrence. Consequently
\[
 P(n)\ge\mu n-O(S(n)+1),\qquad
 A(n)\le2(P(n)-\mu n)+O(S(n)+1).                                  \tag{6}
\]
All constants here may depend on the polynomial. If the proposed
overshoot fails, take \(D=\delta(2X)^{1/4}+O(1)\) in (5), absorbing
the finite initial segment. Equations (5) and (6) imply (3) and
\[
             A(2X)\le (4c\,2^{3/4}\delta+o(1)) X^{3/4}.
\]
Choose \(\delta>0\) with \(4c\,2^{3/4}\delta<\alpha(c)\).
If \(a\) is a power of two the unique cycle is \(2a\), hence
\(\mu=2\). The first row in §2 works because \(2^{3/4}<27/16\)
and \(4(8/5)(27/16)/44<1/4\). This proves the claims.
The argument also tolerates a fixed additive constant in a proposed
eventual upper envelope.

**Candidate P comparison.** For the two named numbers this supersedes
the \(n^{1/6}/160\) ordinary-ones conclusion, and dominates any fixed
multiple of \(n^{1/10}\) eventually on the new overshoot sequence.
The signs of the carries matter. The complementary bits of \(2-x\)
count zeros of \(x\), so the ordinary result supplies no reflected
upper bound. The next section keeps Candidate P's contrary envelope
and its literal successors unchanged.

## 4. Matching the reflected square to the remaining weight

Take \(z=2-x\), with \((H,C)=(4,2),(3,1)\) respectively,
\(z^2-Hz+C=0\) and \(\Delta=H^2-4C\). Let \(d_i,E,S,r,P,A\)
now refer to the bits of \(z\), \(e=\min E\) (1 or 2) and
\(A_p=\lfloor 2^p z\rfloor\) with a subscript for the prefix.
Use
\[
 T_0=-C,\quad T_i=2T_{i-1}-r_i+Hd_i,\quad -H<T_i<S(i),\qquad
 D_p=A_p^2-HA_p2^p+C\,2^{2p}.
\]
The prefix bracket gives \(D_p>0\). As in A1 §1, unrolling the
recurrence and dividing by \(2^i\) gives limit \(-C+Hv-v^2\)
for the real \(v\) represented by any infinite control. The walls
force zero and the unique root in \([0,1]\) is \(z\). Thus the
controls below do not allow independent prefixes at different cuts.

For consecutive \(p<R\) in \(E\) with \(p\le N,\ R-p\ge3\), set
\(t=R-3\), \(\sigma(t)=\max(\{s\le t:r_s>0\}\cup\{0\})\) and
\(B_R(N)=[\min(N,t)-\max(p,\sigma(t))+1]_+\).
Sum this over \(T_t=0\) to obtain \(G(N)\), and only over weights
\(>L=N^{1/10}/100\) to obtain \(G_{\rm long}(N)\).
Always keep the true successor, also for \(R>N\).
Two further zero digits after any negative carry in \([p,t]\)
would breach the lower wall. Thus all carries there are nonnegative,
a zero persists to \(t\), and the intervening pair columns vanish.
Backward recurrence shows exactly the clipped final interval is paid.
In particular \(G\) is nondecreasing. For any two passing cuts \(a<b\),
\[
       2^{b-i}T_i=\sum_{j=a+1}^i 2^{b-j}(Hd_j-r_j),\quad a<i\le b.
\]
The right side vanishes at \(b\). Sliding inside a zero run changes
no forcing term in the normalized identity.

**Lean-supported paper proof.** Assume
\[
 S(n)\le c\sqrt n+K_0 n^{1/10}+O(1),\qquad c=\sqrt{8/\pi},
 \qquad K_0=(40\sqrt3)^{-4/5}/(6c\,2^{3/5}).                        \tag{7}
\]
The A2 §2 carry bounds give
\[
 P(n)\ge2n-2G(n)-O(S(n)+1),\qquad
 A(n)\le2(P(n)-2n)+4G(n)+O(S(n)+1)
      \le4G(n)+O(n^{3/5}).                                        \tag{8}
\]
Indeed the negative parts of \(T_i-2\) sum to \(2G(n)+O(S(n)+1)\).
The two cuts before each new digit cost \(O(1)\), and carry 1 needs
a digit or a diagonal by parity. On \(r_i>2\) the negative parts
cost only \(O(S(n)+1)\), since only the first zero in a deep run can
have \(r_i>0\). Summing \(r_i-2=2(T_{i-1}-2)-(T_i-2)+Hd_i\)
first everywhere, then over positive excess, gives (8) using (5).

If \(N=2X\) and \(G_{\rm long}(N)\le N^{3/4}/27\) unboundedly often,
the short weight is at most \(L S(N)=O(N^{3/5})\). Thus (8) and
monotonicity give the uniform lower hypothesis for (5). But (8)
would then give \(A(2X)\le(4\cdot2^{3/4}/27+o(1))X^{3/4}\),
strictly below the first row of §2. Hence under (7)
\[
             G_{\rm long}(N)> N^{3/4}/27                           \tag{9}
\]
at every sufficiently large even cut. This step does not need an
energy screen. In particular \(o(N^{3/4})\) along any unbounded
even cuts would suffice. This weakens the required upper estimate
beyond A2's \(o(N^{2/3})\) and beyond Candidate P's
\((11/200+o(1))N^{3/5}\).

### Exact initialized rows

**Paper proof.** For \(q\le N\) with \(r_q>0\) let \(p\) be the last
occupied position through \(q\), \(R\) the next one. Require
\[
  p>e,\quad p+e\le q\le R-3,\qquad k=\min(N,R-3)-q+1>L.
\]
If \(r_s^{(p)}\) counts pairs through \(p\), put
\[
 W_p(q)=\sum_{q<s\le2p} r_s^{(p)}2^{2p-s},\qquad
                   W_p(q)=D_p .                                   \tag{10}
\]
The second condition selects the row. Indeed, splitting \(A_p^2\)
at \(q\) yields \(T_q=2^{q-2p}(W_p(q)-D_p)\). The gate has retained
the incoming prefix and \(T_0\). There is at most one selected occupied
column per \(p\) by strict decrease across occupied columns.
The persistence argument gives exactly \(q=\sigma(R-3)\) and \(k=B_R(N)\).
Conversely a pass of this length has such a column for large \(N\)
since \(p+e\) is occupied in the pair sumset. The initial gap has
fixed weight, and \(R-3<p+e\) gives weight at most \(e\).

Here \(r_q=2T_{q-1}\). If \(r_q=2\), parity at \(q-1\) forces the
occupied diagonal \(i=(q-1)/2\). For odd \(H\) use \(e=2\), so
\(q-1>p\). Otherwise \(r_q\ge4\) and the first two smaller endpoints
\(i<j\) of unordered representations give the repeated positive shift
\((j-i,i,q-j)\). The typed witness determines \(q\) in both cases.
Let \(\tau_p(q)\) be the next occupied old column, finite by (10).
Then the next full column is \(\min(\tau_p(q),R+e)\) and
\[
 V_N(q)=\min(N+1,\tau_p(q),R+e)-q,\qquad 0\le V_N(q)-k\le e+2.        \tag{11}
\]
The overlap case bounds \(V_N\) by every successor gap of the four
witness endpoints, by advancing one endpoint. In the diagonal case
it is at most \(\min(E\cap[i+2,\infty))-i-1\). Retaining these bounds
does not turn the number of witnesses into their total length.

### A smaller sum on cofinal cuts

**Conditional.** Use A2 §5's cofinal cuts under (7),
\[
 N=2X,\quad 50\sum_{s\le X}(r_s-2)^2\ge87 X,\qquad G(2N)\le2^{16}G(N).
                                                                  \tag{12}
\]
Let \(m_d\) count **all** consecutive gaps of length \(d\) starting
through \(N\). Ordered distinct gaps of equal length map injectively
to \((p_i,R_j)\) of sum \(p_i+R_j=p_j+R_i\le2N\). The earlier end
and later start are both at most \(N\), even for the terminal gap.
This is a bad column and a count of three needs only one diagonal.
Thus
\[
 \sum_d m_d(m_d-1)\le2A(2N)+S(N).
\]
Dropping rows with \(m_{R-p}-1\ge2^{21} k\) costs at most
\((1/4+o(1))G(N)\) by (8), (9), (12).
With just the frozen A2 lower bound and (10), the remaining sum
of \(k\), or of \(V_N\), is at least
\((1/128-o(1))N^{2/3}\) since \(3/(4\cdot96)=1/128\).
With (9) it is at least \((1/36-o(1))N^{3/4}\).
This is the direct comparison on the original reduced population.

For a further reduction define the **actual** local excess
\(J(p,q)=\sum_{s=p}^q(r_s-2)_+\). The intervals \([p,q]\) are
disjoint by (10). Remove \(J(p,q)\ge32 k\), spending at most
\(A(N)/32\le(1/8+o(1))G(N)\). Finally all weights
\(k\le N^{1/4}/512\) cost at most \((1/320+o(1))N^{3/4}\)
using \(c<8/5\). The survivors \(\mathcal R_N\) are precisely
the rows of (10) satisfying
\[
    m_{R-p}-1<2^{21} k,\qquad J(p,q)<32 k,\qquad k>N^{1/4}/512.
\]
The following **single sufficient upper estimate** on unbounded cuts
(12) remains **Open** for each reflected number.
\[
      \sum_{q\in\mathcal R_N}\big(\min(N+1,\tau_p(q),R+e)-q\big)
         \le (1/50+o(1))N^{3/4}.                                  \tag{13}
\]
Indeed under (7) its lower coefficient is at least
\(5/(8\cdot27)-1/320=1/50+1/43200\).
Using just \(k\) in (13) is equivalent by (11) and \(S(N)=O(\sqrt N)\).
The cuts, predicates and total include any clipped terminal weight.
This is a sufficient residual problem, with no claim of an optimal
choice of constants or a unique minimal population.

There is a specific gap in the charging argument. Equation (1)
counts starts beyond two at the same shift. A1 needs only **two**
starts to certify a column, and a diagonal needs none. Even a
larger multiplicity pays an unweighted excess. The disjoint zero
intervals give only a linear budget. Fixed-shift bounds and the
total excess in (8) still contain \(G\) itself. There is no distinct
global control under the walls, and the finite data below do not
refute a cofinal inequality. In particular an artificial long gap
in an uninitialized support would not be a counterexample to (13).

## 5. Ternary transfer on the actual square

**Paper proof.** For \(x=\sqrt2,\varphi\) use \(x^2+bx=c_0\)
with \((b,c_0)=(0,2),(-1,1)\). In this section let
\(Q_i=3^i,\ P_i=\lfloor Q_i x\rfloor,\ u_i=Q_i x-P_i\),
\(B_i=2P_i+bQ_i,\ F_i=c_0Q_i^2-bP_i Q_i-P_i^2\).
Then \(B_i^2+4F_i=\Delta Q_i^2,\ \Delta=b^2+4c_0\). At every
absolute cut \(i=M+k\), with \(h=3^k,\ v=P_i-hP_M\),
\[
 F_i=h^2 F_M-h B_M v-v^2,\qquad B_i=h B_M+2v,\qquad
 0<F_i<B_i+1.
\]
The bracket in the integer cell picks the floor. Substitution of
\(1/3,2/3\) into the increasing polynomial \(t^2+B_it-F_i\)
gives the exact middle exit
\[
      d_{i+1}=1 \quad\Longleftrightarrow\quad
                 3B_i+1<9F_i<6B_i+4 .                             \tag{14}
\]
Here \(d_i=P_i-3P_{i-1}\). For the absolute carry
\(T_0=F_0,\ T_i=3T_{i-1}-B_0d_i-\sum_{j=1}^{i-1}d_jd_{i-j}\),
write \(S_i^{\rm old}=\sum_{1\le j,l\le i,\ j+l>i}d_jd_l3^{i-j-l}\).
With \(D=3^\ell\) the split and the bin are
\[
 \frac{F_i}{Q_i}=T_i-S_i^{\rm old}
       =\sqrt\Delta\,u_i-\frac{u_i^2}{Q_i},\qquad
 I_i=\lfloor D F_i/Q_i\rfloor=D T_i-\lceil D S_i^{\rm old}\rceil.   \tag{15}
\]
Consequently, for signs \(+,+,-,-\), a pair-sum equality of bins is
equivalent to
\(\sum\pm\lceil D S_i^{\rm old}\rceil\equiv D\sum\pm T_i\bmod 8D\).
The range of the genuine bins, each in \([0,3D)\), is essential.

### An outer digit bound under a last 1

**Conditional, with a Paper proof.** Suppose there is no 1 after
a fixed genuine cut \(M\), possibly zero. To count 2 take \(x\)
itself. To count 0 use the exact ternary complement \(2-x\), whose
prefix is \(2Q_i-1-P_i\) by irrationality. Its coefficients are
\((-4-b,c_0-4-2b)\), obtained by substitution. It has a negative
linear coefficient at the floor, so the positive bracket (14) is
used only on the original number. For either chosen coordinate
denote its actual coefficients and floors by the same letters in
this subsection. Its digits past the anchor are \(2e_j\) at
positions \(M+j\) with \(e_j\in\{0,1\}\). Use \(S,P,A,r\) of
§2 for these **positions** \(j\). At the shifted anchor the carry is
\[
 U_0=F_M,\qquad U_k=3U_{k-1}-2B_M e_k-4r_k,\qquad
 U_k=\sum_{j\ge1}3^{-j}(2B_M e_{k+j}+4r_{k+j}).                     \tag{16}
\]
In fact \((Q_M x-P_M)^2+B_M(Q_M x-P_M)=F_M\) in the
chosen coordinate, and expansion gives the tail. Equivalently,
if \(v=\sum_{j=1}^k2e_j3^{k-j}\), then
\[
  F_{M+k}=3^k\left(U_k-
     4\sum_{\substack{1\le j,l\le k\\j+l>k}}e_je_l3^{k-j-l}\right).
\]
Both \(F_M\) and \(B_M\) are required. No replacement of \(x\) by
\(2x\) or transfer of a companion recurrence occurs.

The key distinction from the binary reflected gate is that **zero
is impossible in (16)**. For the golden ratio and its complement
\(B_M,F_M\) are odd since \(Q_M\) is odd and \(P_M^2\equiv P_M\bmod2\).
Thus \(U_k\) stays odd. For the other two coordinates \(B_M\) is
even, and \(F_M\) is odd for odd \(P_M\), or \(2\bmod4\) for even
\(P_M\). This follows also for the complement from
\(-2Q_M^2+4P_MQ_M-P_M^2\). The recurrence gives
\(U_k\equiv3U_{k-1}\bmod4\) in these two cases.

Let \(\lambda_k\in\{1,2,3\}\) represent \(U_k\bmod4\).
Between occupied digits multiplication by 3 interchanges 1 and 3
and fixes 2. Hence \(\sum_{k=0}^{n-1}\lambda_k\ge2n-S(n)-1\).
By \(r_{k+j}\le S(k)+j\), the tail in (16) gives
\(-|B_M|\le U_k\le |B_M|+2S(k)+3\).
If \(U_k<0\), a string of \(J\) following zeros with
\(3^J>|B_M|\) would give \(U_{k+J}\le-3^J\), impossible.
Each negative cut is therefore within a fixed distance of a following
occupied digit. Through \(n\) this costs \(O_M(S(n)+1)\), allowing
the last \(J\) cuts even if the next digit lies beyond \(n\).

Write \(v_k=(U_k-\lambda_k)/4\). Its negative parts have total
\(O_M(S(n)+1)\) by the preceding bound. Summing (16) gives
\[
 2\sum_{k=0}^{n-1}U_k=4P(n)+2B_M S(n)+U_n-U_0,\qquad
 \sum_{k=0}^{n-1}(v_k)_+
      \le \tfrac12(P(n)-n)+O_M(S(n)+1).
\]
Since \((3\lambda_{k-1}-\lambda_k)/4\le2\), the recurrence implies
\[
 \begin{split}
 (r_k-2)_+&\le3(v_{k-1})_++(-v_k)_++|B_M|e_k/2,\\
 P(n)&\ge n-O_M(S(n)+1),\\
 A(n)&\le\tfrac32(P(n)-n)+O_M(S(n)+1).                              \tag{17}
 \end{split}
\]
This is the transferred inequality on the initialized square.

Take \(c=\sqrt{4/\pi}\). An eventual bound on the absolute count by
\(c\sqrt n+n^{1/4}/600+O(1)\) gives the same shifted bound with
\(O_M(1)\), since \(M\) is fixed. Apply (5), (17) with
\(D=(2X)^{1/4}/600+O_M(1)\), \(\mu=1\).
This gives (3) and
\(A(2X)\le(3c\,2^{3/4}/600+o(1))X^{3/4}\), impossible by
the second row of §2 since \(3(8/7)(27/16)<6\).
Thus under avoidance both stated outer-digit overshoots follow,
each on its own sequence. There is ample room for both counts.
This places no bound on the last 1.

### Why the positional excess does not count bin collisions

**Paper proof.** A repeated start for the positions in (16) supplies
equalities of **indices** \(i+j=k+l\). Equation (15) asks for an
equality of **values** \(I_i+I_j=I_k+I_l\). For example, the support
in \([\ell,C\ell]\) has only \(O_C(\ell)\) available index sums.
With \(s\) cuts, the ordered positional excess is at least
\(s^2-2(2\lfloor C\ell\rfloor-2\ell+1)\). The equivalent counting
argument for genuine integer bin sums has as many as \(6\cdot3^\ell\)
possible values. No term of (1) changes the number of possible values
of the old-square ceilings in (15).

There is also a genuine obstruction to identifying these two energies.
Take **all** cuts of \([\ell,4\ell]\) for either actual root.
Their index sums have large excess, but C1 §3 and C2 §3, using
**External input**, imply that eventually the ordered additive energy
of the bins is exactly \(2s^2-s\), the permutation count.
This statement also holds on every subset of those cuts. It gives
no lower density of post-2 positions. Section 7 exhibits the discrepancy
on genuine post-2 sets and on the initialized trials. In particular
the ternary transfer succeeds at the level of (16)–(17) while an
argument forcing a nonpermutation equality in (15) under avoidance
remains **Open**.

## 6. Moving primes in the matched tails

**Paper proof using External input.** Use Schlickewei's \(p\)-adic
Subspace Theorem in exactly the formulation recorded in C2 §2,
now at infinity and 2 for the binary calculation. The moving-prime
deduction below is a specialization of C2 §§2–4 with both quadratic
forms retained. It is ineffective. For either binary root \(z\)
of §4 and each fixed \(C_*>1\),
\[
 \max_{\substack{\ell\le p<p'\le C_*\ell\\ p,p'\in E}}
                 \log_2\gcd(D_p,D_{p'})=o(\ell).                  \tag{18}
\]
An empty maximum means zero. Thus distinct matched rows at such
predecessors have \(\gcd(W_p(q),W_{p'}(q'))=2^{o(\ell)}\).
The same estimate applies at distinct comparable passing ends \(R\)
for their own norms, since ends are themselves occupied.
For the ternary post-2 norms of **both** original roots the analogous
statement holds in radix 3, with \(F_i\) in place of \(D_p\).

Here are details of the transfer to check the signs, the two
limiting-ratio cases and possible dependencies of the radix powers.
Use radix \(r=2,3\), \(X\) for a floor, \(Y=r^i\), and
\[
      G=X^2+\beta XY+\gamma Y^2,\qquad L=2X+\beta Y,\qquad
      L^2-4G=\Delta Y^2.
\]
Take \((\beta,\gamma)=(-H,C)\) in binary and \((b,-c_0)\) in ternary.
Thus \(G=D\) or \(-F\) respectively. At retained cuts \(G\) is
prime to \(r\). If \(h=r^{j-i},\ w=X_j-hX_i\), transport is
\[
 G_j=h^2G_i+w(hL_i+w).
\]
With \(g=\gcd(G_i,G_j)\), \(g_0=g/\gcd(g,w)\), this gives
\[
       g_0\mid hL_i+w,\qquad g_0\mid\Delta Y_j^2-w^2 .              \tag{19}
\]
These divisibilities are elementary. In particular they are available
with \(G_i=W_p(q)\) at a matched predecessor.

For clarity, the following are the kernel and rank facts in the
frozen C2 proof as used here. Suppose \(g\ge r^{\epsilon\ell}\)
infinitely often, and extract limiting ratios of the cuts to \(\ell\).
Use one floor variable per distinct ratio, and if needed one small
coordinate \(V\in\mathbb Z[1/r]\) of numerator and denominator
\(r^{o(\ell)}\). At fixed total degree \(D_*=4m\) pass to an
infinite subsequence of minimum evaluation rank \(R_*\).
There is then no new rational relation on any infinite subsequence.
In its polynomial quotient use weights \(\theta_i=\lim i/\ell\)
on \(Y_i\), zero on \(V\) and on \(E_i=X_i-\xi Y_i\) at infinity,
where \(\xi=z\) or the ordinary ternary root. At \(r\) give \(X_i\)
weight zero. Monomial sizes are bounded by \(r^{\ell w+o(\ell)}\)
at infinity and \(r^{-\ell w+o(\ell)}\) at \(r\).

The high-weight spans before taking the quotient coincide after
scalar extension since both substitutions between \(E,X\) only
add higher terms. At any split into low and high spaces \(A,B\)
in \(E,Y,V\), the excess in the high pivot count of a descending
basis at \(r\) over an ascending basis at infinity is
\(\dim K-\dim(K\cap A)-\dim(K\cap B)\ge0\) for the evaluation
kernel \(K\). Any strict inequality saves a fixed exponential factor
in the two-place product, contrary to the Subspace Theorem and
minimum rank. Here powers of the radix clearing denominators cancel
between the two places and heights are \(r^{O_{D_*}(\ell)}\).
Thus the kernel is graded. Quadratic conjugation translates all
\(E_i\) by a common nonzero multiple of \(Y_i\). The translated
kernel is graded too, and the lowest part of each translated
homogeneous member gives inclusion, hence equality. Interpolating
the iterates and separating the distinct weight increases gives
invariance under every \(Y_i\partial_{E_i}\).
Applying the operators to a highest surviving floor monomial shows
that every coefficient in \(Y,V\) of a kernel polynomial in \(X\)
must vanish on the subsequence. This keeps relations among the
\(Y\)'s, including exact doubling.

For a rational subspace of codimension \(d\) in this quotient
spanned by integral polynomials sharing a prime-to-\(r\) divisor
\(\ge r^{\epsilon\ell-o(\ell)}\) after radix clearing, intersect
the two filtrations with that subspace. At most \(d\) grades counting
multiplicity are lost, each between 0 and \(D_* C_*\). Divide the
integral vector by the common divisor. With \(s=R_*-d\ge2\)
the resulting product is at most
\[
              r^{(dD_* C_*-s\epsilon)\ell+o(\ell)} .
\]
The bases are fixed, algebraic at infinity and rational at \(r\).
A negative exponent contradicts minimum rank by the same theorem.
No variable prime was added to the place set.

* For distinct ratios use multiples of \(G_i,G_j\) through degree
  \(4m\). If \(B(k)\) is the rank of radix monomials through degree
  \(k\), floor independence gives \(R_*\ge(m+1)^2 B(2m)\).
  Reducing both floor exponents to at most one by the monic
  quadratics gives \(d\le4B(4m)\le64B(2m)\).
  For the last inequality divide each radix exponent by \(m+1\)
  with remainder, giving at most sixteen translates.
* For equal ratios \(j-i=o(\ell)\) and \(0<w<h\) by the later
  nonzero digit. Take one floor and \(V=w/h\). Now
  \(g_0\ge r^{\epsilon\ell-o(\ell)}\). Use multiples of \(G_i,L_i+V\)
  by (19), clearing powers of \(h\). Modulo these generators
  \(X=-(\beta Y+V)/2\) and \(Y^2=V^2/\Delta\). Neither reduction
  increases degree. With \(B_V(k)\) the rank of powers through \(k\),
  \(R_*\ge(m+1)^2 B_V(2m)\) by gradedness in \(Y\) and floor
  independence, while \(d\le2B_V(4m)\). Pass to constant or pairwise
  distinct \(V\), so \(B_V(k)=1\) or \(k+1\).

Thus \(d/R_*=O(m^{-2})\) uniformly, and a sufficiently large fixed
\(m\) gives the strict saving. This proves (18) and the ternary
version. The signs of the transported square and the nonvanishing
quadratic discriminant are all that change in the rank argument.

**What this excludes.** The one-floor argument in C2 §2 also transfers.
If \(u_i=\{r^i\xi\}\) or \(1-u_i\) were exponentially small, replace
a weight-zero archimedean form by the corresponding nonzero class
\(-E_i\) or \(1+E_i\). This gives the same forbidden saving.
Consequently binary \(D_p=2^p\sqrt\Delta\,u_p+u_p^2=2^{p+o(p)}\),
and \(R-p=o(p)\). Distinct comparable passing predecessors therefore
cannot share equal matched norms at large scales. Shifting to distinct
passing rows at \(q\) adds only \(4^{q-p}=2^{o(p)}\) to each norm.
In contrast, every binary edge \(10\) gives \(D_{p+1}=4D_p\).
There are infinitely many such edges by irrationality, and their
gcd is exponentially large. One cannot treat multiple cuts from
the same run as distinct primitive labels.

Likewise binary bins \(\lfloor 2^\ell D_i/2^i\rfloor\) on
\([\ell,C_*\ell]\) eventually have no nonpermutation pair-sum
equalities. Indeed, under a purported infinite sequence of equalities,
group equal limiting ratios, use the least index in each group
and write \(u_i=2^{h_i}u_{\rm first}-w_i\) with \(h_i=o(\ell)\).
After division by \(2^\ell\) the total bin and quadratic error is
\(O(2^{-\ell})\). The weight-zero argument with the small integer
coefficients as auxiliary variables, as in C1 §3, forces the affine
identity in independent group phases. In particular each group's
two signed sums of powers of two must agree. Each occupied group
uses at least one term on each side. With two groups this gives
one term per side per group, and with one group the two-power
sum determines the unordered pair, including a doubled term.
This argument handles binary diagonals without assuming that the
coefficient 2 is a unit.

The lengths \(B_R(N)\) themselves are at most \(N\). For \(N\)
comparable to \(\ell\) a subexponential gcd bound on positive lengths
is automatic. The norm estimate controls large **factors**, with
no implication here from many long quiet intervals to such a factor.
In particular \(R-p=o(p)\) allows polynomially sublinear lengths.
A2 §6's predecessor bound then gives \(G(N)=o(N)\), still short
of (13). All claims in this section using separation depend on the
specified **External input**. None enters (1)–(17).

## 7. Exact replay and scope

**Finite certificate.** The [standalone verifier](../../scripts/phase63_w2_ex_quad_ternary_ac_astra.py)
uses standard-library integers and fractions. The self-audit rejects
21 forbidden syntax, import, constructor and exponent fixtures.
Three further probes require active exceptions for a failed comparison,
a bin collision and an empty intervening word. No floating or complex
arithmetic, true division, interpreter assertions or dynamic evaluation
are used. The script checks the rational margins in §2, the exponent
conversions, the frozen and strengthened gate budgets and the positive
residue cycles for \(1\le a\le64\). It checks the weighted rectangle
injection, transposition and deletion bounds on all 2,048 subsets of
\([1,11]\). There are 1,215 subsets with some \(k_h>2\) and 1,551
vertices deleted in total with the prescribed varying caps.

Both binary scans use the first 32,976 bits, including an 80-bit guard
beyond 32,896. Integer square roots give the complementary floors,
packed integer squares give both sets of ordered columns, and independent
updates of the old tail and polynomial numerator test the walls,
brackets and exact carry identity. Every eligible gap starting through
32,896 uses its true successor. The old square is split by accumulating
the columns independently of the carry and also by direct enumeration
for candidate predecessors through 256. The verifier checks every pair
of genuine zero cuts, not just passing ends. All 65 even cuts per split
per root from the Track A run record give energy qualification and
\(G_{\rm long}=G=1\), using actual clipping.

| Binary pair | Reflected ones | Ordinary ones | Eligible gaps | Candidate columns before (10) | Passing \((p,R,\text{start})\) | Selected columns |
|---|---:|---:|---:|---:|---|---:|
| \(2-\sqrt2,\sqrt2\) | 16,525 | 16,451 | 4,099 | 4,033 | \((1,4,1)\) | 0 |
| \(2-\varphi,\varphi\) | 16,465 | 16,511 | 4,163 | 2,001 | \((3,8,5)\) | 1 |

The first pass is the exceptional initial gap. The other is a
diagonal charge at 4 for column 5. These scans have no selected
overlap or pair of distinct passes per root. The shift and clearance
checks separately cover all 246 and 232 columns of multiplicity at
least three through 256, including genuine zeros with overlaps.
The common-predecessor obstruction occurs already at \(p=64,70\)
respectively. No literal all-cut shell conjecture is inferred.

Both genuine ternary scans go through 384 trits. The old-square
expansion, the unwrapped and residue bin identities and the middle
test give 124 and 147 middle digits respectively. The verifier
restarts (16) on each genuine outer stretch in both orientations
with the actual anchor coefficients. The longest tested stretches
are 10 and 11. It also replays C1's periodic graft through 256,
C1's sparse graft through 726 and C2's prescribed trial through 550.
All keep the genuine eight-trit prefix. The very first false floor
bracket is at 9 in each. The sparse trial passes both rounded tests
at \(m=42,148,360\), the C2 trial at \(156,181,207,231,256\).
The bracket fails at all three corresponding cuts \(m,m+1,2m\).
The formal carry identity and exclusion of zero survive on the trials.
The tail bound deduced from the true quadratic root is used only
on genuine runs.

For the next table use \(\ell=64,\ 64\le i\le256\).
The finite set \(V\) consists of all cuts immediately after a binary
1 of the reflected number or a ternary 2 of the stated word.
\(A_V\) is the positional excess in §1. Every row has a shift
with at least three starts, while **every tested bin set has exactly
\(|V|(|V|+1)/2\) distinct unordered sums**, including diagonals.
The gcd column uses the unwrapped norms, with both divisibilities
of (19) checked on every pair. Maxima include the attaining cuts.

| Word | Size of \(V\) | \(A_V\) | Largest gcd and cuts |
|---|---:|---:|---|
| Binary \(2-\sqrt2\) | 93 | 7,897 | \(2239,\ (100,226)\) |
| Binary \(2-\varphi\) | 105 | 10,298 | \(1901,\ (184,218)\) |
| Ternary \(\sqrt2\) | 73 | 4,619 | \(1282,\ (168,233)\) |
| Ternary \(\varphi\) | 60 | 2,897 | \(209,\ (227,250)\) |
| C1 periodic | 97 | 9,025 | \(1691,\ (110,254)\) |
| C1 sparse | 119 | 13,403 | \(1531,\ (68,88)\) |
| C2 trial | 88 | 6,998 | \(57182,\ (140,245)\) |

Binary bins use the actual \(D_i\). All five ternary words have
distinct unwrapped bin sums even on the full 193-cut set.
C2's trial additionally has distinct bin sums after reducing
\(F_i/Q_i\) modulo 8 before rounding. Its formal residue is a
projection. At every cut of the table's window the three grafts
have \(F_i>8Q_i\), so none is a genuine avoiding orbit of (14).
These are finite separations, not estimates of a limiting frequency
or an effective onset for (18).

~~~sh
python -I -B scripts/phase63_w2_ex_quad_ternary_ac_astra.py
python -I -B -O scripts/phase63_w2_ex_quad_ternary_ac_astra.py
~~~

Windows CPython 3.13.13 ran both commands directly. Hail ran the
identical source in both modes with python3 over SSH using an
inherited anonymous memory file. All four exits were 0 with
byte-identical raw stdout and empty stderr. The source was unchanged
across all four runs. Both deliverables use pure LF.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Verifier | 22,271 | `cbfad4af36d082f6d3452cfb226df7569938cd3617f1448a721071569312d94e` |
| Each stdout | 640 | `5348712a71347b2417066db1196dc740e2f7846ff10bd6e9d158eead603a464c` |
| Each stderr | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

## 8. Wave III formalization candidates

**Paper proof.** First formalize (1) and (2) for arbitrary finite
integer supports. The rectangle proof can clear the positive
denominators before comparing the two orientations. This gives a
finite theorem independent of limits, special constants and all
external arithmetic input. Next combine the first row of §2 with
the monic case of (6), the existing Abel bound and its uniform
deficit argument for the ordinary \(n^{1/4}/44\) result. The second
row and (16)–(17) give a separate target for initialized ternary
anchors. In particular the mod-4 exclusion of zero and the short
negative-carry bound need no Subspace Theorem. The signed gap
deduction (9) and the reduction (13) have the same independence
from external arithmetic input, with their hypotheses retained.
Equation (19) is elementary in either radix. The asymptotic gcd and
bin separation theorems of §6 separately require **External input**.
