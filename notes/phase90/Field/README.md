# One partition giving effective exponent two throughout a normal field

**Theorem (Paper proof).** There is a single computable partition of the positive odd integers into infinite classes indexed by $i\ge0$. Write

$$
a_m=\frac{2}{m3^m},\qquad W_i=\sum_{\lambda(m)=i}a_m,\qquad
\ell=\sum_i W_i=\ln 2,\qquad F=\mathbb Q(\ell).
$$

The series identity follows by subtracting the logarithm series at $1/3$ and $-1/3$. The algorithm takes just the slot index. On its **same output** the following hold.

1. For every finite tuple of distinct labels $i_1,\ldots,i_d$ and every nonzero integer polynomial $P$ in $d$ variables, $P(W_{i_1},\ldots,W_{i_d})\ne0$. In fact this holds over $F$.
2. For every such tuple and every nonconstant $R=P/Q\in\mathbb Q(x_1,\ldots,x_d)$ with $Q\ne0$ as a polynomial, $R(W)$ is defined, absolutely normal and of irrationality exponent exactly two. From the pair, labels and any rational $\varepsilon>0$, [§5](#5-effective-onset) computes an integer $q_0$ such that
   $|R(W)-p/q|>q^{-2-\varepsilon}$ for **all** integers $q\ge q_0$ and $p\in\mathbb Z$, including unreduced fractions.
3. In the computably presented countable field $E=\mathbb Q(W_0,W_1,\ldots)$ this covers every irrational member. In each integer base $b\ge2$ a finite tuple of defined rational functions over $\mathbb Q$ is jointly normal exactly when no nonzero integer combination is a constant function after identifying labels. The test is independent of the base.
4. The larger [post-selection law](#3-descent-and-the-field) survives for arbitrary bounded integer columns, including rational images over $F$ on their affine spans. The exponent assertion concerns $E$. Neither the exponent nor normality of the full sum is a conclusion.

[Local guard](guard.py) · [Exact verifier](verify.py) · [Expected output](expected.txt)

## Which partition?

| Construction | Object and conclusions on its own history | Scope of approximation claim |
|---|---|---|
| [Phase 85 LS-44](../../phase85/Efficient/README.md) | Cube-root widths, least quadratic forecast score. Post-selected bounded patterns, relative independence and rational-image normality over $F$. | Polynomial bit cost in numerical slot. No general exponent conclusion there. |
| [Phase 85 symbolic field](../../phase85/Field/README.md) | Starts with exhaustive LS-39. §7.4 separately transfers to LS-44. Formal field, decision and tuple criteria, with an open constant branch for $F\setminus\mathbb Q$. | Fixed-expression approximation and digits in the indicated cases. No additional selection. |
| [Phase 88 LS-76](../../phase88/Measures/README.md) | Early width three at slot 9, finite signed-row reservations, full zero-background pattern law. | Effective exponent two for nonconstant finite rational affine forms. |
| [Phase 89 LS-80](../../phase89/Guarded/README.md) | Initial permutation 210 at slot 9. Guards rational functions of **one** class-zero value, with joint normal powers. | Effective exponent two for every nonconstant rational function over $\mathbb Q$ of that value. |
| [Phase 89 LS-81](../../phase89/Guarded/Fixed.md) | Examines **unchanged LS-44** class zero at height $H$. No reservations. | At most one exceptional reduced candidate with $O(\log(2H))$ slots. Excluding it uniformly remains open. |
| [Phase 89 LS-78/79](../../phase89/Joint/README.md) | Kernel-verified jointLabels, all finite power lists of one sum, transcendence and rational polynomial laws. | No efficient time or rational avoidance conclusion in those statements. |
| Here | Width three at slot **3**, then a new history with partial-derivative guards on arbitrary finite label sets. Post-selection law and joint criterion on this history. | Effective exponent two for every irrational member of $E$. Paper proof. |

The first four labels here are $0,2,0,1$ by [§7](#7-finite-certificate). LS-39, LS-44, LS-76 and LS-80 assign slot 3 to zero. The term there exceeds the entire subsequent tail, so even their class-zero **values** differ from ours. No identification with the Lean selector is used.

For context, [GF-94](../../phase30/arithmetic-applications.md#f5-computable-selection-at-continued-fraction-cap-two) and [GF-101](../../phase31/cap-two-fields.md) give continued-fraction digits at most two for the chosen generators. The latter gives a computable real closed tower with absolute normality for transcendental elements. This gives algebraic closure properties beyond the purely rational field studied here. The generator cap by itself gives no such bound for arbitrary nonlinear images. The [Phase 83 comparison](../../phase83/Priority/README.md) records Kuba's §6 Corollary 2 on an uncountable normal field and nonunital rational algebra. Even at the ambient existence level, avoiding exceptional null sets can target both properties together (the exponent upper exceptions are null by summing $O(q)$ intervals of length $2q^{-2-\varepsilon}$ per denominator on bounded sets and taking countably many $\varepsilon$). Our question is effective selection inside this one series. Merely having a computable presentation imposes neither property, as shown for example by the rationals extended by a computable Liouville number with digits 1 at factorial places and 0 elsewhere in base ten. Truncation before the next factorial gives arbitrarily high approximation powers, and the unbounded zero runs and infinitely many ones exclude eventual periodicity. These comparisons use the linked project records and make no priority claim.

## 1. Histories and the ordinary choice

Give slot 1 label 0. Shell $r\ge1$ consists of the $N=3^r$ odd slots from $N$ through $3N-2$. For $r=1$ use one width-three block. For $2\le r<216$ use width one. For $r\ge216$ set

$$
K=\lfloor r^{1/3}\rfloor,\qquad w=\lfloor K/3\rfloor,\qquad
B=\lfloor N/w\rfloor,\qquad E_r=3N-2(N-Bw).
$$

Each of the $B$ complete blocks at $m=N+2wj$ ($0\le j<B$) carries a permutation of $0,\ldots,w-1$. Give the remaining slots labels $0,\ldots,N-Bw-1$ in order. Labels 1 and 2 are born in shell 1, disappear, then occur in every full block from shells 216 and 729 respectively. Each $i\ge3$ is born in the first block of shell $[3(i+1)]^3$. Thus all classes are infinite. Each fixed class has order $X/(\log X)^{1/3}$ occurrences through $X$ by counting the preceding full shell below and summing above as in [LS-44 §1](../../phase85/Efficient/README.md#1-the-finite-family).

The ordinary choice is the lexicographically first minimum of the **zero-background LS-44 score** on the actual past. In shell 1 the base range is empty, so this is 012. Width one has a unique choice. In later shells use [LS-44 §§1–3](../../phase85/Efficient/README.md) exactly, with $\max(3,w)$ columns to include the old labels. Only the first $w$ labels are permuted now. This specifies the template codes, rational phase rounding, grid, score and ties, with details below. The particular selector uses the single initial offer and the sparse offers of §4. At a failure or absence of an offer take the ordinary choice. Always append the **actual** permutation, including on a successful offer. There is no resampling of the stored history.

First allow **any** first permutation and **any** replacement of at most $r$ complete choices per shell $r\ge216$. We prove normality and independence for every such history. This step uses no pole tests, successful offers, or estimates of their number from below.

## 2. Energy and restoration on every allowed history

Write $e(t)=\exp(2\pi it)$. At each late shell test $2\le b\le r$, $1\le |h|\le r$, $1\le d\le K$, every array of $\max(3,w)$ integer columns in $[-K,K]^d$ and the $r$ LS-44 templates per dimension (projection, then binary strings in length-lexicographic order beginning with the empty string, invalid codes giving zero). In particular every fixed template

$$
f(x)=P(\ell,x)g_a(Q(\ell,x)),\qquad a=2^{-j},\quad j\ge0,
$$

with integer polynomials appears eventually. Here $g_a(t)=1/t$ for $|t|\ge a$, and $(3v-3v^3+v^5)/a$ for $v=t/a$ inside. Values and two derivatives match at the seams. All earlier columns enter $X_t=\sum_{m\le t}a_m v_{\lambda(m)}$ over odd slots. Freeze previous shells. In the **auxiliary** law all current blocks are independent uniform permutations, even at reserved ranks.

For starts $n\ge0$ with $N\le x=n\log_3 b<3N$, set

$$
D_n=2\lfloor(x-r)/2\rfloor,\qquad l_n=D_n-2K,\qquad u_n=D_n+K .
$$

Compare powers to resolve cuts exactly. Retain $l_n\ge N$ and $u_n<E_r$. There are at most $5N$ starts and at most $O_r=2(r+3K+2w+2)+2$ omissions, since spacing exceeds $1/2$ and discarded starts lie in the two end strips of lengths $r+2K+2$ and $2w+K$. Let $\mathcal F_j$ disclose the first $j$ whole blocks. Let $s_n,t_n$ count block starts at most $l_n,u_n$ respectively, disclosing any straddler in full at its first slot. The phase reads only through $u_n$. Thus $t_n-s_n\le\lceil3K/(2w)\rceil\le8$.

For $D$ the least power of two at least $4096r$, [LS-44 §2](../../phase85/Efficient/README.md#2-rounding-and-conditional-forecasts) computes $Z_n$ on the complex $1/D$ grid within $13/D$ of $Z_n^*=e(hb^n f(X_{u_n}))$. Its derivative bounds cover the entire box, the replacement of $\ell$ costs at most $1/D$ turn and the reduced angle and Taylor rounding cost at most $5/D$ in the phase. Thus $|Z_n|\le2$. Center by

$$
Y_n=Z_n-\mathbb E[Z_n\mid\mathcal F_{s_n}].
$$

For $L$ retained starts take distinct prefix lengths $\lfloor kL/(32r)\rfloor$, $0\le k\le32r$. The coordinate of $M_j$ for each test and grid prefix is its sum of $Y_n$ forecast given $\mathcal F_j$. There are

$$
T'\le (32r+1)2r^3 K(2K+1)^{K\max(3,w)}
=\exp(O(r^{2/3}\log r))=N^{o(1)}
$$

coordinates. The score is $\|M_j\|_2^2$. An observation contributes zero for $j\le s_n$ by iterated averaging. Afterwards it contributes the mean of $Z_n$ completing through $t_n$ (the value itself when fully disclosed), less its lower mean. Compute that lower mean anew from just the first $s_n$ blocks, enumerating **all** permutations through $t_n$ even for already chosen reservations beyond $s_n$. Earlier slots, including every prior forced contribution in the disclosed prefix, enter the nonlinear phase.

A change on disclosure of the block starting at $m$ needs $l_n<m\le u_n$. Hence $m-K+r\le x<m+2K+r+2$, at most $8K$ starts per test. Even at $j=s_n+1$ the increment is the difference of two phase means and has modulus at most 4 per start. Put $d_*=32K\sqrt{T'}$. The vector increment has norm at most $d_*$. Averaging child forecasts gives the parent, so the cross term in the mean square vanishes. A minimum step takes norm $V$ to at most $\sqrt{V^2+d_*^2}$ and any replacement to at most $V+d_*$. From the zero root, after $g$ greedy and $f_0$ forced steps the norm is at most $d_*(\sqrt g+f_0)$, by $\sqrt{(s+t)^2+1}\le\sqrt{s^2+1}+t$ for $s,t\ge0$. This pays for accumulated perturbations in **all** coordinates without comparing two diverging histories.

At the leaf $B\le5N/K$. Every retained prefix is within $\lceil5N/(32r)\rceil$ starts of the preceding grid point. Paying 4 per extra start and $26/D$ per true centered replacement gives, after division by $N$,

$$
e_r=\sqrt{5120T'K/N}+\frac{32Kr\sqrt{T'}}{N}
+\frac4N\left\lceil\frac{5N}{32r}\right\rceil+\frac{130}{D}=o(1).
$$

In particular $e_r\le2/r$ from 216 by the identical dimension and increment bounds in [Phase 88 §3](../../phase88/Measures/README.md#3-centered-potentials-and-full-normality). Indeed $5120T'Kr^2<N$ there by $(Kw+K)\log(2K+1)\le r/4$ and $14+9\log r<r/2$. The second term is at most $1/(4r)$ using $16Kr^2\le5N$, and the last two total at most $(5/8+1/16+130/4096)/r$.

### Restoring the lower means

Fix $b,h,d$, a height $H\ge1$, a sequence of integer columns bounded by $H$, a template and labels $u,v$ with $|\nabla f(X)\cdot(v_u-v_v)|\ge\eta>0$, where $X=\lim X_t$. All the required restrictions occur eventually. Put $B_0=Hd$, take derivative bounds $G,T$ for gradient and Hessian on this fixed box and freeze $g=\nabla f(X_{N-1})$. The shell tail is at most $3B_0 3^{-N}/N$ in norm, so eventually the frozen directional gap is at least $\eta/2$.

For every completion at a lower cut take $L=X_{l_n}$ and $D'=X_{u_n}-L$. The intercept is **exactly** $f(L)$, including past reservations. Since $b^n\|D'\|\le9B_0 9^K$ by $x-l_n<r+2K+2$, integration along the segment gives

$$
b^n|f(L+D')-f(L)-g\cdot D'|
\le27TB_0^2 3^{-N}9^K/N .
$$

The final truncation costs $b^n|f(X)-f(X_{u_n})|\le9GB_0 3^{-K}$ by $x-u_n<r+2-K$. Only after this linearization do fresh factors separate. The rest of the lower straddler is fixed. The $K$ odd slots in $(l_n,D_n]$ contain a whole fresh block $J_n$ since $2w-1\le K$. All other fresh factors, including a partial upper block, have modulus at most one.

Choose a mode $c_0$ among the $w$ current columns, multiplicity at least $w/(2H+1)^d$, and $i\in\{u,v\}$ with $|g\cdot(v_i-c_0)|\ge\eta/4$. The same frequency $\xi=h g\cdot(v_i-c_0)$ works throughout the shell. Exposing positions except the witness and mode copies leaves a uniform subset of size $k$ equal to one plus the multiplicity, with uniform witness inside. For $M_n=w^{-1}\sum_{m\in J_n}e(\xi b^n a_m)$ the subset average has second moment $|M_n|^2+(w-k)(1-|M_n|^2)/(k(w-1))$ by counting pairs. Cauchy–Schwarz bounds this factor's mean modulus by $|M_n|+(2H+1)^{d/2}/\sqrt w$.

Apply the deterministic [LS-44 real-frequency mesh estimate](../../phase85/Efficient/README.md#real-frequency-mesh-at-the-new-width) with $|h|\eta/4\le|\xi|\le\max(1,2|h|B_0G)$. The block corresponds under $m=D_n-(2i'+1)$ to a moving interval of length $w$ in $[0,K)$, $w\ge K/5$, and $9^K\le\sqrt N$. These are precisely its cuts, scale and frequency hypotheses. It gives $\sum_{\rm retained}|M_n|/N\le C_M K^{-1/8}$ with the computable constant there. No event of successful separation is imposed on the auxiliary law.

Adding omissions, centered terms, true means and truncation, **any raw shell prefix** of the final Fourier sum divided by $N$ has modulus at most

$$
e_r+O_r/N+C_M K^{-1/8}+5(2H+1)^{d/2}/\sqrt w
+40|h|(9GB_0 3^{-K}+27TB_0^2 3^{-N}9^K/N).
$$

This tends to zero. Up to $M$ starts the shell scales sum to at most $3M\log_3 b/2$ plus a finite initial allowance. Discard a fixed initial segment and use the uniform late bound, then let it tend to zero. Thus all regular-point Fourier averages vanish. The separated-stratum modulus in [LS-44 §6](../../phase85/Efficient/README.md#6-full-prefixes-translations-and-moduli) also works starting no earlier than shell 216 and waiting for both witnesses to be permanently active.

## 3. Descent and the field

Allow the bounded columns to be chosen **after the whole history**, even noncomputably. Only their finite restrictions were needed. Let $p=\ell v_0$, let $V$ be the real span of all $v_i-v_0$, and let $U$ consist of basis columns selected from those differences. Then $X\in A=p+V$ by absolute convergence. Write $X=p+Ut$ with $t=B_1(X-p)$ using a rational left inverse from a nonsingular minor. Rank zero has no coordinates and only constant restrictions.

If a nonzero polynomial over $F$ vanished at $t$, take one of least total degree. Some partial is a nonzero polynomial of smaller degree in characteristic zero, hence nonzero at $t$. Lifting by $x\mapsto B_1(x-p)$ gives that derivative along a column difference at $X$. Clearing coefficient denominators in $\ell$ and using a dyadic cutoff strictly smaller than the absolute denominator at the point gives a template agreeing locally with the lift. Section 2 at $b=2,h=1$ contradicts the identically one phase. Thus $t$ is algebraically independent over $F$.

Any polynomial denominator over $F$ nonzero on $A$ **as a polynomial** therefore survives at $X$. A nonconstant rational restriction in the $t$ variables has some nonzero formal partial. Indeed in one variable over the field of the others a reduced nonzero fraction with zero derivative has each factor dividing its own derivative by coprimality, forcing both constant in that variable. Apply this successively. The numerator of a nonzero partial survives at $t$, giving a directional gap as before. Local regularization and §2 prove absolute normality. This includes every nonconstant bounded integer pattern by projection. No enumeration of infinite patterns is needed.

For finitely many distinct labels assign their columns the unit vectors, all other columns zero. There is a spare zero column even if label 0 was requested. The differences span the full space and $p+Ut$ is an invertible affine change over $F$. This proves independence of the $W_i$ over $F$, hence over $\mathbb Q$, and definedness and normality as claimed. In particular for any nonconstant pair $P,Q$ from the theorem, some

$$
H_i=Q\,\partial_i P-P\,\partial_i Q
$$

is formally nonzero, so $Q(W)\ne0$ and $H_i(W)\ne0$. This conclusion precedes the proof of any late guard success.

The evaluation map identifies $E$ with the formal rational function field. Clear rational coefficients and merge repeated labels. At each division check the divisor numerator for polynomial zero before cancellation, including in subtrees later multiplied by zero. A zero denominator is undefined. A proportional pair $P=cQ$ gives exactly the rational constant $c$ (including zero), with finite orbit modulo one and exact coincidences at arbitrarily large denominators. All other values are irrational by injectivity. Cross multiplication decides equality. Enumerating valid pairs and retaining only first representatives gives computable field operations by searching for equivalent outputs. Strict order of distinct values follows by interval refinement. Likewise $E\cap F=\mathbb Q$ by comparing coefficients of $P-cQ$ over $F$.

For a finite tuple $R_1,\ldots,R_k$ over $\mathbb Q$, use the union of its labels. If every nonzero integer combination is nonconstant, its Fourier average at frequency 1 vanishes in each base by §2 and descent. This gives uniform distribution of $(\{b^nR_j(W)\})_j$ in the unit cube by the character criterion. Conversely a constant combination is rational, so multiply the row by its denominator to give a nonzero character constantly one. Thus joint normality fails in every base. One can decide the condition by clearing a common denominator in $1,R_1,\ldots,R_k$ and testing coefficient rank over $\mathbb Q$.

For completeness, vanishing of all nontrivial character means gives convergence to the integral for trigonometric polynomials and then continuous periodic functions by uniform approximation. For example convolve with a product of the kernels $L^{-1}|\sum_{j<L}e(jx)|^2$ ($j$ starts at zero), each of mass one with mass outside any fixed neighborhood of zero tending to zero by geometric summation. Continuous ramps above and below box indicators have arbitrarily small integral difference. Conversely the box law implies the continuous test law by step approximation. In particular simultaneous words of lengths $k_j$ correspond to half-open base cylinders and have frequency $b^{-\sum_j k_j}$ at common overlapping starts, using terminating zeros. Restricting to words fully inside the first $M$ digits loses at most $\max_j k_j$ starts for a nonempty fixed tuple. Word laws imply box laws by inner and outer base-grid approximation. The empty tuple has the trivial law.

A character constant in $F\setminus\mathbb Q$ need not yield the rational obstruction. The joint equivalence just proved is for $E$. The countable guard below covers neither arbitrary post-selected infinite rows nor general coefficients in $F$. Taking the constant column 1 gives rank zero and restores the full logarithm.

## 4. The particular selector

### Offers

Use indices 0 through 5 for the following pairs in order, writing $x=W_0,y=W_1$ and using denominator 1 for the first, second and fourth.

$$
x+y,\quad xy,\quad x/y,\quad (x-y)^2,\quad
\frac{x}{15309y-2},\quad \frac{162x+162xy-31}{162}.
$$

Index 4 has a pole at $y=a_7$, exactly the initial label-1 sum after shell 1. Offer index 5 at slot 3. For $r\ge216$ offer at zero-based block ranks

$$
\lfloor jB/r\rfloor,\qquad i=v_2(j+1),\qquad 0\le j<r .
$$

These ranks are distinct since $B\ge r$. There are no other offers.

For $i\ge6$ remove the leading one of the binary numeral of $i-5$. Read two polynomials consuming the entire string. Every natural $k$ is encoded by $k$ ones then a zero. Each polynomial starts with its term count, followed for each term by a signed coefficient (natural $2c$ for $c\ge0$, $-2c-1$ otherwise), total degree, then that many natural label indices with repetition. Sort labels within each monomial, collect terms and drop zeros. Every integer polynomial pair has a code, obtained by prepending one and adding five to the resulting number. This includes all required fractions after scalar clearing.

Malformed input, zero denominator polynomial, zero or constant output, an absent required label, or no spare label gives the ordinary choice. Proportionality is decidable directly or by all $H_i$ vanishing. It suffices to use as $I$ **all** labels appearing in the collected pair, even for a common factor. One may supply a reduced pair for the onset algorithm. The stream also tests unreduced presentations to avoid requiring multivariate factorization. A formally redundant variable can only delay a test. The inactive label is outside both polynomials. Eligibility requires $I\subseteq\{0,\ldots,w-1\}$ and $|I|<w$.

### Persistent certificate

At a block starting at $m$ let $S$ be the rational vector of disclosed sums on $I$ strictly before $m$, and set $U_m=9a_m/8$. Since $a_{m+2}<a_m/9$, we have $a_m+U_{m+2}<U_m$. Every continuation lies in

$$
S+\{z\ge0:\|z\|_1\le U_m\}\subseteq
\mathcal B_m=\prod_{i\in I}[S_i,S_i+U_m].
$$

Each term has only one owner. The boxes nest under **every** continuation, by the one-step inequality, and shrink to the true point. Use the box to certify signs and the simplex to bound image widths.

For an eligible index without a certificate, evaluate $Q$ and each collected $H_i$ by rational interval sums of monomials over this box. Nonnegative coordinates give the products of lower and upper endpoints, sorted after multiplication by the signed coefficient. If the $Q$ interval contains zero, fail. Otherwise write $d,D$ for its minimum and maximum absolute values. For the $H_i$ intervals $J_i$ put

$$
c_i=\frac{\operatorname{dist}(0,J_i)}{D^2},\qquad
c=\max_i c_i,\qquad C=\max_i\frac{\max_{z\in J_i}|z|}{d^2}.
$$

Require $c>0$ and $2c\ge C$. Otherwise fail immediately. Keep the least maximizing axis $i_*$, its partial sign, $c,C$ and this parent box for the index forever. On it and **all descendant boxes** the denominator stays nonzero,

$$
|\partial_{i_*}R|\ge c,\qquad \|\nabla R\|_\infty\le C\le2c ,
$$

and the selected partial has constant sign. Any other partial may vanish. A saved certificate is used at every later eligible offer, without refreshing the constants. Failure before certification never entails an unbounded search at a block.

### Two permutations and a unique threat

Put $i_*$ and the least inactive available label first in that order (candidate 0) or reversed (candidate 1), with all others in increasing order in both. Let $S^0,S^1$ be the corresponding sums **through the entire block**. They differ only along $i_*$ by $a_m-a_{m+2}$. Along this segment the mean value theorem gives

$$
|R(S^0)-R(S^1)|\ge c(a_m-a_{m+2})>\tfrac89 ca_m .
$$

Use the following closed intervals, with $[x\pm t]$ denoting $[x-t,x+t]$.

$$
J=[R(S)\pm C U_m],\qquad
L_k=[R(S^k)\pm C U_{m+2w}],\qquad g=ca_m/4 .
$$

Integration on the segment to a continuation costs at most $C$ times the **sum** of coordinate displacements, bounded by the remaining mass. Thus the intervals enclose all corresponding images, with no dimension factor. Also $L_k\subset J$ since the block mass plus $U_{m+2w}$ is at most $U_m$. The simplex bound concerns completions, not every point of a product box. Even at width two, $U_{m+2w}\le a_m/72$. The gap of the two intervals is greater than $(8/9-4/72)ca_m>2g$. A third variable has identical disclosed contribution in both branches. A negative partial just reverses order. A pole or a change of sign along the segment is ruled out by the parent test. As a finite safeguard fall back to the ordinary choice if the gap comparison fails, which these inequalities preclude after certification.

Enlarge $J$ by $g$ on both sides. With $A=\max(1,4C)$ and

$$
M_m=\left\lfloor (Aa_m)^{-1/2}\right\rfloor
$$

the enlarged length is $(9C/4+c/2)a_m<Aa_m$. For positive cap, distinct reduced fractions of denominator at most $M_m$ have spacing at least $1/M_m^2\ge Aa_m$ by cross multiplication. There is at most one in the **closed** enlargement. For cap zero there is none. Choose candidate 0 if none, otherwise maximize distance of $L_k$ from that fraction, breaking ties toward 0. Both distances cannot be $\le g$ by the strict gap. Outside the enlargement the distance to $J$ already exceeds $g$. Hence for all continuations on the chosen branch

$$
|R(W)-p/q|>ca_m/4\quad(p\in\mathbb Z,\ 1\le q\le M_m).
$$

Reduction only decreases the denominator. In particular equality at a margin is unsafe.

Compute the cap by integer square root of $\lfloor1/(Aa_m)\rfloor$. To find a minimum-denominator fraction in $[l,u]$, return $\lceil l\rceil$ if it belongs. Otherwise subtract the common floor $k$ and invert to $[1/(u-k),1/(l-k)]$. Unwind a reduced answer $a/b$ as $(ka+b)/a$, still reduced. After the first inversion all intervals are positive. In a positive interval containing an integer the indicated integer minimizes numerator and denominator simultaneously, since $p\ge lq\ge l$. For nonnegative $k$ the two reconstructed components are nondecreasing in both inputs, preserving simultaneous minimality. Even a negative first floor preserves denominator minimality. Each endpoint follows Euclidean division, interchanging tracks at inversions, so termination includes rational singletons. Zero, negative endpoints and exact integers require no perturbation. Compare the resulting denominator with the cap.

## 5. Effective onset

Fix a nonconstant expression and choose its code $i$ as in §4. Simulate the specified history until this index obtains a certificate. Here is the termination proof.

* Each step is total and makes one of the choices allowed in §1. Consequently §3 applies before we know whether any tests succeed.
* Every fixed index receives offers in every sufficiently late shell, as quantified below. All its labels and a spare are then permanently available. Continuity of finite interval sums and products as the box shrinks makes the two endpoints converge to the same polynomial value. Section 3 gives $Q(W)\ne0$ and $\max_j |H_j(W)|>0$. Thus $c,C$ converge, in the tests if continued, to the same **positive** number. A finite eligible offer certifies.
* Record the first certificate shell $r_L$. From shell $\max(216,r_L+1,[3(2+\max I)]^3)$ the width is sufficient and all offers for this code use those same bounds. No prediction of future sign tests or successes is made.

For the spacing calculation let $P_i=2^{i+1}$. Mesh indices satisfy $j+1\equiv P_i/2\pmod{P_i}$. When $r\ge P_i$ the first is $P_i/2-1$ and the last is at least $r-P_i$. The slot $N+2w\lfloor jB/r\rfloor$ differs downwards from $N+2Nj/r$ by less than $4w$ including the remainder. Consecutive offers $m<m'$ in the same shell have gap at most $2NP_i/r+4w$. Across a join add at most $3NP_i/(r+1)$ since the next shell has scale $3N$ and rounds down regardless of width. As $4w\le N/r$ and $m\ge N$,

$$
m'/m\le1+6P_i/r .
$$

Take $r_*$ the maximum of the preceding permanent-width threshold, $6P_i$ and $\lceil24P_i/\varepsilon\rceil$. Compute the first offer $m_*$ there by the rank formula. Return

$$
q_0=\max\left(1+M_{m_*},
\left\lceil4A^2/c\right\rceil^{\lceil2/\varepsilon\rceil}\right).
$$

The constants come from the saved certificate. There is no need to simulate through $m_*$. For any $q\ge q_0$ take the first offer $m'$ from $m_*$ on with $M_{m'}\ge q$. The caps increase weakly to infinity, and a predecessor $m$ exists with $q>M_m$, hence $a_m>1/(Aq^2)$. All earlier failed or missed attempts were discarded before choosing $m_*$. Put $t=m'/m\le1+\delta$, $\delta=6P_i/r\le\min(1,\varepsilon/4)$ for the earlier shell. Since $\log t\le t-1\le(t-1)\log(m/2)$,

$$
\log(1/a_{m'})=tm\log3+\log(m/2)+\log t\le t\log(1/a_m).
$$

Thus $a_{m'}\ge a_m^{1+\delta}$ and the later guard gives

$$
|R(W)-p/q|>\frac{c}{4A^2}q^{-2-\varepsilon/2}
\ge q^{-2-\varepsilon}.
$$

This covers every intermediate denominator, including repeated cap values. For an irrational real, partitioning $[0,1)$ into $n$ equal parts and using the $n+1$ multiples from zero through $n$ produces $1\le q\le n$ with $|qx-p|<1/n$. These approximations have unbounded reduced denominators and error below $1/q^2$. Together with the upper bounds for all positive rational tolerances this proves exponent exactly two. It supplies no uniform positive badly approximable constant.

## 6. Bit costs and access

Use binary integers, schoolbook multiplication and long division, reduced rationals when specified, and sequential work tapes. Write $P_r$ for a polynomial in $r$ that may increase between estimates. We bound the cost of a **cold** computation through numerical slot $m$, not its binary length.

* The [LS-44 §4 account](../../phase85/Efficient/README.md#4-bit-account-independent-of-the-checker) applies to the score. The extra column when $w=2$ is included in §2. There are $O(Bw!T'N)$ start visits even rescanning for each grid length, with at most $2(w!)^8$ phase evaluations per visit. This is $N^{2+o(1)}$ evaluations since $\log(w!)\le w\log w=o(r)$. Unary template size $O(1+\log r)$ gives derivative bound bit lengths $P_r$ and $3N+O(P_r)$ slots suffice for the approximation to $\ell$. Each evaluation can rescan the entire history and use $O(NP_r)$ operations on $O(N^2P_r)$ bits by product denominators, repeated monomial multiplication and exact turn reduction. The fixed grid Taylor calculation fits that budget. Means have common denominator dividing $D(w!)^8$, since at most eight permutations are jointly averaged. Accumulate in these units before squaring. Numerators in the forecasts and score take $O(\log N+\log D+\log(w!)+\log(T'+1))$ bits by their absolute bounds. Streaming trials, tests, grid lengths and local completions gives time $N^{7+o(1)}$ and space $N^{2+o(1)}$.
* The largest scheduled index is $\lfloor\log_2 r\rfloor$. Its unary data have length $O(1+\log r)$ even as a loose bound, with six fixed exceptions. Parsing, collecting and checking label availability take $P_r$ work, even on malformed or unborn inputs. Total degree, label count, coefficient bit lengths and term counts are polynomial in $r$. For each partial numerator, pair monomials from $P,Q$, multiply the coefficients by the difference of their multiplicities of that variable and delete one occurrence from the product when the difference is nonzero. This gives at most the product of the term counts before collection, with polynomial bit lengths and work. No expansion of a circuit with binary exponents occurs in a scheduled test.
* Reduced disclosed sums through $3N$ have denominators dividing $3^{3N}(3N)!$ and numerators bounded by the denominator. Even this coarse bound has $O(Nr)$ bits. Rebuilding all requested sums by a scan and reduction per addition costs at most $O(NP_r)$ operations on $O(NP_r)$ bits. For interval endpoints and the two candidate values, multiplying one factor per unary occurrence and adding the resulting monomials gives $O(NP_r)$ bits even before final reduction. This also bounds ratios, margins and stored certificates, as there is no iteration of a rational map on previous enclosures. At most $1+\lfloor\log_2 r\rfloor$ late indices and the initial one need caches.
* For $L=O(NP_r)$ bits, Euclidean division takes at most $O(L)$ steps (every two steps at least halve the larger positive remainder), with $O(L^2)$ work per step sufficient. The inversion routine has the same length bound on each track. Its positive reconstructed components are bounded by those of an endpoint by simultaneous minimality. The initial signed translation also fits $O(L)$ bits. The shift stack takes $O(L^2)$ bits, and binary search for the integer square root fits $O(L^3)$ time. Even allowing cubic cost per rational operation including gcd, each attempt, successful or failed, uses at most $O(N^4P_r)$ bit time and $O(N^2P_r)$ space. At most $r$ attempts per late shell fit the score bounds.

Summing shells gives $m^{7+o(1)}$ bit time and $m^{2+o(1)}$ space. To enclose a fixed field element, use the disclosed sums through $n+O_R(1)$ with their tails. The scalar tail after slot $t$ is at most $3^{-t}/(t+1)$ by summing over all integer slots. For a defined pair find an initial box excluding denominator zero by refinement. On descendants the absolute partials are bounded by finite rational constants using the same interval operations as §4. Thus the exact value at the lower corner plus or minus the gradient bound times the remaining mass gives width below $2^{-n}$ with a computable fixed precision allowance. A dyadic output uses a further constant guard for rounding. This costs $n^{7+o(1)}$ time and $n^{2+o(1)}$ space for a fixed expression.

For exact fractional digits in fixed base $b$ take $\varepsilon=1$. Once $b^n\ge q_0$, a closed enclosure of width below $b^{-3n}$ cannot cross a multiple of $b^{-n}$. This uses only $O_b(n)$ bits of precision. Before that threshold refine until the cell is determined, which terminates for irrational outputs. Rational outputs use exact division with terminating zeros. Hence the same asymptotic costs hold for the first $n$ digits with expression and base fixed. Neither the first certification time nor the size of $q_0$ has a useful uniform bound here. For $i\ge3$ and $N_i=3^{[3(i+1)]^3}$ we have $W_i\le U_{N_i}$, so even writing an approximation to $1/W_i$ within one takes $\Omega(N_i)$ bits. There is no polynomial bound in general expression encoding length for explicit output. The late score begins at $3^{216}$, far beyond a practical replay.

## 7. Finite certificate

At slot 3 the actual ordinary score has no tests, hence prefers 012. For index 5 the polynomial is $x(1+y)-31/162$. Here $S=(2/3,0)$, $U_3=1/36$, and the partials $1+y,x$ give $c=1,C=37/36$. The cap is 3 and the closed enlarged image is $[571/1296,661/1296]$, threatening $1/2$. The guard compares 021 and 201 and chooses **201**.

One can verify the contrast without the gradient bound. For any permutation put $x=2/3$ plus the weight in the slot of label 0 and $y$ equal to the weight in the slot of label 1. The polynomial increases in both coordinates, so substituting $(x,y)$ and $(x+U_9,y+U_9)$ encloses every completion. For 012 all values exceed $1/2$ by at most $35938409/30993639120<1/162$. For 201 all values are below $1/2$ by at least $4976256961/216955473840>1/162$. Thus even the true unguarded output on this block fails this particular margin. This comparison concerns the ordinary choice on the new schedule.

[verify.py](verify.py) checks the actual first offer, the no-spare test at width two and selected mesh joins by exact integers. Its **toy** cases check a critical diagonal and arbitrarily small derivative scales at three finite cuts, a third active coordinate with another partial allowed to vanish, an unborn label, a pole at and inside the box and later separation, exact equality to a forbidden margin, and reuse of bounds under every first permutation. It also checks malformed and constant codes, and compares minimum denominators on every closed interval with endpoints in the set of $p/q$ for $-9\le p\le9$, $1\le q\le8$ against enumeration through 8 (an endpoint always suffices for this cap). No assertion depends on Python assertions being enabled. The scripts implement the local rule and finite checks. They do not simulate an astronomical late score or establish any limit by computation.

From this directory, compare both outputs with [expected.txt](expected.txt).

~~~sh
python3 -I -B verify.py
python3 -I -B -O verify.py
~~~

**Evidence and boundary.** Self-review of a paper proof and a separate finite certificate, based on dispatch commit **f519356f63835d3eddab59d200c8699a36070ed0**, tree **73417f251a19b666e83309ada015ba1aa0049dfa**. The selection estimates use the linked LS-44 phase approximation and deterministic mesh lemmas. No kernel verification of this new history is claimed. Cross-model review is not independent human peer review. The full finite rational field is reached. For the unchanged LS-44 class zero the missing implication is still uniform exclusion of the possible LS-81 primitive fraction within the logarithmic slot budget. This construction changes the earlier decisions and gives no such exclusion or classical benchmark update.
