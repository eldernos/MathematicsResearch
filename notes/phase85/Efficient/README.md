# Phase 85 A · Deterministic block selection for the odd logarithm series

**Theorem (Paper proof).** The algorithm in §§1–3 computes a single label
$\lambda(m)\in\mathbb N$ for each positive odd integer $m$. Put
$D_i=\lambda^{-1}(i)$ and

$$
a_m=\frac{2}{m3^m},\qquad W_i=\sum_{m\in D_i}a_m,\qquad
\ell=\sum_i W_i=\ln 2,\qquad F=\mathbb Q(\ell).
$$

The series identity follows from the difference of the logarithm series
at $\pm 1/3$. All classes are infinite. Each fixed class has count
$\Theta(X/(\log X)^{1/3})$ through real $X$, with a common upper bound
for all classes. The [independent cost review](../../../reviews/phase85/A-complexity.md)
accepts the bit bound in §4 for the zero-background algorithm.
It gives polynomial time in the **numerical slot index** $m$ from a cold
start and polynomial time in $n$ for absolute error $2^{-n}$ in a fixed $W_i$.

After fixing this partition, allow arbitrary positive integers $d,H$
and any sequence of columns $v_i\in[-H,H]^d\cap\mathbb Z^d$, including
noncomputable choices depending on the entire partition. Define

$$
X=\sum_i v_iW_i,\quad p=\ell v_0,\quad
V=\mathrm{span}_{\mathbb R}\{v_i-v_0:i\ge0\},\quad A=p+V.
$$

* **Ternary linear.** Every bounded nonconstant integer pattern $c$
  gives a base-three normal $\sum_i c_iW_i$. In particular any nonempty
  proper union works.
* **All bases.** Those very sums are normal in every integer base $b\ge2$.
* **Nonlinear.** The coordinates of $X-p$ in any basis of differences
  $v_i-v_0$ are algebraically independent over $F$. Every polynomial over
  $F$ nonconstant on $A$ gives an absolutely normal value at $X$.
* **Rational.** For $P,Q$ over $F$ with $Q|_A$ nonzero as a polynomial,
  $Q(X)\ne0$. If $(P/Q)|_A$ is nonconstant then $P(X)/Q(X)$ is absolutely normal.
* **Moduli and backgrounds.** The default center is zero. Section 6 gives
  effective separated-stratum moduli and the hypotheses for constructing
  a partition with additional prescribed translates. The partition can
  depend on their presentation.

This replaces the complete-shell search of [LS-39 §§1–3](../../phase84/Computable/README.md)
with sequential minimization of a sum of squares. The
[earlier suggestion](../../../reviews/phase84/A-independent.md#73-cost)
concerned exponential moments. Here the number of tests is small enough
to pay for every squared forecast. We slow the births and retain the
$2/r$ centered estimate from stage 32 **for the new family**. We use
the deterministic real-frequency argument of LS-39 §4, with its
hypotheses checked in §5. No result about the digits of the full logarithm
or the original all-thin target follows.

## 1. The finite family

Set $\lambda(1)=0$. For $r=1,2,\ldots$ take

$$
N=3^r,\quad K=\max(3,\lfloor\sqrt[3]r\rfloor),\quad
w=\lfloor K/3\rfloor,\quad q=\lfloor N/w\rfloor,\quad
s=N-qw,\quad E=3N-2s.
$$

Use integer roots throughout. In increasing order the $N$ slots
$N+2k$, $0\le k<N$, have $q$ complete blocks starting at
$m_j=N+2w(j-1)$, $1\le j\le q$. Each carries a permutation of
$0,\ldots,w-1$ in slot order. Give $E+2k$ label $k$ for $0\le k<s$.
Use the unique permutation whenever $w=1$, exactly $1\le r<216$.
Widths are nondecreasing and unbounded, $K/5\le w\le K/3$ by division
with remainder, and $K\le r/4$ from 12. Every $i\ge1$ first occurs in
the first block of stage $[3(i+1)]^3$, then in every complete block.

For $3^r\le X_0<3^{r+1}$, $r\ge0$, put $z=\lfloor r/2\rfloor$.
Counting even the unfinished shell in full and splitting at $z$ gives

$$
\#(D_i\cap[1,X_0])\le1+\sum_{j=1}^r(1+3^j/w_j)
\le1+r+\tfrac32\sqrt{X_0}+\frac{3X_0}{2w_{z+1}}.
$$

Below 1 the count is zero. For fixed $i$ the preceding complete shell
eventually contributes at least $\lfloor3^{r-1}/w_{r-1}\rfloor$,
and $3^{r-1}>X_0/9$. This proves both orders and uniform density zero.

For a base $b$ write $\alpha=\log_3 b>1/2$. Take integer starts $n\ge0$
with $N\le x=\alpha n<3N$, at most $4N+1$ and all below $6N$. Set

$$
B_n=2\lfloor(x-r)/2\rfloor,\quad \theta_n=x-r-B_n,\quad
l_n=B_n-2K,\quad u_n=B_n+K.
$$

Retain $l_n\ge N$ and $u_n<E$. Monotonicity gives an interval, possibly
empty. Each omission has $x<N+r+2K+2$ or $x\ge3N-2s-K$.
Counting integers at spacing $\alpha$ costs at most
$O_r=2(r+3K+2w+2)+2$ omissions in any prefix. Use
$3^N\le b^n<3^{3N}$ and the greatest even $B$ satisfying
$3^{r+B}\le b^n$, so equal powers are resolved exactly.
For each retained start, the $K$ odd slots in $(l_n,B_n]$ contain
a full block $J_n$. Round the slot index $(l_n+1-N)/2$ up to the next
multiple of $w$ allowing equality. At most $w-1$ slots are skipped and
$2w-1\le K$. Under $m=B_n-(2i+1)$ this block is an integer interval
$I_n\subset[0,K)$ of size $w$, read in reverse.

Test all $2\le b\le r$, $1\le |h|\le r$, $1\le d\le K$ and all
$w$ columns in $[-K,K]^d\cap\mathbb Z^d$, including constant arrays.
This covers every height at most $K$ and all earlier labels.
Take $m_r$ rational centers $y'$ including zero, by default $m_r=1$.
For each dimension take $r$ templates, first $x_1$, then the first
$r-1$ finite binary strings in length-lexicographic order starting
with the empty string. As in [LS-39 §2](../../phase84/Computable/README.md#2-a-finite-score-and-one-algorithm),
a natural $k$ has code $1^k0$, a signed $c$ uses the natural
$2c$ for $c\ge0$ and $-2c-1$ otherwise. A polynomial starts with its
term count followed for each term by a signed coefficient and $d+1$
natural exponents in $(z,x_1,\ldots,x_d)$. Parse two polynomials $P,Q$
and a natural $j$ consuming the string, replacing failures by zero.
With $a=2^{-j}$ use

$$
f(x)=P(\ell,x)g_a(Q(\ell,x)),\qquad
g_a(t)=
\begin{cases}
1/t & |t|\ge a,\\
(3v-3v^3+v^5)/a,\quad v=t/a & |t|<a.
\end{cases}
$$

At $v=\pm1$ the inner polynomial has jets $(\pm1,-1,\pm2)$,
so both branches agree through second order. Bounds on $g_a,g_a',g_a''$
are $7/a,17/a^2,38/a^3$, including at zero. Clearing rational and
coefficient denominators nonzero at $\ell$ puts any desired fraction
over $F$ in this syntax, locally exact for small enough $a$ wherever
its denominator is nonzero. The algorithm never tests identity over $F$.

Counting repeats, the number of tests is

$$
T_r=2r(r-1)m_r\,r\sum_{d=1}^{K}(2K+1)^{dw}
\le 2r^3m_r K(2K+1)^{Kw}.
$$

For $m_r\le r^{O(1)}$ its log is $O(r^{2/3}\log r)=o(\log N)$.
Every fixed template, dimension, height, base and frequency is present
eventually. A growing restriction can change at every shell.

## 2. Rounding and conditional forecasts

Use $e(t)=\exp(2\pi it)$ and $X_t=\sum_{m\le t} a_m v_{\lambda(m)}$
over odd slots. The true truncated observation is
$Z_n^*=e(hb^n(y'+f(X_{u_n})))$. Define its surrogate $Z_n$ as follows.

For derivative bounds on $[0,1]\times[-H,H]^d$, $H\ge1$, use triples
for value, sum of absolute first partials and sum of absolute second
partials. Add $|c|H^k(1,k,k(k-1))$ for each degree-$k$ term.
If $Q$ has triple $U$, use
$(7/a,17U_1/a^2,38U_1^2/a^3+17U_2/a^2)$ for its regularized inverse.
Multiply triples by the product rule, with entries
$U_0V_0,U_1V_0+U_0V_1,U_2V_0+2U_1V_1+U_0V_2$.
The last two entries $G,T$ bound gradient and Hessian norms, including
the $z$ derivatives. Use $(H,1,0)$ for the projection.

1. Let $D$ be the least power of two at least $4096r$. With $H=K$
   take the least integer $t\ge0$ such that
   $Dr3^{3N}(1+G)\le3^t$. Substitute the odd sum through $t$ for $\ell$
   in the template. The tail is at most $3^{-t}/(t+1)$ by summing over
   all integers above $t$, and all partial coordinates lie in the box.
   The turn changes by at most $1/D$, even across a seam.
2. Compute the rational turn exactly, using the outer branch at equality,
   then subtract its floor, including for negative turns. Approximate
   $\pi$ by $16\arctan(1/5)-4\arctan(1/239)$ (the tangent addition rule
   gives tangent one for the quarter angle in the first quadrant).
   Use the least positive common series length making the sum of the
   two weighted first omitted absolute terms at most $1/(2D)$.
   Multiply the reduced turn by twice this approximation and floor
   radians to a multiple of $1/D$.
3. The angle lies in $[0,7)$. Use the exponential Taylor polynomial
   at the imaginary angle of least degree $k\ge7$ with
   $7^{k+1}/(k+1)!\le1/D$. Floor each component to a multiple of $1/D$.

By unit Lipschitz continuity in radians and the integral Taylor remainder,
the error is at most $(8+1+1+1+2)/D=13/D$. In particular $|Z_n|\le2$.
No transcendental comparisons are needed.

Freeze all past shells. On the auxiliary uniform product of current
permutations let $\mathcal F_j$ disclose blocks 1 through $j$. Write
$s_n,t_n$ for the numbers of starts $m_i$ at most $l_n,u_n$ respectively.
A lower straddler stays fixed **in full**, including its slots above
$l_n$. An upper straddler is permuted in full if fresh, reading only
through $u_n$. The first and last blocks obey these same rules.
A first slot equal to a cut is visible there. No retained observation
reads the remainder. Put

$$
A_n=\mathbb E[Z_n\mid\mathcal F_{s_n}],\qquad Y_n=Z_n-A_n.
$$

Every average is exact on this finite law. A point mass on the eventual
choice would make every $Y_n$ zero. Define $A_n^*,Y_n^*$ analogously
for $Z_n^*$. Then $|Y_n-Y_n^*|\le26/D$ by averaging the same uniform
error. We do no further rounding.

For an observed node of length $j$, the forecast of $Y_n$ is

| Disclosure | Contribution |
|---|---|
| $j\le s_n$ | Zero, since averaging the lower-field identity $\mathbb E[Y_n\mid\mathcal F_{s_n}]=0$ over its refinements gives zero |
| $s_n<j<t_n$ | Mean of $Z_n$ completing blocks $j+1,\ldots,t_n$, minus $A_n$ |
| $j\ge t_n$ | $Z_n-A_n$ |

Indeed $Z_n$ is known at $t_n$, and $A_n$ is known from $s_n$ onward.
If $s_n=t_n$, the observation is already known at the lower field and
both endpoint rules give zero. This includes equal cuts and distinct
cuts disclosing the same blocks. The rules apply at the root and at
leaves even when a completion is empty.

To recompute $A_n$ use only the node's first $s_n$ blocks and enumerate
**anew** blocks $s_n+1,\ldots,t_n$, even if some have since been fixed.
The nonlinear intercept may use every earlier slot. It has no dependence
on any later block. Each completion has the same number of extensions
past $t_n$, which cancels from the mean. Since starts are $2w$ apart in
a half-open interval of length $3K$,

$$
t_n-s_n\le\lceil3K/(2w)\rceil\le8.
$$

Thus each nonzero case uses at most two joint averages of at most
$(w!)^8$ observations apiece. The zero case skips the entire hidden
past of that window. Factoring nonlinear observations into block means
here would be unjustified.

## 3. Selection and all prefixes

For a test with $L$ retained observations, take the distinct prefix
lengths $\lfloor kL/(32r)\rfloor$ for $0\le k\le32r$. These include
zero and $L$ even for $L=0$. Every prefix of raw starts selects an
initial segment of retained ones, also across discarded runs.
For a test-prefix pair $t$ let $S_t$ sum the corresponding $Y_n$.
There are $T'\le(32r+1)T_r$ pairs. Write

$$
M_{j,t}=\mathbb E[S_t\mid\mathcal F_j],\qquad
\Phi_j=\sum_t|M_{j,t}|^2.
$$

Sum the contributions in §2. A change at step $j$ requires
$s_n<j\le t_n$, equivalently $l_n<m_j\le u_n$. Hence

$$
m_j-K\le B_n<m_j+2K,\qquad
m_j-K+r\le\alpha n<m_j+2K+r+2.
$$

This gives at most $2(3K+2)+1\le8K$ starts **per test**, even with
repetitions of the even center, truncation to a prefix, or clipping
at a shell edge. At these steps the change is the difference of two
conditional means of $Z_n$, also at $j=s_n+1$ where the old mean
is $A_n$. Its modulus is at most 4. Thus
$|\Delta M_{j,t}|\le32K$.

The average of each child forecast over the $w!$ children equals the
parent forecast by grouping equal-size sets of leaves. Expanding the
squared complex norms, the conditional cross term has mean zero. Thus

$$
\mathbb E[\Phi_j\mid\mathcal F_{j-1}]
=\Phi_{j-1}+\sum_t\mathbb E[|\Delta M_{j,t}|^2\mid\mathcal F_{j-1}]
\le\Phi_{j-1}+1024T'K^2.
$$

There is no independence requirement between tests. Choose the child
with least rational potential, taking the lexicographically first
permutation in slot order on ties. Its score is at most this average.
Since $\Phi_0=0$ and $q\le5N/K$, the selected leaf satisfies
$\Phi_q\le5120T'NK$. Each grid sum equals its final forecast and
is bounded by $\sqrt{\Phi_q}$.

~~~text
label(m):
    reject unless m is positive and odd
    history = [0]                                      # slot 1
    for r = 1 through floor_log_3(m):
        compute N,K,w,q,s,E
        if w == 1: append N zeros to history and continue
        node = ()
        for j = 1 through q:
            best = infinity
            for p in lexicographic permutations of 0,...,w-1:
                trial = node followed by p
                score = 0
                for test in section 1:
                    for t in its distinct grid lengths:
                        M = 0
                        for n in its first t retained starts in increasing order:
                            M += forecast(n, test, trial, read_only(history))  # section 2
                        score += Re(M)^2 + Im(M)^2
                if score < best:
                    best = score
                    winner = p
            extend node by winner
        append flattened node and then 0,...,s-1 to history
    return history[(m-1)/2]                            # zero based
~~~

Every loop is finite. Using a trial never modifies its parent. The
algorithm for a shell does not inspect the requested slot or final
horizon, so induction gives identical histories on repeated queries.

For **every** retained prefix the preceding grid point is within
$\lceil L/(32r)\rceil$ starts. Using $|Y_n|\le4$ and §2, the true
centered sum divided by $N$ has modulus at most

$$
e_r=\sqrt{5120T'K/N}
+\frac{4}{N}\left\lceil\frac{5N}{32r}\right\rceil+\frac{130}{D}.
$$

This holds for every frozen past. For $m_r\le r+1$ and $r\ge216$,

$$
5120T'Kr^2\le 5120\cdot132\, r^9(2K+1)^{Kw}<N.
$$

Indeed $K\ge6$ gives $\log(2K+1)\le K/2$ (check 6 and derivatives),
so the last power contributes at most $K^3/6\le r/6$ to the natural
log. The remaining log is below $14+9\log r<r/2$ at 216 and thereafter
by differentiation. The grid term is therefore at most $1/r$.
Interpolation costs at most $5/(8r)+4/N$, where $N\ge64r$,
and $130/D\le130/(4096r)$. The total is below $2/r$.
For $32\le r<216$ every centered term vanishes by uniqueness of the
permutation. Thus LS-39's **onset and bound survive** for our tested
restrictions. A label or template absent at that stage receives no
early guarantee.

## 4. Bit account independent of the checker

**Paper proof.** Fix the zero
center. All bounds below are worst case. Use binary arithmetic with
schoolbook multiplication and long division. Write $P_r$ here for an
unspecified fixed polynomial in $r$ whose degree may increase between
bounds. In particular $P_r=N^{o(1)}$. No queried column sequence or
chosen mathematical test is an input to the algorithm.

| Work per stage | Upper bound or implementation |
|---|---|
| Schedule and tests | Integer powers, roots and counters. Stream the $T_r$ tests by mixed-radix counters with $P_r$ bits and work per increment. Strings have length $O(1+\log r)$, including all unary degree, term, coefficient and radius data. |
| Grid and blocks | At most $32r+1$ lengths per test, $q\le5N/K$ steps, $w!$ trials each. Enumerate permutations by ordered unused labels, using polynomial work in $r$ per permutation. |
| Starts | Scan $0\le n<6N$ twice per test and trial if desired, first counting $L$. Even a separate rescan for each grid length costs $O(N)$ starts per pair. Compare powers as in §1 using binary search for $B_n$. Exponents are $O(N)$, integers have $O(N\log(r+1))$ bits, and repeated squaring and search cost $P_r$ arithmetic operations per start. Compute $s_n,t_n$ by clipped integer division of cut offsets by $2w$. |
| Local work | At most $2(w!)^8$ phase evaluations per retained visit. At most $2q(w!)^9(32r+1)T_r(4N+1)$ phase evaluations altogether. Here $\log(w!)\le w\log w=O(r^{1/3}\log r)=o(\log N)$. There are $N^{2+o(1)}$ visits including local completions. |
| Precision | The derivative triple has bit length $P_r$ by the unary syntax, powers $K^{O(1+\log r)}$ and $a^{-1}\le2^{O(1+\log r)}$. Hence $t=3N+O(P_r)$ suffices for $\ell$, found by multiplying by 3 until the test passes. Both arctangent lengths and the Taylor degree are $O(1+\log D)$ by geometric decay (after degree 14 for the Taylor tail bound). Compute all rational bounds and comparisons exactly. |
| One observation | Rescan the stored labels and local permutations in order, never calling label recursively. Build the coordinate sums and the approximation to $\ell$ by successive additions. A product of slot denominators through $u$ has $O((u+1)^2)$ bits from $\sum_{m\le u}O(m+\log(m+1))$. Numerators obey the same bound plus $O(\log(K+1))$ from absolute sums. Use $u\le\max(3N,t)$ here. |
| Function and phase | Compute each monomial by repeated multiplication, then add the terms. Even unreduced, these products, the denominator comparison with $a$, the fixed-degree inner polynomial or outer reciprocal, and multiplication by $hb^n$ have $O(N^2 P_r)$ bits. Reduce by floor division before angle evaluation. The arctangent sums and the Taylor denominator $k!D^k$ have $P_r$ bits. No unbounded accuracy search occurs near a pole or a grid boundary. |
| Scores | Each mean denominator divides $D(w!)^8$. Accumulate real and imaginary sums in these units, then square with common denominator $D^2(w!)^{16}$. Numerators use $O(1+\log N+\log D+\log(w!)+\log(T'+1))$ bits by the magnitude bounds. A sum never multiplies successive unrelated denominators. |

For clarity on the model, the observation row uses at most $O(NP_r)$
integer operations on $O(N^2P_r)$ bits, generating consecutive powers
by multiplication. At this operand size each operation costs at most
$O(N^4P_r^2)$ bit operations. The square is still polynomial in $r$.
Sequential work tapes suffice with a bounded number of long integer
buffers per coordinate or term, $P_r$ such buffers in all. Even scanning
the label tape afresh for each slot fits this allowance. Rewind the
tapes for each completion. Generating a trial, skipping a zero forecast,
computing cuts and comparing scores all fit within the same per-visit
allowance. Parsing and initialization fit even when a test has no starts.
This gives a loose **$N^{7+o(1)}$ bit-time upper bound** and
$O(N^2P_r)$ bits of workspace, streaming tests, prefixes and completions.
Earlier labels take only $O(N\log(r+1))$ bits. No table of all nodes,
or of all tests, is required.

For $R=\lfloor\log_3 m\rfloor$, sum through $R$. For each $\epsilon>0$
the tail is bounded by a geometric sum of $(3^r)^{7+\epsilon}$ and
the finite initial cost is constant. Thus cold time is at most
$m^{7+o(1)}$ and space $m^{2+o(1)}$. This may be exponential in input
length. It says little about feasibility at $m=3^{216}$.

**Real approximation.** For $n\ge1$ build history once through the shell
containing the largest odd slot at most $n+2$. Sum just the requested
slots through $n+2$ and floor to $n+1$ fractional bits. The tail is at
most $3^{-(n+2)}/(n+3)<2^{-n-1}$. This gives error below $2^{-n}$ in
$n^{7+o(1)}$ bit time and $n^{2+o(1)}$ workspace for fixed $i$, including
the rational sum and division. For input $i$ read its binary length and
compare once with the maximum active label, returning zero if larger.
This costs an additional $O(1+\log(i+1))$ with a canonical binary input.
No exact digit decision near a base boundary is assumed.

**Width tradeoff (separate algorithm).** Let $L_r$ be the bit length
of $r$ and use $K_r=\max(3,\max_{1\le j\le r}\lfloor j/L_j^2\rfloor)$,
still $w=\lfloor K/3\rfloor$, capping both dimension and height by
$L_r$ instead of $K$ (including in the precision rule). Splitting at
$\sqrt r$ gives $K=\Theta(r/L_r^2)$, nondecreasing and eventually
$\le r/4$. The same count argument now gives order
$X_0(\log\log X_0)^2/\log X_0$, uniformly above and for fixed classes
below. Birth is by the first $K_r\ge3(i+1)$ for $i>0$.
The restriction log is $O(L_r w\log(2L_r+1))=o(r)$, and
$\log(w!)=O(r/L_r)=o(r)$. The schedule scan uses $P_r$ work, the
eight-block bound and $32K$ changes still apply, and every arithmetic
size in the table remains within its bound since $K,L_r=O(r)$.
Thus time and space exponents persist. The displayed $e_r$ tends to
zero and §§5–6 apply eventually with the new caps and births. We do
not transfer the stage-32 calculation to this variant.

## 5. Restoring the true means

Fix positive integers $d,H$, an integer base $b\ge2$, a nonzero integer
frequency $h$, a template and two labels
$u,v$ with rational separation $\eta>0$ satisfying

$$
|\nabla f(X)\cdot(v_u-v_v)|\ge\eta.
$$

Use the §2 derivative bounds at this fixed $H$, and write $B=Hd$.
Take a shell testing these fixed data with $w>\max(u,v)$. All estimates
here are for the **true** phase. For a retained $n$ let
$R=X_{N-1}$, $L=X_{l_n}$, $D_n=X_{u_n}-L$ and $g=\nabla f(R)$.
The box contains the whole segments. By the scalar tail bound,

$$
\|L-R\|+\|D_n\|,\ \|X-R\|\le3B3^{-N}/N,\qquad
b^n\|D_n\|\le9B9^K,\qquad
b^n|f(X)-f(X_{u_n})|\le9GB3^{-K}.
$$

Indeed $3^{x-l_n}=N3^{\theta_n}9^K$ and
$3^{x-u_n}=N3^{\theta_n-K}$, and the denominators $l_n+1,u_n+1$
exceed $N$. Integrating the gradient along $L+tD_n$ gives

$$
b^n|f(X_{u_n})-f(L)-g\cdot D_n|
\le27TB^2 3^{-N}9^K/N.
$$

This works on every lower-field completion, with the **exact** intercept
$f(L)$. Substituting $f(R)$ could amplify a shell-start tail by $b^n$.
The common slope has pair gap at least $\eta/2$ as soon as
$6TB^2 3^{-N}/N\le\eta/2$, by the bound on $\|X-R\|$.
This comparison is made along the selected trajectory. No averaging law
is conditioned on the separation.

After this linearization, the known terms (including the rest of a
lower straddler) give a phase of modulus one. Independent fresh blocks
factor, with even a partial upper factor bounded by one. Keep $J_n$.
Choose a mode $c$ of the $w$ columns of multiplicity
$f_0\ge w/(2H+1)^d$ and a witness $i\in\{u,v\}$ with
$|g\cdot(v_i-c)|\ge\eta/4$ by the triangle inequality. These choices
are common to the shell. Set

$$
\xi=h g\cdot(v_i-c),\quad \delta=|h|\eta/4,\quad
D_*=\max(1,2|h|BG),\qquad
M_n(\xi)=\frac1w\sum_{m\in J_n} e(\xi b^n a_m).
$$

Then $\delta\le|\xi|\le D_*$. Expose all positions except the witness
and the mode copies. The remaining $k=f_0+1$ slots form a uniform
$k$-subset and the witness is uniform within it. Filling them with the
mode first leaves, up to a unit factor, the subset average of the
summands in $M_n$. By Cauchy–Schwarz the squared modulus after averaging
back is bounded by the second moment

$$
|M_n|^2+\frac{w-k}{k(w-1)}(1-|M_n|^2),
$$

since inclusion probabilities for one and two distinct slots are
$k/w$ and $k(k-1)/(w(w-1))$. Thus the modulus costs at most
$|M_n|+(2H+1)^{d/2}/\sqrt w$, including $k=w$.

### Real-frequency mesh at the new width

We use [LS-39 §4, Moving blocks](../../phase84/Computable/README.md#moving-blocks).
Here is the quantitative check. Write

$$
C=9+2/\delta,\quad U=2(18+36C+(b+4)(3000D_*+10)),\quad
C_M=1080D_*+100+15\sqrt{5U}.
$$

For $r\ge12$, $9^K\le\sqrt N$, $r+2K+2\le2r$ and $r^2\le\sqrt N$
(check 12 and successive ratios). On $I_n$ replacing $1/m$ by $1/x$
gives turns $6\xi9^i t_n'$ where $t_n'=3^{\theta_n}/(x/N)$.
The block-average error is at most
$108\pi D_*(r+2K+2)9^K/(8wN)$ by summing the geometric progression
and using $m,x\ge N$. Summing over at most $5N$ starts and dividing by
$N$ costs at most $1080D_*K^{-1/8}$ by the three inequalities above.

For a fixed integer interval $I\subset[0,K)$ write
$P_I(z)=\sum_{i\in I}e(6\cdot9^i z)$. Orthogonality gives integral
$|I|$ for $|P_I|^2$ over a period, and $|P_I'|\le6\cdot9^K$.
Thus $\int |P_I(\xi t)|^2\,dt\le CK$ on each subinterval of
$[1/3,9]$ by covering full and two partial periods, also for $\xi<0$.

Bin the fractional parts of $j\alpha/2$ for $0\le j\le Q_0=\lfloor\sqrt N\rfloor$
in $Q_0$ equal bins. Two in the same bin give $1\le q'\le Q_0$ and
integer $a'$ with $|q'\alpha-2a'|\le2/Q_0$. On $n=z+q'k$, $0\le z<q'$,
the mesh of $v'=x/N$ has step $\Delta=\alpha q'/N$. Put
$A'=(\alpha-2a'/q')N/\alpha$, $c'=2a'z/q'-r$. Then
$\Delta(1+|A'|)\le(b+4)/\sqrt N$ and

$$
\mathcal T(v')=3^{(c'+A'v')\bmod 2}/v'
$$

equals $t_n'$ on the mesh, reducing to $[0,2)$. On $[1,3]$ there are
at most $|A'|+2$ resets, none for zero slope. Between resets the log
derivative is $\psi=A'\ln3-1/v'$ with $\psi'\ge1/9$.
For $|A'|\ge2$, $|\psi|\ge|A'|/2$, so substitution on each piece
bounds the integral of $\mathcal G=|P_I(\xi\mathcal T)|^2$ by
$6CK/|A'|$, totaling at most $15CK$. Otherwise the region
$|\psi|<K^{-1/2}$ costs at most $18K^{3/2}$ by length times height.
The remaining at most ten pieces have $|\mathcal T'|\ge K^{-1/2}/3$,
costing at most $30CK^{3/2}$.

Smooth variation is at most $3000D_*K9^K(1+|A'|)$ by the derivative
bound and $|\mathcal T'|\le18(1+|A'|)$. Charge $2K^2$ per reset.
The error for $\Delta\sum\mathcal G$ is at most $\Delta$ times total
variation plus $3\Delta K^2$ by integrating oscillations on successive
mesh intervals and paying for both end gaps and the last sample
(an empty mesh has length at most $\Delta$ to cover).
Thus the error is at most $(b+4)(3000D_*+10)K$.
Summing over residues using $q'/\Delta=N/\alpha\le2N$ gives

$$
\sum_{N\le\alpha n<3N}|P_I(\xi t_n')|^2\le NU K^{3/2}.
$$

Round both endpoints of each $I_n$ down to the grid
$\lfloor jK/J\rfloor$, $0\le j\le J=\lceil K^{1/8}\rceil$.
At most $2\lceil K/J\rceil$ terms change even on collapse, costing
at most $100K^{-1/8}$ in the normalized sum since $w\ge K/5$.
Bound the squared maximum over rounded intervals by summing the
squares for at most $(J+1)^2$ intervals. Cauchy–Schwarz over starts
costs $\sqrt{5U}(J+1)K^{3/4}/w\le15\sqrt{5U}K^{-1/8}$.
We obtain $\sum_{\rm retained}|M_n(\xi)|/N\le C_M K^{-1/8}$.
The frequency can depend on the shell and chosen columns but is fixed
inside this sum. No stronger budget $D_*9^K\le\sqrt N$ was used.

## 6. Full prefixes, translations and moduli

For a center $y'$ within $3^{-4N}$ of $y$ (in particular zero for zero),
the sum of $e(hb^n(y+f(X)))$ on **any** prefix of the actual shell
divided by $N$ has modulus at most

$$
E_r=e_r+O_r/N+C_M K^{-1/8}+5(2H+1)^{d/2}/\sqrt w
+40|h|\left(3^{-N}+9GB3^{-K}+27TB^2 3^{-N}9^K/N\right).
$$

Indeed pay one per omitted start, and on retained starts transfer to
the true truncated phases, split off their true centered sum, then
linearize their true means and use §5. Here $b^n<3^{3N}$, $2\pi<8$
and there are at most $5N$ starts. All restrictions of the actual
columns are in the family once the fixed caps are large enough,
even for patterns chosen after the partition. Only the fixed
separation and the eventual coverage are used.

For zero or a fixed entry of the list below take a rational Fourier
target $0<\gamma\le1$. Begin at a stage at least 32, $b$, $|h|$,
the one-based template and list indices, $\max(d,H)^3$ and
$[3(1+\max(u,v))]^3$. Increase until the slope-gap test in §5 holds
and the displayed bound with $e_r$ replaced by $2/r$, $O_r/N$ by
$10r/N$ and $9^K/N$ by 1 is strictly below $\gamma/(3b)$.
These majorants decrease weakly to zero. Use exact algebraic
comparisons or rational upper bounds with total excess below
$\gamma/(12b)$. Denote the resulting stage by $r_0$.
At most $2\cdot3^{r_0}$ earlier starts include $n=0$.
The sum of scales from then through the last partial shell for $n<M$
is at most $3\alpha M/2$. Since $\alpha<b$, every
$M\ge\lceil4\cdot3^{r_0}/\gamma\rceil$ gives Fourier average of
modulus at most $\gamma$. This proves the regular-point conclusion
for every nonzero integer frequency and every integer base at least two.
The final implication to overlapping words agrees with the
**Kernel-verified** [normal_of_fourier](../../../NormalityChecker/Correlations.lean#L113).
The selection theorem here is a paper proof.

Explicitly, for rational $0<\epsilon<1$ put $\tau=\epsilon/8$,
$L=\lceil(4/(\epsilon\tau))^2\rceil$, $\gamma=\epsilon/(8L)$.
Take the maximum cutoff for $1\le|h|<L$. Sandwich any half-open arc by
ramps of width $\tau$ using distance to the arc and its complement.
Their integrals differ from the arc length by at most $2\tau$.
Convolve with $L^{-1}|\sum_{j=0}^{L-1}e(jt)|^2$, a nonnegative kernel
of integral one and degree $L-1$. Its circular second moment is at
most $1/(4L)$ by the geometric sum and $|\sin\pi t|\ge2|t|$ on
$[-1/2,1/2]$. The uniform smoothing error is at most
$1/(2\tau\sqrt L)$ by Cauchy–Schwarz, and coefficients have modulus
at most one. Discrepancy is at most
$2\tau+1/(2\tau\sqrt L)+2L\gamma<\epsilon$, including every word
cylinder with $M$ overlapping starts.

In particular use $d=1$, the projection and any disagreeing pair of
integer entries with $\eta=1$ for the ternary and all-base linear results.
There is no uniform onset over all patterns even of height one. At any
fixed horizon a singleton can be born so late that all those shifts
lie in the first digit interval. For computable columns of supplied
height under the rational promises of §7, one can search by dovetailing
strict interval witnesses for a valid cutoff and derivative gap using
the series tails. Arbitrary adaptive columns need supply no effective data.

**Other backgrounds.** Given a uniformly computable list in advance,
take zero and rational $3^{-4N}$ approximations to the first $r$ entries.
This is a computable construction for that presentation. If producing
these approximations takes polynomial bit time in $N$, so does selection,
charging their bit sizes in the table. Without such an assumption no
polynomial cost is deduced for the input procedures. More generally
effective finite rational covers of a prescribed set at that radius,
including zero, suffice when $T'K/N\to0$ by the displayed grid estimate.
For example $m_r\le N^{1-\rho}$ eventually with fixed $\rho>0$ suffices.
A certified tail bound gives a modulus by allocating half the shell
budget to $e_r$. Polynomial production time for these covers again
gives polynomial total time, with possibly different exponents.
The square potential pays for the **number** of centers. The larger
logarithmic entropy range of [LS-39 §3](../../phase84/Computable/README.md#3-every-frozen-history-and-the-entropy-budget)
retains that paper's exhaustive fallback. No efficient claim for all
those covers is made here. A computable translate chosen afterwards
can defeat the conclusion by negating $W_0$.

## 7. Descent on the selected partition

Absolute convergence and closedness of $V$ give $X-p\in V$. In rank
zero the independence assertion is empty and every restriction constant.
Otherwise put basis differences into a matrix $U$ and choose a rational
left inverse $B_0$ by an invertible row minor. Write
$X=p+U t$, $t=B_0(X-p)$. If any nonzero polynomial over $F$ vanished
at $t$, choose one $R$ of least total degree. It has positive degree,
and in characteristic zero some partial is a nonzero polynomial of
smaller degree, hence nonzero at $t$. The lift $R(B_0(x-p))$ over $F$
has this derivative at $X$ along the corresponding column difference.
A template agrees locally with that polynomial by §1. Use a smaller
positive rational gap in §6 at zero background, $b=2,h=1$. The phase
would be constantly one, a contradiction. This proves independence
in the chosen basis, with no change of partition.

If $Q|_A$ is nonzero, $Q(p+Ut)$ is nonzero at the selected coordinates
by independence. A nonconstant rational restriction has a partial with
nonzero numerator. Indeed, over the field of the other variables a
reduced nonzero fraction $a/b$ with zero derivative satisfies
$a'b=ab'$, so each polynomial divides its derivative. Both must be
constant in that variable by degree and characteristic zero. Eliminating
variables successively proves the assertion. The nonzero numerator of
a partial survives evaluation by independence. After clearing coefficient
denominators choose a dyadic cutoff strictly below the absolute
denominator at $X$. The resulting template agrees with the fraction
on a neighborhood, giving the required directional gap and hence §6,
also for polynomials. Zero was always among the centers for descent.

For complementary indicators the product on $x_1+x_2=\ell$ is nonconstant,
the sum is constant and $x_1+x_2-\ell$ is an invalid denominator.
Repeated coordinates similarly kill their difference. A field containing
all computable reals would allow the failed test $x-W_0$ on the singleton.
For a positive control, number binary strings $\sigma$ by
$2^{|\sigma|}-1+\mathrm{int}_2(\sigma)$, starting with the empty string.
Take sums over prefix labels of infinite paths. Any finite set of distinct
paths separates at a depth with a spare string, so its columns contain
all unit vectors and zero. Thus the path sums are algebraically
independent over $F$ in every finite distinct tuple. The all-zero path
selects $\lambda(m)+1$ a power of two and has the same approximation
bound as §4, giving an explicit absolutely normal transcendental real.

**Mixed series (Conditional).** The finite forecast and quadratic
identity extend to a fixed finite union of test families on these same
permutations, provided each has bounded local disclosure length,
$O(K)$ changes per block and $O(N)$ starts per test. With
$N^{o(1)}$ tests, polynomial-size, polynomial-time phase routines of
the same accuracy and the same width, the resulting centered errors
vanish in polynomial time. This only controls centered terms. A mixed
character involving other weights still needs a truncation and mean
bound on the common filtration. No joint conclusion for different
series is inferred here.

## 8. Finite certificate and limits

[Checker](checker.py) · [inputs](inputs.json) · [expected output](expected_output.txt)

* **Actual local observation.** At $r=216$, $K=6,w=2$, take the first
  retained ternary start $n=N+229$ with $h=1$ and singleton label 1.
  All earlier shells lack that label. The first block is identity
  because $s_n\ge1$ on every retained test, so all first-step forecasts
  vanish. The cuts are $N+1,N+19$. The next four permutations give
  16 local completions. For each contributing slot compute
  $2\cdot3^{n-m}/m$ directly, with no huge common power. At the
  completion swapping all four fresh blocks the printed squared surrogate
  centered norm is $8220992501565/8796093022208$. Keeping all four
  at identity gives $8220994596845/8796093022208$. The checker verifies
  both values. For all 16 completions the true centered norm exceeds
  $1/10$, allowing $10/D$ for the two rational-turn errors (five
  units each since no $\ell$ substitution is needed). This checks one
  node, without predicting which completion later greedy steps select.
  The checker also verifies the integer grid budget at this stage.
* **Artificial miniatures.** Use ternary cuts with $r=2,K=3$ on
  $(N,w)=(9,2),(11,3)$. Both widths, both frozen biased pasts, reduced
  families and coarse grids are artificial, as is the second shell
  size. The deterministic remainders have lengths 1 and 2. Use columns
  equal to the labels for a linear phase and a negative-frequency
  $x^2g_1(2x-1)$ phase, plus a constant restriction. Append a separate
  prefix of three synthetic linear observations with cut pairs
  $(N-1,N),(N,N),(N,N+1)$ to test the empty lower field and coincident
  disclosure. The ordinary cuts include a lower straddler in the first
  block and an upper straddler in the last.
* Count disclosed blocks again by assigning each slot through the cut
  to its block. Compare with the block-start count and bound the number
  of fresh blocks by $\lceil 3K/(2w)\rceil$. When the window length
  guarantees a full fresh block, check that the first one fits.
  Enumerate all leaves and group by disclosed blocks for an independent
  centered sum. At **every** node compare every local forecast with that
  exhaustive average. Check the tower law, conditional quadratic identity
  and step bound, greedy minimum against exhaustive child scores, final
  bound and every off-grid gap. Point-mass centering gives zero on every
  leaf, whereas the exhaustive maximum is positive in both examples.
  In the three-label example the greedy indices are $(2,2,2)$ in
  zero-based lexicographic order, while a point mass would always take
  index 0. The positive maximum squared interpolation losses are in the
  output.
* The miniature runs visit 15 and 43 internal nodes and make 3,466 and
  136,518 local phase calls respectively, excluding the exhaustive
  baseline. For $C=(w!)^q$ leaves and $J$ observations the checker stores
  $O(CJ)$ pairs plus the prefix vectors at fewer than $2C$ nodes, with
  $O(Cq)$ permutation references. Forecast components in units of
  $1/(CD)$ have magnitude at most $4JCD$ in those units. The independent
  exhaustive sums before division cost at most another factor $C$.
  The checker uses transient leaf lists
  of length at most $C$ and streams the local products. This exhaustive
  cross-check is separate from the streaming algorithm of §4.

Hail, Python 3.14.4, in a private directory created with
`mktemp -d /tmp/p85_A.XXXXXX` and removed on exit. Both modes exited
zero and matched the expected 685 LF bytes, SHA-256
`2adabc107887a94813c20623a19c0f18194f635233e6d65217c12783198e890f`.

~~~sh
python3 -I -B checker.py >plain & a=$!
python3 -I -B -O checker.py >opt & b=$!
wait "$a" && wait "$b" && cmp plain opt && cmp plain expected_output.txt
sha256sum plain opt
~~~

These computations establish finite facts only. The
[proof review](../../../reviews/phase85/A-review.md) identified the
completion labelling error corrected above. The separate
[complexity review](../../../reviews/phase85/A-complexity.md) checked §4.
An open algorithmic question is whether one can recover the LS-39
width of order $r$ at polynomial cost. Direct enumeration of even one
such block has $\log(w!)=\Theta(r\log r)$, beyond this time argument.
This is a limitation of that enumeration. No general lower bound,
practical digit evaluator or Lean verification of this selection is claimed.
Cross-model review is not independent human peer review.

Prepared with AI assistance from base
`dcde1c9b03b48c7392775475128fd01a527c7ad1`.
