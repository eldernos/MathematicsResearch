# Phase 88 F · Independent proof audit

**Verdict.** The theorem is proved as written for the new partition. Fix the one stream emitted by [the guarded selector](../../notes/phase88/Measures/selector.py) before specifying any row. If $a_m=2/(m3^m)$ on positive odd slots and $c$ is any nonzero finitely supported integer row, then $X_c=\sum_m c_{\lambda(m)}a_m$ has irrationality exponent two. For every rational $\varepsilon>0$ a threshold depending on $c,\varepsilon$ is computable, above which $|X_c-p/q|>q^{-2-\varepsilon}$ for every integer $p$, including unreduced presentations. Nonconstant rational affine forms in finitely many new class sums inherit the bound. The same stream retains the zero-background LS-44 bounded-column theorem and the stated polynomial bit bounds. F1, a finite ordinary exponent for the original LS-44 $W_0$, remains open here.

Reviewed commit `d0617ef1e2ada7ab69c714e9df6b17eef7fb778e`, tree `5d4eeaf439b45faff198945272f4ccb544324e82`. All [Measures files](../../notes/phase88/Measures/README.md) at this pin are from `2fb6c9bab8f5baf72cad67a7139e5db599588532`. The audit follows [dispatch F](../../docs/phase88-dispatch.md#f--an-ordinary-irrationality-measure-for-a-fixed-constructed-number). This is a separate AI review. Cross-model review is not independent human peer review.

| Obligation | Disposition |
| --- | --- |
| Signed guard and exact search | Passed. Closed endpoints, both presence cases and integer rows of arbitrary fixed height are covered. |
| Simultaneous scheduling and exponent | Passed. Attendance is eventual for each fixed row, and the onset uses only the schedule and rational arithmetic. |
| Greedy potential on the modified past | Passed. Exact uniform forecasts on the current prefix give the inherited estimate with the forced-step surcharge. |
| Mean restoration and descent | Passed using LS-44 §§5–7 at zero background. Joint character conclusions have the stated nonconstancy hypothesis. |
| Bit bounds and stream identity | Passed with the clarifications below. The finite earliest difference was replayed directly. |
| Old LS-44 stream | Restricted and all-height bounds pass on their respective domains. A finite exponent is open. |
| Prior comparison | The named precedents support the comparison. No global priority claim is assessed. |

## Exact rational separation

Write $H=\max_i|c_i|$. The length check guarantees both a nonzero coefficient and a padded zero among the current labels. Hence some $c_v$ differs from $c_0$, even if $c_0=0$ or the row has mixed signs. The two full permutations have identical contributions after the first two slots and their block sums differ in modulus by $|c_0-c_v|(a_m-a_{m+2})>8a_m/9$. The remainder of the infinite signed sum, including later shells and their remainders, is bounded by $R=(9H/8)a_{m+2w}$ in modulus. Thus $2R<a_m/4$ under $H\le9^{w-1}$. Each candidate interval lies in the full envelope centered at the exact prefix $S$. Their gap exceeds $a_m/2$. This uses the tail **after the whole block**. The width-four row $(729,728,-729)$ checks the relevant failure mode. Its first two coefficients differ by one, but a tail radius charged immediately after those two entries can erase the gap.

The closed full envelope enlarged by $g=a_m/4$ has length $(9H/4+1/2)a_m<16Ha_m$. Distinct reduced fractions with denominators at most $Q_m=\lfloor(16Ha_m)^{-1/2}\rfloor$ have spacing at least $1/Q_m^2$ when $Q_m\ge1$. The cap-zero case is vacuous. A fraction outside the enlargement is strictly farther than $g$ from either candidate. If there is a hit, the gap above shows that the two closed $g$-neighborhoods are disjoint, so choosing the farther box gives strict distance greater than $g$. Reducing an arbitrary $p/q$ can only decrease its denominator.

I checked the inversion in `simplest` against the denominator objective. With no integer in the interval, both endpoints have common floor $k$ and strictly positive fractional parts. Inversion reverses the endpoints and sends the smaller parts above one. In every subsequent interval a contained integer $\lceil L\rceil$ minimizes the positive numerator as well as the denominator because $p\ge Lq\ge L$. A reduced inner pair $(A,B)$ maps to $(kA+B,A)$ with gcd one. At all positive levels both objectives are preserved by coordinatewise monotonicity. An initial signed $k$ still preserves minimization of the denominator $A$. Each endpoint follows its own finite Euclidean descent, so singleton rationals and closed endpoints are covered. The expression `isqrt(limit.numerator // limit.denominator)` takes exactly the floor of the square root. The code's sanity check uses `< guard`. The proved invariant is strict and permits tightening the check to `<= guard` as a diagnostic.

Fix one encoding index $i$ of $c$ after removing trailing zeros. The coding need only be surjective. For example $(1)$ has index zero and also a positive index. Use the subsequence belonging to the chosen index and ignore other occurrences. Put $P=2^{i+1}$. Its mesh indices are spaced by $P$, the first is $P/2-1$, and the last is at least $r-P$ when $r\ge P$. The start corresponding to mesh index $j$ is

$$
m=N+2w\lfloor j\lfloor N/w\rfloor/r\rfloor.
$$

The two floors account for a downward deviation of less than $4w$ from $N+2Nj/r$. Since $B\ge r$, the ranks are distinct. Across two consecutive shells the gap is at most $2NP/r+4w+3NP/(r+1)$, using the last index in shell $r$ and the first in shell $r+1$. This also bounds the within-shell case. Because $4w\le N/r$ and $m\ge N$, consecutive starts satisfy $m'/m\le1+6P/r$. Arrival of the zero padding and the height budget follows from the cube cutoff in Measures §2. Both tests persist.

For $q>Q_{m_*}$ use the first succeeding cap $Q_{m'}\ge q$ and its predecessor $m$ in the fixed subsequence. Since $q$ is an integer, $q>Q_m$ gives $a_m>1/(16Hq^2)$ even when the real-valued cap is nonintegral. Set $t=m'/m$ and $\delta=6P/r$. For $m$ in the indicated range, $\log t\le(t-1)\log(m/2)$, so $\log(1/a_{m'})\le t\log(1/a_m)$ and $a_{m'}\ge a_m^{1+\delta}$. The later guard yields

$$
 |X_c-p/q|>\frac{q^{-2-2\delta}}{4(16H)^2}\qquad(\delta\le1).
$$

At $r\ge24P/\varepsilon$ this gives the claimed exponent after requiring $q\ge[4(16H)^2]^{\lceil2/\varepsilon\rceil}$ as well. Compute $r_*$ with integer comparisons, including the smallest $k$ with $9^k\ge H$, and compute $m_*$ and its cap without running the selector. The onset is effective and can be very large. Also $q\le Q_{m'}$ and $m'<3^{r+2}$ give $r>\log_3\log_3 q-2$ for the stated refined error exponent. The strict guard at arbitrarily large caps implies irrationality. Dirichlet supplies exponent at least two. For rational affine changes the inverse takes $p/q$ to an integer numerator over a fixed integer multiple of $q$, after adjusting the sign if needed. The unreduced bound and a smaller positive exponent overhead absorb the fixed factors. This gives a row-by-row onset, with exponent statements limited to finite affine forms.

## The potential on the history actually emitted

The unreserved branch calls `scores(r, True, past, node)` with `node` including earlier forced choices in that shell. All older choices, including fixed remainder labels, are already in `past`. At a forced step the prefix sum includes both arrays in slot order. The shell-$2$ exception uses Early's width three and forces the label-1 row in its first complete block. From $r=216$ the per-shell partition into complete blocks and the fixed remainder are LS-44's. The extra columns in Early's test list at widths below three retain the earlier labels that the old width-one past did not have.

For clarity, fix a shell and its actual older history. The auxiliary uniform product measure gives every current permutation positive probability. At a current prefix of length $j$, define the two same-history means

$$
M_{j,n}=\mathbb E[Z_n\mid\mathcal F_j],\qquad A_n=\mathbb E[Z_n\mid\mathcal F_{s_n}].
$$

The code implements the forecast contribution as zero for $j\le s_n$, and $M_{\min(j,t_n),n}-A_n$ otherwise. This follows by the tower law for the centered variable and measurability of $A_n$ past $s_n$. In particular the lower-field recomputation takes `trial[:s]` and enumerates **all** suffixes through $t_n$, including previously forced blocks to the right of $s_n$. Preserving the actual history up to $s_n$ and forgetting choices after $s_n$ in that average are both required. The argument includes $s_n=t_n$ and current blocks made known in full by disclosure at their first slot. No retained upper cut reaches a current remainder.

One block changes a forecast only when $l_n<m_j\le u_n$. The cut geometry bounds the number of such starts by $8K$ per test, including any grid prefix. At the first affected block the old mean is the lower-field mean. At all affected blocks the increment is a difference of two means of $Z_n$, of modulus at most 4. Thus a vector increment has norm at most $d_*=32K\sqrt{T'}$. At any admissible prefix, including a forced one, the parent vector is the average of the uniform children. Expansion of the squared norm removes the cross term on averaging. The least-score child has squared norm at most $V^2+d_*^2$, while any forced child has norm at most $V+d_*$. Starting at zero gives $V\le d_*(\sqrt{g_0}+f_0)$ by induction, where $g_0,f_0$ count the two types of steps. In addition to the ordinary greedy term this charges $32K r\sqrt{T'}/N$. With $5120 T'Kr^2<N$ the latter is below $1/(4r)$ by $16Kr^2\le5N$. Off-grid interpolation and the rounding error give the other terms in Measures §3, keeping the total below $2/r$ for every retained prefix from shell 216. Recomputing the forecasts on each prefix accounts for earlier changes in the uncentered phases.

The remaining dependency is [LS-44 §§5–7](../../notes/phase85/Efficient/README.md#5-restoring-the-true-means). Its actual hypotheses pass. For a fixed regularized test with a positive final directional gap, the shell-start point approaches the final one by a history-independent tail bound. That retains the gap for the frozen slope. Linearization uses the exact intercept at the lower cut, and the full fresh block to the right of it is uniform under the auxiliary average. The modulus bound for interchanging the modal column and a witness is independent of the value of that intercept. The real-frequency mesh then bounds the sum across retained starts uniformly for the shell's common frequency. This restoration uses no uniformity of the mass of the **selected** later choices. Every fixed test with its witnesses eventually enters the exhaustive restrictions of bounded integer columns, even for columns chosen after the stream. Summing the resulting prefix bounds and applying Weyl gives the regular-point result used by the polynomial descent. The affine restriction and each valid denominator are handled by that descent. For a joint torus conclusion on the full torus, require every nonzero integer character of the proposed tuple to be nonconstant on its affine domain. For example, two copies of the same normal value fail that hypothesis.

## Cost, old stream and previous methods

- **Cost.** For a fixed shell, enumeration uses $N^{o(1)}$ tests and at most $(w!)^8$ completions per local mean. The LS-44 bound $N^{7+o(1)}$ time and $N^{2+o(1)}$ space therefore survives, including the finite wider test list at width two. Even the reference's stored list of cuts costs only $N^{2+o(1)}$ bits. Exact scores have a common denominator dividing $D^2(w!)^{16}$ before the code scales out $D^2$. For guards, the reduced prefix and both candidate sums have denominators dividing $3^{3N}\operatorname{lcm}(1,\ldots,3N)$ before the fixed factors in the margins. The block adds up to $w$ slot weights, so replace “a bounded number” in Measures §4 with “all $w$ weights of the disclosed block, plus the envelope and tail weights.” These denominators still divide the common modulus through the same cutoff. Hence the intervals have $O(N)$-bit numerators and denominators. A Euclidean search with $O(N)$ steps and schoolbook quadratic operations and storing all shifts fits the claimed workspace. Even the loose $O(rN^6+rN^5\log N)$ guard time fits the shell budget. A cold history through numeric slot $m$ and absolute approximation to $2^{-n}$ have the specified bounds in $m$ and $n$, respectively, for fixed form in the precision claim. In the binary input length of $m$, the bound can be exponential.
- **Original $W_0$.** [LS-65](../../notes/phase87/Separation/Linear.md#1-statement-and-numerical-choices) applies on both shells when $a\ge3^{1728}$ and $u\le r$ for $q=3^a u$, $3^r\le a<3^{r+1}$. At $K=12$ the bound $120(K+1)^3\le3^K$ already holds and persists. If a start interval of length $L_r=\lceil128N/r\rceil$ crosses the right edge, delaying to $3N$ costs fewer than $L_r$ shifts. The threshold therefore follows with $L_r+L_{r+1}+2\le512a/r+4$. The signed-template parameters likewise admit the stated $t\le c(\log r)^{3/2}$ for the binary length of $u$ and a sufficiently small constant. The two near-first-power statements concern these restricted denominator sequences. All denominators are covered by the much weaker LS-65 application to $qW_0$, with $H=q$ and numeral $p$ tested afterwards. The bit budget $3\cdot3^{2^{O(t^{2/3})}}$ for $t=\operatorname{bl}(q)$ is a precision exponent in the power of two. The ordinary-exponent deadline would require a first escape by $O(\log q)$ shifts and shell index $O(\log\log q)$. Off-radix primes have $a=0$, and the projection and the signed templates do not admit those growing heights by that deadline.
- **Grid and late birth.** The rational enclosure gives the exact ceiling/floor test without enumerating numerators. Its eventual success at a fixed $q$ gives no deadline uniform in $q$. The $70/101$ example tests consecutive actual LS-44 cuts. These enclosures are nested, so simultaneous checking of their intervals is just the finer check. At actual shell starts the first block is lexicographic identity because it belongs to every retained lower disclosure. The last included term $2/3^{m+r}$ at $m=3^r$ has strictly larger denominator valuation than the earlier terms, forcing $v_3(D_m)=m+r$. The next occurrence lies at or before $m+4w-2$. This verifies the tail-versus-lattice obstruction for primes $q>\max(m,3^{4w})$ and leaves the actual signed residual $pD_m-qA_m$ open. [LS-66 §5](../../notes/phase87/Separation/Dominance.md#5-actual-selectors-and-replay) verifies the early exact numerator and denominator $12512666/12081707949465$ with its first post-cut contribution in shell 216. For the original selector arbitrarily late births preclude a positive separation uniform in the label at $q=1$. The main theorem of Becher–Heiber–Slaman supplies a computable absolutely normal number of infinite exponent. [Primary text, §1](https://math.berkeley.edu/~slaman/papers/liouville.pdf#page=1)
- **Prior methods.** Phase 86 LS-54 uses derivative descent and Fourier tests for effective expression nonvanishing, with dependence on the integer height. LS-65 improves the linear admission and ternary cutoff and LS-66 gives exact dominance and guard costs. Both Phase 87 methods give effective separation without an ordinary finite exponent for old $W_0$. The cap-two [GF-94](../../notes/phase30/arithmetic-applications.md#f5-computable-selection-at-continued-fraction-cap-two) and [GF-101](../../notes/phase31/cap-two-fields.md) constructions give computable badly approximable generators and normality of the specified algebraic images, using nonaffine analytic IFS Fourier decay. Their cap concerns the generators. Queffélec–Ramaré already obtain absolutely normal points with bounded partial quotients in their dimension range. Here the new claim is an effective exponent for every fixed nonzero finite linear form in one deterministic partition of the specified odd-logarithm series, alongside its bounded-column normality property. [Queffélec–Ramaré, Thm. 1.4 and Cor. 7.5, pp. 337 and 354](https://doi.org/10.5169/seals-66692) · [Baker–Banaji, Thm. 1.2, p. 212](https://d-nb.info/1368821251/34#page=4)

For F1 the first remaining implication is a signed residual bound on actual LS-44 prefixes near $C\log q$, allowing off-radix primes and other large cofactors. The grid example and the denominator-only obstruction delimit that question. For the guarded stream, badly approximable bounds and exponents for infinite bounded rows or nonlinear images remain outside the proof.

## Isolated Hail replay

I exported the four inputs at the reviewed pin with `git -c core.autocrlf=false archive` and extracted them in a new Hail temporary directory. A first archive with the Windows default translated three reviewed LF blobs and the Early dependency to CRLF, so the literal comparison failed on byte 38. The corrected archive reproduced the 566 LF bytes of `expected.txt`. The Early dependency hash in [Replay.md](../../notes/phase88/Measures/Replay.md) is the **CRLF** hash, also reproduced by the first archive. Use `ce269a0b21f8c47cc87c1fedfcb30888a1333caf4ac60a3bdf78603fd06120dc` for that pinned **LF** blob. The commit named “Base commit” in Replay.md is the parent of the Measures implementation. Cite the implementation or reviewed commit as the source pin for the Measures blobs, and specify LF input for the byte comparison.

On Python 3.14.4 the existing checker exited 0 in both modes, and its rejected-greedy control exited 1 in both modes with the expected failure message. The guarded selector and the original Early CLI each exited 0 and gave the same output under ordinary and optimized execution. Their prefixes through slot 27 were, respectively,

~~~text
0 0 0 0 1 0 2 1 0 2 1 2 0 0
0 0 0 0 0 1 2 1 2 0 1 0 2 0
~~~

Original LS-44 instead has width one and label zero throughout these slots. Thus both comparisons first differ at odd slot 9. In the actual width-three shell the first forecast scores tie because every retained lower cut includes the first block. Exact independent enumeration yields the unique guard hit $0/1$ at cap 74. The label-1 upper endpoint on the greedy branch is $1091/1052253180<a_9/4$, and its guarded lower endpoint is $1079/95659380>a_9/4$. The subsequent score calls see nodes $((1,0,2),)$ and $((1,0,2),(1,0,2))$. The class-zero sum differs from original LS-44 by at least $a_9-(9/8)a_{11}>7a_9/8$ because the pointwise indicator difference has magnitude at most one. These are finite and initial-stream checks. The high-shell claims rest on the paper proofs.

| Identical in both modes | LF bytes | SHA-256 |
| --- | ---: | --- |
| Positive checker | 566 | `3209a73dcda229ee94a3a287afc0feb87c72a2aca905c3e552f735e6e1c4520f` |
| Rejected greedy | 56 | `5757fcf8bab24917da6f76ec6d80ddde9359cf50e594b6a2a1fb7bf9a4614116` |
| Guarded CLI | 28 | `453a890e98ea9914a83bb1cb9b116781e44283dd9879df0ba7e810d72361c1bd` |
| Early CLI | 28 | `eecee1de90f35cc83785b293dd83f3256b61fb078a23e095cb6e4ec892c26dba` |
| Direct comparison below | 210 | `7257989f9e09e32c7c629de71edbdc0a70716bf5e9588ff351992d5e3ece1551` |

Run the positive and negative checker commands in [Replay.md](../../notes/phase88/Measures/Replay.md). For the independent check, save the Python block below as `direct.py` at the root of the isolated extraction and run from `notes/phase88/Measures`.

~~~sh
set -eu
for mode in plain optimized; do
    if [ "$mode" = plain ]; then set --; else set -- -O; fi
    python3 -I -B "$@" selector.py 27 > "guarded-$mode"
    python3 -I -B "$@" ../../phase86/Selection/Early/selector.py Early 27 > "early-$mode"
    python3 -I -B "$@" ../../../direct.py "guarded-$mode" "early-$mode" > "direct-$mode"
done
for log in guarded early direct; do
    cmp "$log-plain" "$log-optimized"
    sha256sum "$log-plain"
done
~~~

~~~python
from fractions import Fraction as F
from itertools import islice
from math import ceil, floor, isqrt
from pathlib import Path
from runpy import run_path
from sys import argv


def require(condition, label):
    if not condition:
        raise SystemExit(label)


def a(m):
    return F(2, m * 3**m)


guarded, early = [tuple(map(int, Path(p).read_text().split())) for p in argv[1:]]
slots = range(1, 28, 2)
old = tuple(0 for m in slots if m < 3**216)
for name, reference in (("Early", early), ("LS-44", old)):
    first = next(m for m, x, y in zip(slots, guarded, reference) if x != y)
    require(first == 9 and reference[4] == 0 and guarded[4] == 1, name)
    print(f"{name} first difference {first}: {reference[4]} -> {guarded[4]}")

width, m = 3, 9
spread = F(11, 8) * a(m)
limit = 1 / (16 * a(m))
cap = isqrt(floor(limit))
hits = {F(p, q) for q in range(1, cap + 1)
        for p in range(ceil(-q * spread), floor(q * spread) + 1)}
tail = F(9, 8) * a(m + 2 * width)
require(cap == 74 and hits == {F(0)}, "guard rational")
require(a(11) + tail < a(9) / 4 < a(9) - tail, "strict guard")
require(a(9) - F(9, 8) * a(11) > F(7, 8) * a(9), "distinct W0 values")
print(f"independent cap {cap}, hit 0, greedy high {a(11)+tail}, guarded low {a(9)-tail}")

api = run_path("selector.py")
ref = api["early_reference"]()
raw_scores = ref["scores"]
seen = []
def trace_scores(r, use_early, past, node):
    seen.append((r, tuple(past), tuple(node)))
    return raw_scores(r, use_early, past, node)

ref["scores"] = trace_scores
require(tuple(islice(api["stream"](ref), 14)) == guarded, "stream and CLI")
expected = [(2, (0,)*4, (guarded[4:7],)),
            (2, (0,)*4, (guarded[4:7], guarded[7:10]))]
require(seen == expected, "later children did not use retained choices")
print(f"later greedy histories {[entry[2] for entry in seen]}")
~~~
