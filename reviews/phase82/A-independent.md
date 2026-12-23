# Phase 82 · Package A · Blind independent reconstruction

**Verdict.** All four claims pass under the stated law. The decisive point in A3 is to count only truncations in the derivative box, with the *same* column restriction and *same* moving label pair throughout each count. A small polynomial value alone would not suffice.

| Claim on one event of probability one | Verdict | Decisive step |
| --- | --- | --- |
| A1. Every nonempty proper label union is transcendental over the prescribed countable real field | **PROVED** | One deterministic binary set per target, then a countable pair test |
| A2. The whole sequence of class sums is algebraically independent over that field | **PROVED** | Conditional product of atomless laws on every distinct finite tuple |
| A3. For every finite tuple of bounded integer patterns, transcendence degree over the field with ℓ adjoined equals rational difference rank | **PROVED** | Buffered separation and a summable finite union, then minimal degree |
| A4. The path sums form a perfect continuum of algebraically independent absolutely normal numbers | **PROVED** | Full finite ranks, topological embedding and the inherited LS-29 event at zero |

**Provenance.** Wave 1 independent review of the [dispatch §A](../../docs/phase82-dispatch.md#a--transcendence-and-algebraic-independence) and [A packet](../../docs/phase82-independence.md), marked open at dispatch. Verified HEAD `464dd94ba8af0211262d246bb9f5babe14c28a72` and tree `2dd2e96fe4ac168cc94969c15735370463f939a2` before editing. No builder draft consulted. Cross-model review is not independent human peer review. **Paper proof** below, with a separate **Finite certificate**. No Lean verification, priority determination or benchmark change.

## Hypotheses and dependencies

Use [Phase 81, §1](../../notes/phase81/Partitions/README.md#1-definitions-and-quantifier-order) and [Phase 78, §1](../../notes/phase78/Partitions/README.md#1-setting-and-conventions). Fix a nonempty compact background set $C$ of upper box dimension zero, $C_0=C\cup\{0\}$, and a schedule (S). Thus $K_r$ are nondecreasing positive integers tending to infinity, eventually $K_r\le r/4$, and $K_r(H_r+\ln N+1)/N\to0$ for $N=3^r$, $H_r$ the log covering number of $C_0$ at radius $3^{-4N}$. For $r\ge1$ the $N$ slots $N+2k$, $0\le k<N$, split consecutively into blocks of $w=w_r=\max(1,\lfloor K_r/3\rfloor)$ and a final remainder. Use independent uniform permutations of labels $0,\ldots,w-1$ on full blocks, initial labels in order on the remainder, and $\lambda(1)=0$. In particular $w_r$ increases weakly to infinity and eventually $w_r\le r/12$. Every label occurs infinitely often for every outcome.

Fix a countable $F\subset\mathbb R$ that is a field and put $E=F(\ell)$ **before** sampling. Both are countable by finite expressions, even with countably many prescribed constants. For positive odd $m$ put $a_m=2/(m3^m)$, $D_i=\lambda^{-1}(i)$, $W_i=\sum_{m\in D_i}a_m$. The odd logarithm series gives $\sum_iW_i=\ell=\ln 2$. Bounded patterns allow absolute regrouping. All conclusions concern unshifted sums. An outcome-dependent field such as $\mathbb Q(W_0)$ defeats A1, and adding an unrestricted background can cancel a sum.

A1 and A2 use only infinitely many independent full blocks covering any fixed finite label set, plus the term estimates. A3 uses the same swaps, monotone label coverage and the growth estimates below. None uses Phase 82 B, normality or the net bound. Intersect their good events with the existing LS-29 event for this same law and $C_0$. Only A4's digit assertion imports the [Phase 81 B2 paper result](../../notes/phase81/Partitions/README.md#0-summary), simultaneous absolute normality for all proper nonempty unions at zero. I take that input as given here. Standard product integration, elementary calculus, finite-dimensional linear algebra and compactness suffice otherwise.

## A1 · Binary uniqueness and a countable obstruction

For every odd $m\ge1$ the tail is bounded by
$$
\sum_{j\ge1}a_{m+2j}
=a_m\sum_{j\ge1}\frac{m}{m+2j}9^{-j}\le a_m/8 .
$$
This includes $m=1$ with tail at most $1/12$. At the first difference of two binary sets each later coefficient difference has magnitude at most one. Thus their sums differ by at least $7a_m/8$, even for infinite sets. This fails for unrestricted bounds on integer coefficients, already $a_1=27a_3$.

For each real target $t$ algebraic over $E$ there is at most one representing set $A$ of odd indices, fixed independently of the partition. Ignore unrepresented targets. If $A$ is a union for a nonempty proper selection, some ordered pair $u\ne v$ has $D_u\subseteq A$ and $D_v\cap A=\varnothing$. In a full block covering both, let $s$ count its slots in $A$. Ordered positions are uniform **without replacement**, so the necessary event has probability
$$
\frac{s(w-s)}{w(w-1)}\le\frac{w}{4(w-1)}\le\frac12.
$$
It is zero at $s=0,w$ and exactly $1/2$ at $w=2,s=1$. Tied positions are impossible. Skip blocks lacking either label, including width one, and skip remainders. Passing any $n$ chosen eligible blocks costs at most $2^{-n}$ by independence. Passing them all has probability zero.

Countably many pairs and countably many roots of nonzero univariate polynomials over $E$ give a measurable null cover for **all** bad selections, including adaptive ones. The same proof allows any prescribed countable target set. Empty and exhaustive selections give $0,\ell$ respectively, both in $E$ and neither with an inside/outside witness. Over $F$ alone the latter need not be algebraic. No conclusion about normality of $\ell$ follows.

## A2 · Conditional independence

Fix distinct $i_1,\ldots,i_d$, $d\ge1$, and $b$ outside this tuple. Enumerate sufficiently late full blocks in order and distribute cyclically among the $d$ coordinates. In a block assigned to $j$, retain all positions other than those of $i_j,b$ and the unordered pair of vacant positions. Each such record has precisely two equiprobable completions, coded by whether $i_j$ takes the earlier slot. Thus the uniform block law factors as record law times a fair bit. The countable product gives independent fair bit streams independent of all records and all unallocated blocks, as is seen first on finite cylinders. This avoids conditioning by division on an infinite exposure of probability zero.

For fixed records and unallocated data each $W_{i_j}$ is a constant plus the sum of the terms chosen from its own pairs. Each swap changes just that tuple coordinate. Distinct streams for it give distinct binary index sets, hence distinct sums by A1's deterministic estimate. A target fixes at most one stream and has conditional mass at most $2^{-n}$ for every $n$. The conditional joint law is therefore a product of atomless laws. These sums are measurable limits of finite sums.

For $d=1$ a nonzero polynomial has finitely many roots. For larger $d$ write $P=\sum_k P_k(T_1,\ldots,T_{d-1})T_d^k$ and choose one formally nonzero coefficient. By induction its vanishing has conditional probability zero, hence so does simultaneous vanishing of all coefficients. If just the leading coefficient disappears, any remaining nonzero specialization still has finitely many roots, including none for a nonzero constant. Integrate first in the last coordinate, then the others, then the exposure. Countably many tuples and nonzero polynomials over $E$ suffice. The identity $\sum_i W_i=\ell$ involves infinitely many coordinates, beyond polynomial relations on finite tuples.

**Controls.** Repeating a coordinate gives $T_1-T_2=0$. Using another tuple member as spare can move two coordinates in opposition and fix their sum given the exposure. Using the very same label supplies no bit. Atomless marginals alone allow even the diagonal law.

## A3 · Uniform exclusion of adaptive relations

Write $v_i\in[-H,H]^d\cap\mathbb Z^d$ for the pattern columns, $H,d\ge1$ integers, $X=\sum_i v_iW_i$ and $V=\mathrm{span}_{\mathbb Q}\{v_i-v_0\}$. Work first with a regular zero detected by a difference direction.

### Fixed data and the finite event

Fix a nonzero $P\in E[T_1,\ldots,T_d]$, labels $u\ne v$, and $0\ne z\in\mathbb Z^d$. Only count restrictions with $v_u-v_v=z$. Choose closed bounded rational boxes $B_0\subset\mathrm{int}(B)$ with positive margin $\delta$ in sup norm, and rational $\eta>0$ with $D_zP=\nabla P\cdot z$ of fixed sign and magnitude at least $\eta$ on $B$. This derivative uses the **unnormalized** vector. Take $L\ge1$ bounding $\|\nabla P\|_1$ there. Continuity supplies such fixed boxes about any point with nonzero directional derivative. Their radii need never shrink with the shell.

For every sufficiently late $r$, $w>\max(u,v)$. Every label before $3N$ is below $w$ by monotonicity, including index 1, early shells with no full block and all remainders. For a deterministic list $v_0,\ldots,v_{w-1}$ put $Y=\sum_{m<3N}a_m v_{\lambda(m)}$ over odd slots. Uniformly over completions,
$$
\|X-Y\|_\infty \le H\sum_{j\ge0}a_{3N+2j}
 \le H\frac{2}{3N}3^{-3N}\frac98
 = H B_N,\qquad B_N=\frac{3}{4N}3^{-3N}.
$$
The first omitted slot is $3N$ itself. In Euclidean norm multiply this bound by $\sqrt d$. For $HB_N<\delta$, a zero $X\in B_0$ forces the finite event
$$
Y\in B,\qquad |P(Y)|\le L H B_N,
$$
by the gradient bound on the segment from $X$ to $Y$. This is a cylinder test on the prefix. It makes no choice of a measurable completion. Future block draws are independent of the prefix, but adaptive columns need not be independent of anything.

### One pair, one line, at most one success

The odd slots in $[N,2N)$ end at $2N-1$ and number $(N+1)/2$. The exact number of usable full blocks is
$$
M_r=\left\lfloor\frac{N+1}{2w}\right\rfloor .
$$
Replacing $N+1$ by $N$ already misses a block at $N=3,w=2$. Reveal the prefix through the cut except the orientations of $u,v$ in these $M_r$ blocks. Reveal any block straddling $2N$ in full. The remainder is deterministic. By A2's factorization there are $2^{M_r}$ equally likely strings.

Relative to putting $v$ at both pair slots as a reference, each pair adds $z$ times the weight at the position of $u$. Hence $Y=Y_*+tz$ with $t$ a binary subsum of these slots. Different strings give a first mismatch at $m<2N$, and all subsequent differences together cost at most $a_m/8$. Thus
$$
|t-t'|\ge 7a_m/8 > G_N,\qquad G_N=\frac{7}{8N}3^{-2N}.
$$
Two candidates passing the finite test both belong to $B$. Convexity keeps their entire segment there, even if their possible future completions differ. Other orientations may exit $B$ and are discarded. Using different moving pairs or comparing different restrictions could lose collinearity. For this fixed test the one-variable mean value theorem gives
$$
|P(Y)-P(Y')|\ge\eta |t-t'|>\eta G_N,\qquad
\frac{\eta G_N}{2LHB_N}=\frac{7\eta}{12LH}3^N\longrightarrow\infty .
$$
Two successes would give a difference at most $2LHB_N$, impossible for **all** sufficiently large $r$. The unvaried stretch through $3N$ gives the exponential factor. If the moving slots went up to the truncation cut, this comparison would no longer give an unbounded ratio.

### Summability, singularities and order of choices

For a fixed restriction the conditional and hence unconditional probability is at most $2^{-M_r}$. Only now take the union over all eligible restrictions. Its probability is at most
$$
\exp\left(dw_r\log(2H+1)-(\log 2) M_r\right).
$$
Here $M_r\sim N/(2w_r)$ and $w_r=O(r)=O(\log N)$, so the exponent is eventually at most $-cN/w_r$ for an absolute $c>0$ once the other data are fixed. This is summable in $r$ since $N=3^r$. Even $w_r=o(\sqrt N)$ suffices with the same monotonicity and eventual coverage. The first Borel–Cantelli bound excludes infinitely many successes, without independence between shells. A true localized zero would give successes in every sufficiently late shell. Take the countable intersection over $d,H,P,u,v,z$, boxes and $\eta$.

On this event suppose a full-rank tuple admits a relation. Choose one of least total degree. It is nonconstant, so in characteristic zero some formal partial is nonzero. Its smaller degree forces its value at $X$ to be nonzero. A nonzero real gradient cannot annihilate differences spanning $\mathbb Q^d$ since a rational basis is also a real basis. Some $z=v_u-v_0$ detects it. Even an arbitrarily large witness label is a finite integer, hence covered eventually. The relation, direction and boxes belong to the countable list already handled. This contradicts the exclusion above. This argument avoids assuming an arbitrary relation is regular, for example a square would be singular at its zeros.

### Lower ranks and the relation ideal

Let $k=\dim_{\mathbb Q}V$. Absolute convergence and closedness of the finite-dimensional real span give $X\in\mathcal A=\ell v_0+V_{\mathbb R}$. Choose $k$ coordinate indices $I$ giving an invertible minor of a rational basis matrix for $V$. Write $J$ for the other indices. Rational elimination gives a matrix $R$ such that
$$
X_J=R X_I+\ell b,\qquad b=(v_0)_J-R(v_0)_I .
$$
The projected tuple has full difference rank $k$, hence is algebraically independent over $E$ by the same event. There are only finitely many projections for fixed $d$. For $k=0$ the free tuple is empty and $X=\ell v_0$. Thus $\mathrm{trdeg}_E E(X)=k$. Substitution of the displayed equations in any polynomial over $E$ leaves a polynomial in the free variables, which vanishes at $X_I$ only if identically zero. Subtracting the substituted polynomial gives a sum of multiples of the coordinate equations by telescoping. The entire relation ideal over $E$ is therefore generated by $T_J-RT_I-\ell b$, also for adaptive patterns. Equivalently, vanishing is identical vanishing on $\mathcal A$. This is the algebraic interface for an affine-space test in B. It supplies no digit statistics and uses no conclusion of B.

Over the original $F$ the ideal is the contraction to $F[T]$. If $b=0$ (equivalently $v_0\in V$), the transcendence degree is still $k$. Otherwise a nonzero entry recovers $\ell$ from $X$ and $F(X)=F(\ell,X_I)$, so the transcendence degree is $k+\mathrm{trdeg}_F F(\ell)$. In particular merely having $\ell\notin F$ does not imply an extra degree if $\ell$ is algebraic over $F$. A nonzero constant scalar pattern exposes exactly this distinction.

**Binary controls.** Two nonconstant indicators whose columns occupy at most two corners of the unit square must be equal or complementary, since both coordinates vary. Three distinct corners already span affinely. Distinct noncomplements therefore give rank two. Complements have rank one with sole generator $T_1+T_2-\ell$ over $E$. A disjoint exhaustive family of $d$ **nonempty** sets has precisely the unit columns, rank $d-1$ and sole generator $\sum_j T_j-\ell$, including $d=1$. Empty parts would introduce zero coordinates. If a label is left out, the extra zero column gives full rank for disjoint nonempty sets. The exhaustive transcendence degree over a smaller field follows the preceding field calculation.

## A4 · Perfect independent family

Fix a bijection from finite binary strings (including the empty string) to labels. For $p\in\{0,1\}^{\mathbb N}$ let $S_p$ consist of the labels of all its prefixes. It includes the root and misses a first-level node. For $d$ distinct paths choose a depth $n$ beyond all pairwise divergences with $2^n>d$. At that depth the $d$ selected prefixes give all unit columns and an unused node gives zero. Differences span dimension $d$ regardless of which label is zero. A3 applies simultaneously to every finite family, and LS-29 gives absolute normality of each sum.

The map $p\mapsto\sum_{i\in S_p}W_i$ is injective since distinct selections differ on a nonempty class and binary subsums are unique. Agreement through depth $n$ bounds the difference by the entire mass of labels at greater depths. This tends to zero uniformly by $\sum_iW_i=\ell$ and exhaustion by finite levels. Thus the continuous injection from compact Cantor space into the Hausdorff real line is a homeomorphism onto its image. The image is compact, perfect and of cardinality continuum.

**Scope.** A generic perfect set avoiding polynomial equations would not itself realize the points by one partition of these particular odd Taylor terms. Likewise, a null set for each fixed pattern would leave adaptive choices uncovered. Here the finite restriction count supplies that extra uniformity. The proof gives existence with probability one, no computable choice of a good partition, no independence claim for arbitrary translated sums and no priority claim. There is no outstanding proof gap within the stated scope given the inherited normality result.

## Hail receipt · Finite certificate

Independent Python enumeration, exact integers and fractions, no random sampling. Finite checks prove finite facts only. The mask loop exhausts widths 2 through 6 for one ordered pair by symmetry. The two-block control compares a common outside spare with swapping the two tuple members against each other in both blocks. It also checks a repeated coordinate. Block counts include widths greater than the shell length. Orientation enumeration fixes columns $e_1,e_2,0,\ldots$, earlier widths one and identity placements on revealed later blocks. It exhausts unordered positions of the moving pair and all bits for the indicated widths, collapsing permutations of equal zero columns. For $f(x,y)=3x+x^2+y^2$ on the unit square, $D_{(1,-1)}f\ge1$ and $\|\nabla f\|_1\le7$. Each attained center is tested with radius $7B_N$ and all pair gaps are compared with twice that radius. The tail sum tested stops before $9N$. The path loop checks every nonempty subset of eight distinct depth-three prefixes continued by zero, using nodes through depth four.

Sent the following Python block (ASCII, LF, final newline) on standard input via `ssh -o BatchMode=yes hail`. The remote shell command and exact output follow. The temporary directory was removed and its absence checked.

~~~python
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from collections import Counter

def a(m):
    return Q(2, m*3**m)

cases = fibres = 0
for w in range(2, 7):
    perms = list(permutations(range(w)))  # positions indexed by label
    counts = Counter((tuple(sorted(p[:2])), p[2:]) for p in perms)
    assert set(counts.values()) == {2}
    fibres += len(counts)
    for mask in product(range(2), repeat=w):
        s = sum(mask)
        hit = sum(mask[p[0]]*(1-mask[p[1]]) for p in perms)
        assert Q(hit,len(perms)) == Q(s*(w-s),w*(w-1)) <= Q(1,2)
        cases += 1
print("masks",cases,"unordered fibres",fibres)

# Two blocks starting at 9, tuple (0,1), spare 2, unused 3.
def swaps(i, spare):
    p = list(range(4))
    yield tuple(p)
    p[i],p[spare] = p[spare],p[i]
    yield tuple(p)
def support(spare):
    return {tuple(a(9+2*p[i])+a(17+2*q[i]) for i in (0,1))
            for p,q in product(swaps(0,spare),swaps(1,spare if spare==2 else 0))}
def sizes(S):
    return len(S),len(set(x for x,y in S))*len(set(y for x,y in S))
assert sizes(support(2)) == (4,4) and sizes(support(1)) == (4,16)
assert sizes({(x,x) for x,y in support(2)}) == (2,4)
print("support vs product",sizes(support(2)),sizes(support(1)))

grids = 0
for r in range(1,7):
    N = 3**r
    slots = range(N,3*N,2)
    for w in range(1,N+3):
        blocks = [slots[j:j+w] for j in range(0,N-w+1,w)]
        assert sum(b[-1]<2*N for b in blocks) == (N+1)//(2*w)
        grids += 1
print("block grids",grids)

def f(x,y):
    return 3*x+x*x+y*y

tests = strings = pairs = 0
for N in (3,9,27):
    B = Q(3,4*N*3**(3*N))
    G = Q(7,8*N*3**(2*N))
    assert sum(a(m) for m in range(3*N,9*N,2)) < B
    assert G/(14*B) == Q(3**N,12) > 1
    for w in range(2,min(5,(N+1)//2)+1):
        M = (N+1)//(2*w)
        # e1,e2 for labels 0,1, zero otherwise. Earlier widths 1.
        x0 = sum(a(m) for m in range(1,N,2))
        y0 = Q(0)
        for k in range(M*w,N):
            if k%w == 0:
                x0 += a(N+2*k)
            if k%w == 1:
                y0 += a(N+2*k)
        choices = [list(combinations(range(N+2*j*w,N+2*(j+1)*w,2),2))
                   for j in range(M)]
        for skeleton in product(*choices):
            T = []
            for bits in product(range(2),repeat=M):
                U = {b[t] for b,t in zip(skeleton,bits)}
                V = {b[1-t] for b,t in zip(skeleton,bits)}
                x,y = x0+sum(map(a,U)),y0+sum(map(a,V))
                assert 0 <= x <= 1 and 0 <= y <= 1
                T.append((U,x,y,f(x,y)))
            for (U,x,y,h),(V,X,Y,k) in combinations(T,2):
                m = min(U^V)
                assert x-X == Y-y and abs(x-X) >= 7*a(m)/8 > G
                assert abs(h-k) >= abs(x-X) > 14*B
                pairs += 1
            for *_,c in T:
                assert sum(abs(h-c)<=7*B for *_,h in T) == 1
            tests += 1
            strings += len(T)
print("skeletons",tests,"strings",strings,"pairs",pairs)

def rank(cols):
    pivot = {}
    for col in cols:
        row = [Q(x-y) for x,y in zip(col,cols[0])]
        for j,t in enumerate(row):
            if t:
                if j not in pivot:
                    pivot[j] = [x/t for x in row]
                    break
                row = [x-t*y for x,y in zip(row,pivot[j])]
    return len(pivot)

assert rank([(1,1),(1,1)]) == 0
assert rank([(0,0),(1,1)]) == rank([(1,0),(0,1)]) == 1
assert rank([(0,0),(1,0),(0,1)]) == 2
leaves = [''.join(p)+'0' for p in product('01',repeat=3)]
nodes = [''.join(p) for n in range(5) for p in product('01',repeat=n)]
families = 0
for d in range(1,9):
    for paths in combinations(leaves,d):
        cols = [tuple(int(p.startswith(b)) for p in paths) for b in nodes]
        assert rank(cols) == d
        units = [tuple(int(i==j) for i in range(d)) for j in range(d)]
        assert rank(units) == d-1
        families += 1
print("path families",families,"PASS")
~~~

~~~sh
set -eu; t=$(mktemp -d /tmp/p82A.XXXXXXXX); cd $t; trap 'cd /tmp; rmdir $t' EXIT; hostname; python3 -V; tr -d '\r' > check.py; trap 'rm -f check.py; cd /tmp; rmdir $t' EXIT; sha256sum check.py; python3 -I -B check.py; rm check.py; cd /tmp; rmdir $t; trap - EXIT; test ! -e $t; echo cleanup-ok
~~~

~~~text
Hail
Python 3.14.4
0f3cab0d2ee5138350f6badd065403ca4a7a5142ecdc1c59689752fb1a51bb9d  check.py
masks 124 unordered fibres 436
support vs product (4, 4) (4, 16)
block grids 1104
skeletons 419 strings 3596 pairs 24522
path families 255 PASS
cleanup-ok
~~~
