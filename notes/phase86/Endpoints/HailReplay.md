# Phase 86 E · Hail replay of the repaired endpoint checker

**Finite certificate.** Repair base `4e36506bb18782fcc718e02d8ee2b4db455e0a22`.
The [E review replay](../../../reviews/phase86/E-review.md) concerns the
earlier checker. The following results apply to the replacement blobs.
Private Hail scratch, Linux 7.0.0-43-generic, Python 3.14.4. Only the
checker and two transcripts were required. The comparison used raw LF
Git blobs, with each process in a separate empty directory.

| File | Git blob |
| --- | --- |
| [checker.py](checker.py) | `1674caf00e09404cc382bd1f66ed7f8bff44e0cd` |
| [Full output](expected_output.txt) | `6cf8873a263c0c46de3a333e74e6652aed30b747` |
| [Quick output](expected_output_quick.txt) | `a6ff7590de0e6272f784bf17a9ddd860655e1b48` |

~~~text
00ae30343e2e19c450a55d6197c1348330a306f923f793dc54f69afc1ba0300d  checker.py
7b8d0ed86126cc319ca72e513870cb1937cc52aaeca94cf300f46b50917faff1  expected_output.txt
f5a32179d404b008ae9baebb2378bdef29aef12b064fb5fd6d817802c0560650  expected_output_quick.txt
~~~

| Command in empty child directory | Exit | Checks | Byte comparison |
| --- | --- | --- | --- |
| `python3 -I -B ../checker.py` | 0 | 64,506 | full match |
| `python3 -I -B -O ../checker.py` | 0 | 64,506 | full match |
| `python3 -I -B ../checker.py --quick` | 0 | 24,578 | quick match |
| `python3 -I -B -O ../checker.py --quick` | 0 | 24,578 | quick match |

Replay from the directory containing the three blobs on Linux.

~~~sh
set -eu
sha256sum checker.py expected_output*.txt
for mode in full quick optfull optquick; do
  mkdir "$mode"
  (
    cd "$mode"
    case "$mode" in opt*) f=-O;; *) f=;; esac
    case "$mode" in *quick) m=--quick; e=_quick;; *) m=; e=;; esac
    python3 -I -B $f ../checker.py $m > out
    cmp out "../expected_output${e}.txt"
    tail -1 out
    sha256sum out
  )
done
~~~

**Failure injection.** Separately, on Hail under `-I -B -O`, execute
the checker prefix before `def series(` and put
`e = Fr(1, 2**PREC)`. The overlapping inputs
`agree(I(0, 3*e/4), I(e/2))` raised `difference exceeds target` as
required, despite the radius sum alone being below the threshold.
The disjoint inputs `agree(I(0), I(e/2))` raised `enclosures disagree`
even though the distance was below threshold.

The integer exponent bounds use rational inequalities. The printed π²
endpoints are rounded outward. The decimal toy values are approximate.
Quick mode skips the four-atom stride sample and ζ(3) minimality search. It uses a 160-bit target, checks Cauchy coefficients through *n* = 30 and omits the row for *m*₀ = 251.
No replay establishes asymptotic normality, a selector implementation,
or a digit law for a total.

## Harmonic freezing control

This separate Hail run with `python3 -I -B -O -` returned
`1 8 9` and `2 4 9` (degree, shift, slot count). Integral comparison
encloses the logarithm as indicated. The polynomial is increasing on
the tested interval, so checking both endpoints suffices.

~~~python
from fractions import Fraction as F
N, W = 3**7, 3
H = [F(0)]
for i in range(1, 3*N+1):
    H.append(H[-1] + F(1, i))
R = H[N]
for d in (1, 2):
    h = 0
    while 2**(h+1)*R**d <= N:
        h += 1
    if not 2**h*R**d <= N < 2**(h+1)*R**d:
        raise ValueError("clock")
    P = lambda z: z**d - z**(d-1)
    count = 0
    for x in (N+100, 2*N, 3*N-100):
        B = 2*((x-h)//2)
        for i in range(W):
            m = B-1-2*i
            exact = 2**(x-m)*(P(H[m])/m + P(H[m+1])/(2*(m+1)))
            # H[x] - R <= log(x/N) <= H[x] - R + 1/N
            for z in (H[x], H[x] + F(1, N)):
                frozen = 2**(x-m)*F(3, 2*x)*P(z)
                if abs(exact-frozen) > F(10*2**(1+2*i)*(1+h+W), N):
                    raise ValueError("freeze")
            count += 1
    print(d, h, count)
~~~
