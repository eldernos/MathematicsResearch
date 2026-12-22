# Phase 86 B1 independent computation audit

**Verdict: pass; no computational repair required.** The audited revision is
`bb2e15c87e42a8b4333e76c8505af31daf4e732f`. The requested Selection/Early
revision is `02d7a63bfd4eadfa49100bad764a1c1d6dafa4ee`. The complete
`notes/phase86/Selection/Early` subtree is unchanged between those revisions.
In particular, the selector and replay blobs are respectively
`0e2e7128d9949377407a7ac807782d2fa69c73cf` and
`040ad99dcdfdd76fff1b1be8bb7d772bb5517ae9` at both revisions.

This audit covers the finite B1 certificate and the computational parts of the
B3 comparison. It is not a kernel verification or a complete review of the
paper proof of normality.

## Independent method

I wrote a separate exact-rational audit from the definitions in README.md and
Certificate.md. It imported neither `selector.py` nor `replay.py`. It:

- enumerated all 216 leaves and all eight starts, reconstructed every rounded
  observation, formed centered prefix vectors at leaves, averaged vectors over
  descendants before squaring, and returned all 259 node scores including the
  root;
- independently evaluated cosine and sine as direct rational Taylor sums and
  compared them with the selector's integer Horner recurrence;
- separately reconstructed every node from conditional means and cumulative
  prefixes, checked the all-ones control, and tested the incorrect
  candidate-conditional subtraction control;
- checked strict choices with exact sign-and-squaring inequalities, reconstructed
  the counterfactual third decision, and derived phase-call counts from the cut
  arities;
- summed class weights through slot 101 and independently checked dyadic and
  decimal boundary stability, complementary sums, and the binary logarithm
  enclosure.

Only after those calculations did a separate comparison import the shipped
oracle. The independent and shipped whole-tree maps agreed at **all 259 nodes**.
The canonical independent score list has SHA-256
`f6e3a4c2b4be0508a2c578268d68d84a4f2e2c267e4f00e9496aa7d9dc241b0b`.
The independent audit source has SHA-256
`ec747bf41164307475806edb94aa3a30fe08e776f8070ac9d96e96218f2c61de`;
its 5,018-byte JSON output, identical in ordinary and optimized modes, has
SHA-256 `0b4f7bbc61b69ac5317c30c9a00fecae39ebc2d8bf6daa87210a54902306a222`.

## Scores, strict choice, and later dependency

With `D=8192`, the following independently reconstructed integers are the exact
scores multiplied by `(36D)^2`, in column order 012, 021, 102, 120, 201, 210.
They agree with Certificate.md.

| Decision | 012 | 021 | 102 | 120 | 201 | 210 | Winner |
|---|---:|---:|---:|---:|---:|---:|---|
| First block | 0 | 0 | 0 | 0 | 0 | 0 | 012 |
| Second after 012 | 3433146871175 | 3060367203359 | 1838357781707 | **382179704879** | 1909556683583 | 5498286681659 | 120 |
| Third after 012,120 | 754232020127 | 686938210559 | **362122485119** | 591046621775 | 1745897971751 | 1374407128943 | 102 |
| Third after 012,012 | 4275099184871 | **2626615695503** | 4233722824271 | 6288999407183 | 3335597501735 | 4991345472215 | 021 |

Thus the actual blocks are 012, 120, 102. Changing only the second block to 012
changes the third winner to 021, so the certificate demonstrates dependence on
the realized history rather than merely three unrelated local minima. The first
positive labels are seeded by the first-block tie; the second block is the first
strict choice.

For the second, actual third, and counterfactual third decisions, the respective
root-score separations from the runner-up are approximately 20,490.380,
4,639.706, and 5,713.281 grid units. Each exceeds the required 300. The Boolean
acceptance checks used exact rational arithmetic, not these decimal displays.

## Rounding and adversarial controls

The independent checks confirmed that three Machin terms are minimally sufficient
and that degree 24 is the least permitted Taylor degree at least seven. Direct
component Taylor sums and the integer Horner recurrence agreed on all 1,728
active-tree observations; the all-ones reconstruction passed the same comparison.
Negative and nonintegral turns also respected integer-turn periodicity and floor
semantics.

The proof's rounding allowance is consistent with the implementation. The twice
Machin-approximation error, radian floor, complex exponential Taylor remainder,
and two component floors cost at most `1+1+1+2=5` grid units per observation.
Centering at most doubles this, a length-`j` prefix has error at most `10j/D`,
and the eight-prefix vector has error at most `10 sqrt(204)/D < 150/D`. Hence the
published true-score enclosures and the 300-grid-unit strictness test are valid.

Two controls are material:

- columns `(1,1,1)` give zero at every one of the 259 nodes;
- retaining the candidate in the subtracted conditional mean gives zero at every
  node, while the disclosed-past subtraction reproduces the nonzero independent
  scores.

These controls rule out the two spurious zero-tree interpretations described in
the proof. No optimality over complete leaves follows from the greedy decisions.

## Class-sum and digit certificates

Every published 64-bit integer, 128-bit integer, hexadecimal string, and 38-digit
decimal prefix was reconstructed exactly. The 128-bit values below are therefore
confirmed; their first 16 hexadecimal digits are the confirmed 64-bit values.

| Construction | Class | 128-bit floor in hexadecimal | First 38 decimal digits |
|---|---:|---|---|
| Seed | 0 | `aab40ae798800aa1e2c083c3d747e023` | `66680973200027452752422800623183911951` |
| Seed | 1 | `06522c3f35ba781948b0fcd6e9e06522` | `02469135802469135802469135802469135802` |
| Seed | 2 | `006be0d10394f6f09e7232fd42cab168` | `00164609053497942386831275720164609053` |
| Early | 0 | `b17204f549cbdd791610568144a2bd9b` | `69314604748232918442198021123223122849` |
| Early | 1 | `000011602b8752c986058ac39173baea` | `00000103567029200983819561912713133048` |
| Early | 2 | `000001a25c7c49692dcdd2532ddc7e29` | `00000009740732411515705629109881400909` |

For each partial class sum `x`, the omitted class mass is nonnegative and below
`T=3^(-101)/102`. The floors of `x` and `x+T` agree after multiplication by
`2^64`, `2^128`, and `10^38`, so the claimed half-open dyadic enclosures and digit
prefixes follow. The 64-bit floors also equal the 128-bit floors shifted right
by 64 bits.

For both constructions, each independently summed finite complementary class
pair equals the same partial total `S`. Absolute convergence then gives the
infinite complementary identities. As a second total check, with
`B=sum(1/(j2^j), j=1..200)`, exact arithmetic confirms
`S < B < B+2^(-200)/201 < S+T`. This encloses ln 2 consistently without assigning
any uncomputed tail to a particular class. The long repeated strings in Seed 1
and Seed 2 remain finite digit measurements.

## Replay and resource evidence

The exact LF subtree was archived from the audited commit and transferred to a
private temporary directory on Hail. The transferred SHA-256 values were:

- `selector.py`: `ce269a0b21f8c47cc87c1fedfcb30888a1333caf4ac60a3bdf78603fd06120dc`;
- `replay.py`: `8f128843f11498384325d3cb5590eadc294d781ebf23b1e7776c053ce0a54417`;
- `expected.txt`: `75acb4a8ab07950f70f123e3f31e2f6031f6befdfc1968bbcb4380b02e64c109`.

On Hail's AMD Ryzen 7 7730U, Linux x86-64, Python 3.14.4, both
`python3 -I -B replay.py` and `python3 -I -B -O replay.py` succeeded. Their
outputs and `expected.txt` were byte-identical: 1,737 LF bytes with the expected
SHA-256 above. The two direct selector commands also produced the documented
Seed and Early labels through slot 25.

| Run | Elapsed | User | System | Peak RSS |
|---|---:|---:|---:|---:|
| Shipped ordinary | 4.74 s | 4.73 s | 0.01 s | 14,744 KiB |
| Shipped optimized | 5.33 s | 5.32 s | 0.01 s | 17,192 KiB |
| Independent ordinary | 1.07 s | 1.06 s | 0.01 s | 18,972 KiB |
| Independent optimized | 1.19 s | 1.16 s | 0.02 s | 21,792 KiB |

These are new single-run diagnostics, not timing bounds. They are slower than
the certificate's earlier paired run and do not contradict it. Exact arity
calculations independently recovered 2,148 greedy phase calls, 44,568 calls for
the all-node local comparison, and 1,728 oracle calls per row; these are separate
passes, as Certificate.md states.

The B3 cold/streaming bound `m^(7+o(1))` and space bound `m^(2+o(1))` are
proof-derived, not extrapolations from these timings. The written count of
`N^(2+o(1))` phase visits and `N^(5+o(1))` bit work per visit gives the stated
shell exponent, and geometric summation gives the streaming statement. The
`m^(6+o(1))` label cost is amortized, with no uniform-delay claim. Fixed-expression
and digit costs similarly depend on the interval and separation arguments, not
on this toy run. I found no inconsistency between those qualifications and the
reference implementation.

## Repairs and limitations

**Precise repairs: none.** No score, choice, enclosure, digit, complementary-sum,
work-count, output-hash, or finite proof discrepancy was found.

The following limitations remain essential:

- no stage-216 search or later continuation was executed;
- the audit does not measure the asymptotic cold, streaming, expression, or digit
  costs and supplies no improved onset or limiting digit-frequency result;
- greedy strictness is not global leaf optimality, and Early's finite shell does
  not establish cancellation at that shell;
- the normality, restart, field, and separated-stratum arguments remain paper
  proofs outside this finite computation audit;
- nothing here proves normality or supplies new digits of the unchanged ln 2.
