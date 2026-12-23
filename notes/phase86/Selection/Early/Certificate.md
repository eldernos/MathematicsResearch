# The first strict choice and six certified class sums

**Finite certificate.** [Definitions and proof](README.md) ·
[Implementation](selector.py) · [Independent enumeration](replay.py) ·
[Expected output](expected.txt)

## What was minimized

For the Early shell at $r=2$ put $D=8192$. For each $18\le n\le25$
compute the rational turn $3^n\sum_{m\le u}2\lambda(m)/(m3^m)$ over
odd $m$, where $u=2\lfloor n/2\rfloor+1$. Reduce modulo one.
Use three terms in each alternating arctangent series for
$16\arctan(1/5)-4\arctan(1/239)$. This is the least common positive
length with sum of weighted first omitted terms at most $1/(2D)$.
Multiply the reduced turn by twice this approximation and round down
to a multiple of $1/D$. Evaluate the complex exponential through
degree 24, the least $k\ge7$ with $7^{k+1}/(k+1)!\le1/D$.
Floor the components in units of $1/D$. There is no approximation to
$\ell$ in the projection test.

The oracle builds every one of the $6^3=216$ leaves. It computes powers
of 3 relative to each slot and uses direct Taylor sums. For each start
it subtracts the mean over leaves with the same first block for $n<24$,
or the same first two blocks otherwise. It then sums these centered
values over each prefix at each leaf, and averages those vectors over
all descendants of each node **before** taking squared norms. The
local implementation instead uses only the two conditional completions
needed at a start and a Horner recurrence. All 258 non-root scores agree.
The all-ones row gives zero at every node of a second oracle run.
Point-mass centering would incorrectly give the same zero tree for
the active test.

The table gives **exact** scores times $(36D)^2$. Block two is the
first strict comparison. The last column changes only the middle block
of the history, holding the first at 012.

| Trial | First | Second after 012 | Third after 012,120 | Third after 012,012 |
|---|---:|---:|---:|---:|
| 012 | 0 | 3433146871175 | 754232020127 | 4275099184871 |
| 021 | 0 | 3060367203359 | 686938210559 | **2626615695503** |
| 102 | 0 | 1838357781707 | **362122485119** | 4233722824271 |
| 120 | 0 | **382179704879** | 591046621775 | 6288999407183 |
| 201 | 0 | 1909556683583 | 1745897971751 | 3335597501735 |
| 210 | 0 | 5498286681659 | 1374407128943 | 4991345472215 |

**Robustness to exact phases.** Each observation has error at most
$5/D$ by the Machin error, radian flooring, Taylor remainder on $[0,7]$
and component flooring, costing $1,1,1,2$ grid units respectively.
Averaging cannot enlarge this bound, so each forecast of a centered
prefix of length $j$ has error at most $10j/D$. The norm of the vector
of forecasts changes by at most $10\sqrt{204}/D<150/D$, since
$\sum_{j=1}^8j^2=204$. For **every** entry $a$ in the table, the true
score lies between

~~~math
\left(\frac{\max(0,\sqrt a/36-150)}{D}\right)^2
\quad\text{and}\quad
\left(\frac{\sqrt a/36+150}{D}\right)^2 .
~~~

In each strict column the two smallest square roots divided by 36
differ by more than 300. The replay checks this by squaring with a
sign check. The first block ties exactly by the lower disclosure rule.
Thus unrounded phases also produce the displayed winners. No optimality
over complete leaves is implied by greedy selection.

## Enclosures

Each string below is the hexadecimal expansion of an integer $k_{128}$
padded to 32 places. Its first 16 characters give $k_{64}$.
For $p=64,128$ the certified class enclosure is
$[k_p/2^p,(k_p+1)/2^p)$, so the strings also give the binary digit
prefixes in groups of four. Decimal strings are the first 38 digits
after the decimal point.

| Class | Hexadecimal | Decimal |
|---|---|---|
| Seed 0 | aab40ae798800aa1e2c083c3d747e023 | 66680973200027452752422800623183911951 |
| Seed 1 | 06522c3f35ba781948b0fcd6e9e06522 | 02469135802469135802469135802469135802 |
| Seed 2 | 006be0d10394f6f09e7232fd42cab168 | 00164609053497942386831275720164609053 |
| Early 0 | b17204f549cbdd791610568144a2bd9b | 69314604748232918442198021123223122849 |
| Early 1 | 000011602b8752c986058ac39173baea | 00000103567029200983819561912713133048 |
| Early 2 | 000001a25c7c49692dcdd2532ddc7e29 | 00000009740732411515705629109881400909 |

Through slot 101 the only nonzero labels are visible through 25.
For each partial sum $x$, summing over **all** integer slots above 101
bounds the missing part by $T=3^{-101}/102$. The floors of $x$ and
$x+T$ agree after scaling by each of $2^{64},2^{128},10^{38}$.
The replay sums the complementary slots independently and checks that
each pair adds exactly to the same partial total $S$. The infinite
sum over all classes equals $\ell$ by absolute convergence. For a
second check use $B=\sum_{j=1}^{200}1/(j2^j)$ from $-\log(1-1/2)$.
The binary series encloses $\ell$ between $B$ and $B+2^{-200}/201$,
both strictly inside $(S,S+T)$. Classes beyond 2 may contribute in the
tail. The long apparent repetitions in Seed 1 and 2 are finite prefixes.

## Replay and work

From the repository root with LF checkout, on Hail, run

~~~sh
set -eu
cd notes/phase86/Selection/Early
python3 -I -B selector.py Seed 25
python3 -I -B selector.py Early 25
/usr/bin/time -f 'ordinary %e s %U user %S sys %M KiB' python3 -I -B replay.py >plain &
a=$!
/usr/bin/time -f 'optimized %e s %U user %S sys %M KiB' python3 -I -B -O replay.py >opt &
b=$!
wait "$a"
wait "$b"
cmp plain opt
cmp plain expected.txt
sha256sum plain opt
~~~

The two direct commands emit the following labels in odd-slot order.

~~~text
0 1 2 0 0 0 0 0 0 0 0 0 0
0 0 0 0 0 1 2 1 2 0 1 0 2
~~~

Hail replay used a private temporary directory and the subtree from
`d736817ea28c3b5f9d68fd9a6f841ee3b170a645`, exported with
`git -c core.autocrlf=false archive --format=tar HEAD:notes/phase86/Selection/Early`
at that revision. A first export converted the fixture to CRLF. The
two programs agreed then, but byte comparison with that copy failed.
The LF export matched in both modes. The archive extractor warned of
an approximately eight-second timestamp skew. Output was 1,737 LF
bytes with SHA-256
`75acb4a8ab07950f70f123e3f31e2f6031f6befdfc1968bbcb4380b02e64c109`.

One paired run on AMD Ryzen 7 7730U, Linux x86-64, Python 3.14.4,
gave 4.10 s elapsed, 4.08 s user and 14,492 KiB peak RSS ordinary,
4.22 s elapsed, 4.20 s user and 17,108 KiB peak RSS optimized. The
greedy shell uses 2,148 phase calls, the local comparison across all
nodes 44,568, the oracle 1,728 per row. These counts describe separate
passes. The replay also tests the schedule changes, old-column arity,
signed coefficients, malformed templates, splice seams and negative
turns. It executes no full stage-216 search. The finite work supplies
no timing estimate for that continuation or evidence of limiting
digit frequencies.
