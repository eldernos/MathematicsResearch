# Phase 86 · D · Independent mathematical review of the equal-rate theorem

*AI review by Claude Opus 5.6 (Anthropic) of [notes/phase86/Mixed/README.md](../../notes/phase86/Mixed/README.md) and [Interface.md](../../notes/phase86/Mixed/Interface.md). **Cross-model review is not independent human peer review.** I read the proof before re-deriving each step, so this is not a blind reconstruction. Finite checks certify finite instances only. No benchmark status changes.*

| Item | Value |
| --- | --- |
| Reviewed commit | `c322301126ba16509fbbe8bf44abfe3f0d421d71` |
| Builder commit | `adb90c3e09dad01d3621eee6c5a2ccf1c63160fb` |
| `notes/phase86/Mixed` tree at both | `f8b9a35e771a1d9696f97fd605f1718ee2175c28`, identical |
| Read | AGENTS.md, [dispatch](../../docs/phase86-dispatch.md) section D and its challenge rules, [LS-47](../../notes/phase85/Mixed/README.md), the verdicts and comparison sections of [LS-50](../../notes/phase85/Common/README.md), registry entries for LS-05, LS-31, LS-38, LS-42, LS-44, LS-45, GF-271 and GF-288 |
| Not adjudicated | Bit cost, test coverage and surrogate precision in [Selector.md](../../notes/phase86/Mixed/Selector.md), and the Lean file. Both have separate reviewers |

## 1. Verdict

**ACCEPT WITH MINOR REVISIONS as a paper proof.** I found no failed implication in README §§1–6 for the random theorem. The repairs in §5 concern the wording of the interface and the comparison with earlier results. None changes the theorem.

| # | Claim | Verdict | First unmet hypothesis or defect |
| --- | --- | --- | --- |
| D-1 | Orders 1 and 2 at radix two, separate patterns, every integer base (§1) | Accept | None |
| D-2 | Laurent elimination, collisions and refinement of periods (§2) | Accept | None |
| D-3 | Order-dependent clock, true head, faster tails, frozen prefactor (§3) | Accept | None |
| D-4 | Mesh uniform over shell scalings, permutation sampling, period factor (§4) | Accept | None |
| D-5 | One event for all patterns chosen after sampling (§5) | Accept | None |
| D-6 | Descent, rank, countable field, poles, rational images (§6) | Accept | None |
| D-7 | Constant rows and the exact residual criterion (§§2, 6) | Accept | None. The totals stay open |
| D-8 | Interface for package E | Accept after R1 and R2 | The denominator condition omits the restriction to the affine space |
| D-9 | New relative to LS-47 and LS-50 | Accept within the repository, with R3 | Not a full generalization of either |
| D-10 | Selector gives the same conclusions | **Conditional here** | Its centered estimate at every prefix, which belongs to the separate review |

**Strongest supported statement.** On the cube-root law, fix beforehand a countable real field containing the source totals and a countable set of positive real orders. Almost surely, for every finite list of the allowed sources and all bounded integer columns chosen after the draw, only polynomials over the field that vanish on the affine space vanish at the realized point. Every integer character of a tuple of rational images that is nonconstant on that space has vanishing average along powers of every integer base. In particular the selected logarithm, dilogarithm and trilogarithm at one half are jointly absolutely normal for any three bounded nonconstant patterns.

## 2. Challenges to the proof

### Laurent reduction and collisions

The basis functions on one radix and residue have distinct orders, so in any nonzero combination the least order dominates at infinity. This proves independence on every infinite residue class, over the real numbers as well. A common denominator introduces no new pole, because each basis element is a rational combination of functions regular on the supported slots. Nonintegral packet orders cannot equal the integer orders of the rational functions.

Direct elimination of 1/*m*, *A*₁, *A*₂, *A*₃ gives orders 1, 2, 3, 4 with leading coefficients 1, −1/2, 1/2, −3/2. Thus the ordinary logarithm and all three packets can appear together at radix two. The collision 2*A*₁(*m*) − 3/*m* = −1/(*m*(*m*+1)) is correct and moves that row to order two.

For the logarithm at five and the Machin series, let Δ*c* and Δ*d* be the differences of their patterns at two labels, with character entries *h* and *k*. The two residues give 2*h*Δ*c* + 16*k*Δ*d* and 2*h*Δ*c* − 16*k*Δ*d*. If both vanish for all pairs of labels, each nonzero entry has a constant pattern. The claimed tuple therefore survives at radix five, without using radix 239.

### Equal exponential rate and the true head

Put *b*ⁿ = *q*^(*l*+2*H*+θ+*h*). For a source at (*j*, *d*), its scaled contribution past *l* is

~~~math
O\left(q^{2H+2}N^{s-d}(q/j)^l\right).
~~~

* If *j* > *q*, exponential decay beats *N*^(*s*−*d*), even when *d* < *s*. The lexicographic order with radix first is therefore the right one.
* If *j* = *q* and *d* > *s*, the gain is a fixed power of *N*, while *q*^(2*H*) = *N*^(o(1)) because *K* = o(*r*). This is the essential equal-rate estimate. It would fail for *K* proportional to *r* with a large enough constant.
* These bounds concern increments past the lower cut. The heads through *l*, including faster and higher-order terms, stay in the known phase. The gradient error is O(*q*^(2*H*+1−*N*)), so freezing the slope at *N* − 1 is valid for the whole shell.
* The upper tail is O(*q*^(−*H*)). The rejected starts number O(*h* + *H* + *t*) = o(*N*).

There are exactly *H* odd slots in (*l*, *B*]. Alignment costs at most *w* − 1 of them, and (*M*+1)*w* − 1 ≤ *MK* leaves *M* fresh full blocks. The trailing slots lie above the permitted upper cut. A block straddling *l* is known, and one straddling *u* contributes an independent factor of modulus at most one.

### Nonuniform scalings

The shell factor β = *q*^*h*/*N*^*s* need not converge. All values of βq^θ*v*^(−*s*) lie in [3^(−*s*)/*q*, *q*²], and each integral estimate is uniform on that interval. No limit along shells is needed.

I re-derived the mesh argument. The Dirichlet step gives Δ(1+|*A*|) ≤ (α+4)/√*N*. When |*A*| is large the squared integral is O(*H*). Otherwise *A* log *q* − *s*/*v* has derivative at least *s*/9, so its small set has length at most 18*H*^(−1/2)/*s*, giving O(*H*^(3/2)). Rounding the variable interval and applying Cauchy–Schwarz gives O(*H*^(−1/8)) + o(1). The case *b* = *q*, with *A* = 0, is covered because *s* > 0. The constants deteriorate as *s* tends to zero, and the note correctly claims no uniformity there.

### Arbitrary patterns after sampling

A shell sees only labels below *w*, so a finite alphabet of size *D*₁ has at most *D*₁^*w* restrictions. The estimate is proved for each **deterministic** restriction and then for all of them together. The realized pattern is inserted only afterward and held fixed in every auxiliary completion. It is never treated as an adapted random choice.

The stride gives *B*ₙ₊ₚ − *B*ₙ ≥ 3*H*, so the next lower cut is at least the preceding upper cut. The differences along each progression are therefore martingale differences, also after deterministic rejections. The exponent is of order *N*/*H*, against *w* log *D*₁, so the failure probabilities are summable. Countably many field elements, templates, orders, periods, bases and values of *M* suffice.

The limits are in the right order. For fixed *M* the true shell sum has limsup at most (2/α)(1−1/*p*)^*M*. That sum does not depend on *M*, so *M* may then tend to infinity.

### Derivative separation and sampling

The gap η is chosen after the outcome, from a derivative at the true point. Continuity transfers half of it to the slope at *N* − 1. At least one of the two witness labels then differs from the modal column by η/4. The frequency is fixed throughout the shell, exactly as the mesh statement requires.

The modal column must combine all leading residues, as the note says. Choosing a mode separately on each residue would not leave a common exchangeable set. The second moment formula for the remaining subset is correct, and it gives a loss of at most √(*D*₀/*w*). The other residues contribute at most 1 − 1/*p* + 1/*w*. No probability law is conditioned on the derivative event.

### Descent, rank, fields and poles

The left inverse gives a total lift even where partial sums leave the affine space. Its derivative along a basis column difference is exactly the corresponding coordinate derivative, since *BU* = *I*.

For a least-degree vanishing polynomial, some partial at its first active pair is nonzero of lower degree. It cannot vanish at the point. Cancellation in base two then contradicts the constant phase one. This proves independence **before** the theorem uses nonvanishing denominators or derivatives, so the argument is not circular.

For a rational function in lowest terms, *P*′*Q* = *PQ*′ forces *P* | *P*′ and *Q* | *Q*′, so a variable with zero partial is absent. The splice matches the reciprocal through second derivatives at both joins. Its threshold is chosen below the actual nonzero denominator, so the evaluated function and slope are unchanged.

The countable field must be fixed before the draw, and coefficients from it may be chosen afterward. The field contains the totals of residue-restricted sources, which the refinement of periods needs. No algebraic independence of the totals is used or proved.

### Constant rows

A row with zero column difference contributes its exact multiple of a total and has no witness. If another source remains active, the constant belongs in the known phase. If none remains, the character is the original constant phase. All nonzero multiples of such a row occur, so the residual condition is exactly normality of its value in the given base.

**First unmet hypothesis for the unchanged constants:** a column difference with η > 0. The conditional average of a constant row has modulus one, so §4 gives no estimate. Large proper unions do not repair this, because their onset is not uniform.

## 3. Comparison with LS-47 and LS-50

| Feature | LS-47 | LS-50 | Phase 86 D |
| --- | --- | --- | --- |
| Conclusion | Joint | Marginal for each source | Joint |
| Sources at one radix | Periodic residues with prefactor 1/*m* | One logarithm, or paired Machin at five | Any finite list of strictly proper rational functions and prescribed packet orders |
| Clock | Shift ⌊log_q *N*⌋ | Same | Shift ⌊log_q *N*^*s*⌋ at the first surviving order |
| Mixed radices, periods, nonlinear descent | Yes | Images on each source | Reused from LS-47 |
| Background from a prescribed compact set | Yes | Yes | **No** |
| Schedule | General condition (S), with *K* = o(*r*) for periods | Common schedule | Cube-root law only |

**What is new here.** LS-47 does not imply the pure order-two row. On its clock the normalized frequency gap is of order *N*·*N*^(−2), which tends to zero. The first unmet hypothesis is the fixed lower bound on the frequency. The elimination, the order-dependent clock and the estimate for higher orders at the **same** radix fill that gap. LS-50 has no joint conclusion, so it does not cover the tuple either.

**What is not new.** One shared label across radices, periodic refinement, the Machin pair, sampling by a witness and mode, the martingale union, affine descent and the splice all occur in LS-47 or its antecedents. The note says this fairly.

The other cited antecedents address different questions. LS-05 treats signed orders on sparse multiplicative supports in a specified base, including combinations of orders. GF-271 and GF-288 control denominators of groups, also for several polylogarithm orders. None gives this almost-sure joint theorem. My search of the registry found no earlier entry with the equal-radix joint conclusion. That is a repository comparison only and supports **no literature priority claim**.

At zero background on the cube-root law, D contains the random conclusions of LS-47. It does not contain LS-47's compact backgrounds or its general schedules.

## 4. Finite evidence

**Finite certificate.** On Hail, Python 3.14.4 replayed the builder's checker from the committed blobs in normal and optimized modes, byte for byte. The SHA-256 values match [Checks.md](../../notes/phase86/Mixed/Checks.md).

My separate script below uses no builder code. Its exact parts check the four-term elimination, the subset second moment for all 1 ≤ *d* ≤ *w* with 2 ≤ *w* ≤ 8 on random rational data, and the splice jets.

**Floating-point sampling, not a certificate.** At *N* = 3⁴⁰⁰, with artificial *H* = 48 and *w* = 16, it samples 1,500 observations per case and averages the modulus of one block mean. Random phases would give about 0.222. The correct clocks give 0.218 to 0.227 for orders 1, 2, 3 and the opposed pair at (*q*, *b*) = (2,2), (2,3), (2,10), (5,2). The old order-one clock gives 1.000 on both order-two rows, which is the failure predicted above. This illustrates the clock and proves no asymptotic statement.

## 5. Repairs

* **R1, Interface.** Replace “with nonzero polynomial denominators safe” by “with every denominator nonzero as a polynomial **on the affine space** safe”. For one nonempty proper set the space is all of ℝ³ and the two conditions agree. For several sets they differ. With complementary sets, *L*(*S*) + *L*(*S*ᶜ) − *L* is a nonzero ambient polynomial and vanishes identically on the space. README §2 already has the correct condition.
* **R2, Interface.** “The field generated by rational packet totals” is ambiguous. State that it is the field generated over ℚ by all totals allowed in the deterministic assertion, namely the rational-function sources and the packets of positive rational order, with their radices, periods and residues. This matches README §2.
* **R3, comparison and registration.** Add to README §1 that LS-47 also allows compact backgrounds and more general schedules. A registry relation or summary should limit the improvement to zero background on the cube-root law, and should not call D a full generalization of LS-47 or LS-50.
* **R4, optional.** In README §4 say that the mesh limit is for a fixed source, base, period and *M*. The proof already uses it that way.

## 6. Limits and next open implication

* An order chosen after the draw is outside the theorem unless it lies in the prescribed countable set. The first missing step is a centered estimate simultaneous over uncountably many orders. The corresponding total must also lie in the fixed field.
* Compact backgrounds would need a net added to the union in §5 and the matching schedule condition. LS-47 suggests a route, but D does not claim this extension.
* The remaining steps after the centered estimate hold on a fixed history. They transfer to the selector **if** its separate review confirms that estimate for every required test and prefix. An almost-sure event alone says nothing about one computed stream.
* For the original dyadic total, the open implication is a vanishing average for the unchanged constant row at every nonzero integer frequency. This work gives no progress on that estimate.

## 7. Replay

Extract the script into `dcheck.py` and run it on Hail with `python3 -I -B dcheck.py`. It took about ten seconds with eight processes.

~~~python
"""Independent finite controls for the Phase 86 Mixed review. Exact unless marked float."""
from fractions import Fraction as F
from itertools import combinations
from decimal import Decimal, getcontext
import cmath, math, random

def need(c, m):
    if not c: raise ValueError(m)

# 1. Laurent elimination in y=1/m, for functions m^-s and (m+1)^-s.
T = 14
def inv(s): return [F(int(i == s)) for i in range(T)]
def shifted(s):  # y^s (1+y)^-s
    out = [F(0)]*T
    for j in range(T-s): out[s+j] = F((-1)**j*math.comb(s+j-1, j))
    return out
def A(s): return [a+b/2 for a, b in zip(inv(s), shifted(s))]
def echelon(rows):
    basis = {}
    for r in rows:
        r = r[:]
        for o in range(T):
            if r[o] == 0: continue
            if o in basis:
                c = r[o]/basis[o][o]
                r = [x-c*y for x, y in zip(r, basis[o])]
            else:
                basis[o] = r; break
        else: raise ValueError("dependent to the retained order")
    return basis
B = echelon([inv(1), A(1), A(2), A(3)])
need(sorted(B) == [1, 2, 3, 4], "orders")
print("orders of 1/m, A1, A2, A3 after elimination", {o: str(B[o][o]) for o in sorted(B)})

# 2. Exact first and second moments of a uniform d-subset with one marked slot.
random.seed(86); cases = 0
for w in range(2, 9):
    for d in range(1, w+1):
        z = [(F(random.randint(-9, 9)), F(random.randint(-9, 9))) for _ in range(w)]
        mu = [sum(c)/w for c in zip(*z)]; m2 = mu[0]**2+mu[1]**2
        e2 = sum(a*a+b*b for a, b in z)/w      # replaces the unit modulus
        S = list(combinations(z, d))
        got = sum(sum(sum(c)**2 for c in zip(*s)) for s in S)/F(d*d*len(S))
        need(got == m2+F(w-d, d*(w-1))*(e2-m2), "subset moment"); cases += 1
print("subset moments", cases)

# 3. Splice jets, values and two derivatives at the join.
for a in [F(1), F(1, 8), F(3, 7)]:
    for e in (1, -1):
        z = F(e)
        need((3*z-3*z**3+z**5)/a == 1/(e*a), "value")
        need((3-9*z*z+5*z**4)/a**2 == -1/a**2, "slope")
        need((-18*z+20*z**3)/a**3 == 2/(e*a)**3, "curvature")
print("splice jets ok")

# 4. Clock test at N=3^400 (float only in the last cosine and in the mean).
getcontext().prec = 320
N, H, w = 3**400, 48, 16
def ilog(q, z):
    k = int(Decimal(z).ln()/Decimal(q).ln())
    while q**(k+1) <= z: k += 1
    while q**k > z: k -= 1
    return k
def mean(q, b, order, R, clock, res=None, p=1, trials=1500):
    al = Decimal(b).ln()/Decimal(q).ln(); h = ilog(q, N**clock); tot = 0.; lq = Decimal(q).ln()
    lo, hi = int(Decimal(N)/al)+10**6, int(3*Decimal(N)/al)-10**6
    for _ in range(trials):
        n = random.randrange(lo, hi); x = al*n
        Bc = 2*(int((x-h)/2)); l = Bc-2*H
        j = (l+1-N)//2; start = N+2*(-(-j//w))*w
        need(l >= N and start > l and start+2*(w-1) < Bc, "block fit")
        base = ((x-start)*lq).exp()        # q^(x-start)
        s = 0j
        for i in range(w):
            m = start+2*i
            if res is not None and (m-1)//2 % p != res: continue
            num, den = R(m)
            t = base*Decimal(num)/(Decimal(den)*Decimal(q)**(2*i))
            s += cmath.exp(2j*math.pi*float(t % 1))
        tot += abs(s)/w
    return tot/trials
one = lambda m: (3*m+2, 2*m*(m+1))
two = lambda m: (2*(m+1)**2+m*m, 2*m*m*(m+1)**2)
three = lambda m: (2*(m+1)**3+m**3, 2*m**3*(m+1)**3)
opp = lambda m: (1, m*(m+1))
JOBS = [(q, b, s, f, c, None, 1) for q, b in [(2, 2), (2, 3), (2, 10), (5, 2)]
        for s, f, c in [(1, one, 1), (2, two, 2), (3, three, 3), (2, opp, 2)]]
JOBS += [(2, 3, 2, two, 1, None, 1), (2, 3, 2, opp, 1, None, 1), (2, 3, 2, two, 2, 1, 4)]
def run(k):
    random.seed(1000+k)
    return mean(*JOBS[k])
if __name__ == "__main__":
    from multiprocessing import get_context
    with get_context("fork").Pool(8) as pool:
        v = ["%.3f" % t for t in pool.map(run, range(len(JOBS)), 1)]
    print("float block means, N=3^400 H=48 w=16, random size about 0.222")
    for i in range(4):
        print(" q,b", JOBS[4*i][:2], "orders 1,2,3, opposed pair", *v[4*i:4*i+4])
    print(" clock 1 used on order 2 and on opposed pair", *v[16:18])
    print(" one residue of 4", v[18])
~~~

Output, SHA-256 of the script e759174f895f6927e607cf221930b5235bd472b54b6142ddd5dddcd6db22fbd0:

~~~text
orders of 1/m, A1, A2, A3 after elimination {1: '1', 2: '-1/2', 3: '1/2', 4: '-3/2'}
subset moments 35
splice jets ok
float block means, N=3^400 H=48 w=16, random size about 0.222
 q,b (2, 2) orders 1,2,3, opposed pair 0.222 0.223 0.225 0.223
 q,b (2, 3) orders 1,2,3, opposed pair 0.227 0.224 0.221 0.224
 q,b (2, 10) orders 1,2,3, opposed pair 0.223 0.223 0.221 0.226
 q,b (5, 2) orders 1,2,3, opposed pair 0.221 0.220 0.218 0.221
 clock 1 used on order 2 and on opposed pair 1.000 1.000
 one residue of 4 0.111
~~~
