# What the initialized Pell residues force

**Paper proof with External input.** For $p+q\sqrt2=(1+\sqrt2)^\ell$ put $P=pq$, $j=\lfloor\log_3 P\rfloor$, $t=3^j$, $a=\{tp/q\}$ and $\tau=t/P$. Remove from an integer's absolute value all factors supported on a fixed finite prime set containing 3, writing the result as $b_*$ and setting $0_*=1$. For every $C,\delta>0$, on all sufficiently late **actual** rows, every pair of integers $|b|,|c|\le P^C$ satisfies

$$
 ba+c\tau\in\mathbb Z
 \quad\text{or}\quad
 b_*c_*\,\|ba+c\tau\|>P^{-\delta}.
$$

The [proof and exact resonance lattice](Separation.md) use Schlickewei's Subspace Theorem, powers of the Pell unit and the common denominator at the selected exponent. The stronger sum version strips each power of 3 separately. Across $a,\tau,\{2a-(-1)^\ell\tau\}$, any two distinct choices of coordinate and offset up to $Cj$ can agree or be digitwise complements for only $o(j)$ places. This includes overlapping repetitions in a single coordinate and uses the earlier order theorem for exact periods. The theorem gives no positive lower bound at a fixed target width.

**Open.** The bounds do not force arbitrarily late middle trits of $2\sqrt2$. Below are an exact reader, a direct six-frequency test and a second test which dispenses with the scale weight altogether. The [countermodels](Controls.md) distinguish actual initialization from a uniform marginal and from the full consecutive update on the circle. The [integer checks](check.py) and [output](expected.txt) are finite evidence only. The [Lean reader](../../../NormalityChecker/Phase71Pell.lean) checks the initialized cut at zero offset and its conditional implication. The harmonic estimates, moving coefficients and [limiting projections](../Projection.md) are separate paper results. Cross-model review is not independent human peer review.

## 1. Exact floor, including earlier cuts

**Paper proof.** Put $\epsilon=(-1)^\ell$ and $A=p^2+2q^2$. Multiplication by $1+\sqrt2$ gives $(p',q')=(p+2q,p+q)$ from $(1,0)$. Thus $\gcd(p,q)=1$, $p^2-2q^2=\epsilon$, $A^2-8P^2=1$ and $P'=3P+A$. In particular $3P<P'\le6P$ as $A^2\le9P^2$, so successive $j$ differ by one or two. Also $p_\ell=q_\ell+q_{\ell-1}$.

Take **any** $0\le d\le j$, $s=3^{j-d}$, $u=(sp\bmod q)$ and $r=(sA\bmod P)$, using least nonnegative residues. The integer identities are

$$
 r=(2pu-\epsilon s)\bmod P,\qquad
 r\equiv\epsilon s\pmod q,\quad r\equiv-\epsilon s\pmod p.
$$

These follow from $A=2p^2-\epsilon=4q^2+\epsilon$. For $\ell\ge2$, $p,q>1$ are coprime so $P$ is not a power of 3. Since $\gcd(A,P)=1$, neither $sA$ nor $3sA$ is divisible by $P$. In particular no denominator equal to three is possible at the earlier cuts either.

For $h=1,3$ set $m=\lfloor hsA/P\rfloor$. Then $mP\le hsA-1$. Since $hs\le3P<2A$ and all entries are integers,

$$
 (hsA-1)^2-8h^2s^2P^2=hs(hs-2A)+1<0.
$$

Thus $m^2<8h^2s^2<(m+1)^2$ by the norm and $(m+1)P>hsA$. This is an integer-only proof of both floor equalities. The ordinary next trit, numbered $j-d+1$, is therefore

$$
 \lfloor 3r/P\rfloor,\qquad
 d_{j-d+1}(2\sqrt2)=1\iff P<3r<2P .
$$

At $\ell=1$ the rational trit is zero and the true trit two. Neither is one. The positive correction $E_s=s/[P(A+2\sqrt2 P)]<1/(3P)$ satisfies $sA/P=2s\sqrt2+E_s$. In particular for $\ell\ge2$ the rational fractional part is exactly the true one plus $E_s$ without wrap.

Let $a_d=u/q$ and $\sigma=\tau/3^d$. Eventual omission forbids either of the following two open arcs modulo 1 on every sufficiently late row at each fixed $d$, with $k=0,1$ indexing the two arcs.

$$
 a_d\in\left(\frac{k+1/3+\epsilon\sigma}{2},
              \frac{k+2/3+\epsilon\sigma}{2}\right)\pmod1.
$$

Use the plus shift on even rows and the minus shift on odd rows. For $d=0$ the sufficient tests are nested as follows. The rectangle $9/20\le\tau\le11/20,\ \|a\|\le1/25$ gives $2\|a\|+|\tau-1/2|\le13/100<1/6$. Replacing $2\|a\|$ by $\|2a\|$ only decreases it. The latter strict test puts $\{2a-\epsilon\tau\}$ in the middle third by circle distance from $1/2$.

There is a precise limit to using several earlier cuts. The tests at $d=0,1$ already cover every nonnegative cut apart from a finite prefix, because the gaps in $j$ are at most two. A hit infinitely often in their union is equivalent to the target. For $d>0$ the missing lift is supplied by $\lfloor tp/q\rfloor\bmod 3^d$, since $a_d=(a+(\lfloor tp/q\rfloor\bmod 3^d))/3^d$. Simply dividing $a$ loses that lift.

## 2. Scale and actual update

**Paper proof.** With $\lambda=(1+\sqrt2)^2$,

$$
 \log_3 P=\ell\log_3\lambda-\log_3(4\sqrt2)+\log_3(1-\lambda^{-2\ell}).
$$

A relation $\lambda^v=3^u$ for positive integers contradicts the field norm $1=3^{2u}$. On any fixed arithmetic progression the unperturbed phases are uniform modulo one by the geometric sum for each nonzero integer frequency and the Fourier criterion. The last term tends to zero. For any fixed tolerance the floor can change only within that tolerance of an integer on all sufficiently late rows, a set of upper density at most twice the tolerance. This argument works also at the endpoints of the scale window. Consequently the scale has density $d\tau/(\tau\log 3)$ on $(1/3,1]$, and the window has relative density $\log_3(11/9)$ within each parity, half that among all rows for each specified parity. The same relative limit holds on $[L,2L)$ by subtraction.

For $k\ge1$, let $h=j_{\ell+k}-j_\ell$. Pell addition gives the exact update

$$
 a_{\ell+k}\equiv 3^h a_\ell
 -\epsilon_\ell\,\frac{t_{\ell+k}q_k}{q_\ell q_{\ell+k}}\pmod1 .
$$

For fixed $k$ the fractional correction need not be small. For nearby rotation returns one must still use the actual $h$. Subtracting $t_\ell(p_\ell/q_\ell-\sqrt2)$ from $a_\ell$ conjugates this update exactly to multiplication by $3^h$ on the circle. Thus even all these identities at all lags leave a free initial circle phase. The exact numerator or denominator grid is an extra condition.

## 3. Two scalar tests with no accumulated leakage

**Paper proof.** Put $e(v)=\exp(2\pi i v)$, $w=(1,2,2,2,2,1)$ and

$$
 W(v)=\left(\cos(2\pi v)-7/8\right)
 \left|\sum_{r=0}^5 w_r e(rv)\right|^2 .
$$

This degree-six polynomial has mean $16-(7/8)18=1/4$, by the adjacent dot product and squared norm of $w$. It is at most $25/2$ and nonpositive off $\|v\|<1/12$, because $\sqrt3/2<7/8$. Thus $(2/25)W$ is a genuine minorant, with no error per index. Write $I$ for the scale window.

**Direct test.** The number of actual middle hits on rows in any interval $B$ starting at row 2 or later is at least

$$
 \frac{2}{25}\sum_{\ell\in B,\ \tau_\ell\in I}W(2a_\ell).
$$

Indeed $1/12+1/20<1/6$. A strictly positive sum at arbitrarily late intervals suffices. The missing sign concerns six actual even residue harmonics restricted by the selected scale. Uniformity of the scale alone supplies only the constant term.

**Test without a scale weight.** Orient the residue by $v_\ell=a_\ell$ on even rows and $v_\ell=\{1/2-a_\ell\}$ on odd rows. Let $F=\lfloor2t\sqrt2\rfloor$, $z=r/P$ at $d=0$. Then $2v_\ell$ modulo 2 equals $F+\tau+z$ on even rows and $-F+\tau+1-z$ on odd rows. Both fractional additions to the signed integer are strictly between $1/3$ and 2. Hence

* $v_\ell\in(0,1/6)$ forces $F$ odd.
* $v_\ell\in(1/2,2/3)$ forces $F$ even.

In a list of forced rows in order, every change of forced parity charges at least one **distinct** middle trit between the cuts. Indeed $F_{n+1}=3F_n+d_{n+1}$ for the true floors at absolute cuts $n$, so precisely a middle trit flips parity. Consequently a single sufficient estimate on arbitrarily late intervals $B$ is

$$
 \min_{s\in\{1/12,\,7/12\}}\sum_{\ell\in B}W(v_\ell-s)>0.
$$

The two arcs need not be visited at a chosen scale. Positive proportions in both do not alone give a positive proportion of changes. Equivalently, eventual omission would force one arc to be empty on a tail. On **every** sufficiently late nonempty interval at least one of the six absolute normalized harmonic sums of $v_\ell$ would then be at least $1/49$. Indeed the coefficients of $8W$ at frequencies 0 through 6 are $(2,8,12,8,8,9,4)$ by convolution, with the negative frequencies given by symmetry. The nonconstant coefficients have absolute sum 98, and a nonpositive mean must cancel the constant 2.

**Conditional consequence.** Either sufficient test on unboundedly late intervals proves unbounded $C_1(2\sqrt2;N)$. By [GF-569, trit_one_double_count](https://github.com/eldernos/MathematicsResearch/blob/08e3993e78bb142a4778ea21fd77c720bedaba0f/NormalityChecker/Phase70Cosine.lean), this forces unbounded counts of both 0 and 2 in $\sqrt2$. A claim about 1 in $\sqrt2$ requires its own argument.

## 4. A positive average with a different quantifier

**Paper proof with External input.** On each sufficiently late row, for each fixed $\eta>0$, the points $(\{ka\},\{k\tau\})$ on **every** consecutive integer interval of length at least $P^\eta$ become uniformly distributed on the two-torus as $\ell$ grows. Indeed every fixed nonzero frequency $(b,c)$ eventually fails (2) and has distance to the nearest integer greater than $P^{-\eta/2}$ times a fixed constant by (1). The normalized geometric sum is $O_{b,c}(P^{-\eta/2})$, uniformly in the start. Approximation by trigonometric polynomials gives the assertion, including rectangles by continuous upper and lower bounds. The rectangle from §1 therefore receives proportion $1/125+o(1)$ in this average. This includes neither a lower bound at $k=1$ nor a lower bound over consecutive Pell rows. The missing estimate in §3 is still about $k=1$.

## 5. Prior results and replay

The [GF-473 automata](https://github.com/eldernos/MathematicsResearch/blob/08e3993e78bb142a4778ea21fd77c720bedaba0f/notes/phase51/w1-b-ostrowski-automata-sonnet.md) retain the input language of powers as the hard condition. [GF-502](https://github.com/eldernos/MathematicsResearch/blob/08e3993e78bb142a4778ea21fd77c720bedaba0f/notes/phase56/w1-ternary-quadratics-astra.md) already provides the doubling equivalence. Its [two-cut exclusions](https://github.com/eldernos/MathematicsResearch/blob/08e3993e78bb142a4778ea21fd77c720bedaba0f/notes/phase56/w2-ex-ternary-norm-carry-sol.md) keep the true mixed square term at two absolute digit depths. The [Phase 59 CRT argument](https://github.com/eldernos/MathematicsResearch/blob/08e3993e78bb142a4778ea21fd77c720bedaba0f/notes/phase59/w1-a2-pell-early-astra.md) already distinguishes opposite signs and shorter multipliers at a different cut. [Phase 63 §2](https://github.com/eldernos/MathematicsResearch/blob/08e3993e78bb142a4778ea21fd77c720bedaba0f/notes/phase63/w1-c2-sqrt2-ternary-astra.md) handles subexponential moving polynomial coefficients on separated true floor phases. [GF-570 §8](https://github.com/eldernos/MathematicsResearch/blob/08e3993e78bb142a4778ea21fd77c720bedaba0f/notes/phase70/Quadratic.md) controls the accumulated replacement error at buffered depths. The bound here concerns polynomial-size integer coefficients of the **coupled rational** pair at $t\asymp P$. It does not bound the earlier accumulated signed cosine sum.

**Finite certificate.** From the recurrence on rows 1 through 2000 one obtains 365 scale hits, 22 rectangle hits, 99 wide hits, 191 folded hits and 657 actual middle hits. The first rectangle row is $\ell=30,j=46,p=152139002499,q=107578520350,u=2446430221$. The forced parity arcs give 372 changes through cut 3207, where the full count is 1063. The checker also tests every earlier cut on the first 96 rows, 60,000 resonance predicates and 161 local controls. Its interval column called inner fold uses $\|2a\|<1/12$ and the scale window, not the signed value of $W$. The last three columns certify the floors of the actual three signed sums in §3. On $[1024,2001)$ these are $-4,162,310$ despite 296 middle hits. This is a counterexample to requiring positivity of the direct minorant whenever hits exist. The parity test succeeds on that interval.

For the collision check at each row 32 through 192, put the numerators of $a,\tau,z$ over $P$, triple them modulo $P$ for offsets 0 through $2j$, and include the negatives modulo $P$. No two entries coincide. The longest common ternary prefix has length 16, last attained at row 136. This finite maximum includes comparisons of a point with its own complement. Sorting suffices since a common prefix defines an interval, so any attained length occurs between neighbors. The checker increases a running maximum only while the corresponding scaled integer floors agree.

For the signed sums take $T=10^{18}$. Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ follows by tangent doubling twice and subtraction in the first quadrant. Thirty alternating terms truncated individually at scale $T$ cost less than 31 scaled units per arctangent including the tail. Thus $\pi$ costs at most 620 and the reflected angle in $[0,\pi]$ at most 621. Cosine is 1-Lipschitz. For the rounded angle of magnitude below 4, the 24-term update after the constant has less than three units of error per term. The first rounding costs less than one, the second multiplies by at most $16/12$ before rounding, and all later ratios are at most $16/30$. The omitted term costs at most $T4^{50}/50!<1$. The code allows 10,000 units per cosine and propagates both signs and every frequency by the absolute coefficient sum. It requires identical integer floors at both ends of each enclosure.

Run both commands in the folder and compare stdout to [expected.txt](expected.txt).

~~~sh
python3 -I -B check.py
python3 -I -B -O check.py
~~~
