# Phase 86 · B/C · Independent review of separation transfers

**Verdict: ACCEPT.** At the transfer commit, the C separation and digit
bounds for zero-background LS-44 do transfer to Seed, Early, Wide and
WideFast under the stated hypotheses. Seed uses a rational translation
on the unchanged LS-44 run. Early uses the restart lemma and the fact
that every C cutoff already starts after stage 729. Wide and WideFast
use their own slot forecasts, full means and LS-47 decoder, not C’s
cube-root constants. Single-endpoint bounds for one ordinary logarithm
or for π are unconditional. Mixed endpoint lists remain conditional on
a supplied separation budget. The isolated checker replay matches in
both Python modes. No mathematical repair is required. Nothing here
decides digits of unchanged ln 2, ln 3, π, π² or ζ(3), and no benchmark
status changes.

| Item | Value |
| --- | --- |
| Verification head | `b4f8c415b87d75e10f5dc73d489cce14a7f101f4` (tree `f97070c4528cf186aa23de27eb8515505ead4a59`) |
| Transfer commit | `e80f37e4b876cffdd6f5c4ed1ae9bcb335521675` (tree `b94e8d12cffa8e0e74f053e42c019a3b1a7d5868`) |
| Transfer parent | `4e36506bb18782fcc718e02d8ee2b4db455e0a22` |
| Note base pin | `02472f79a3478797ef51a2d3c4df86a4dc789519` (tree `25323220890a97a2dfd8170cd3dd0f6d221bf7e4`) |
| Separation tree at transfer | `2dcf38c6812f0667ff8d557bbffdf4790c981b8c` |
| C input Separation tree | `2122d3fbf30cad7ab5d69b62c11ac6eae2b5cf97` |
| Early tree | `b34ced9485791e97d1a04a135a055663a9f7b6ce` |
| Wide tree | `92d98111fb8dfd187b195aaf4e67387d4c27e4dc` |
| Selection tree | `c88e3534deafee598113bdff3d0c64bf19b41615` |
| Reviewed files | [Transfers.md](../../notes/phase86/Separation/Transfers.md) · [transfers.py](../../notes/phase86/Separation/transfers.py) · [transfers_expected.txt](../../notes/phase86/Separation/transfers_expected.txt) |
| Instructions | [AGENTS.md](../../AGENTS.md) · [dispatch C and Wave 2 B+C](../../docs/phase86-dispatch.md) |
| Write scope | This file only |

This is a fresh mathematical review. A previous challenge of the same
transfer stopped without a report. `e80f37e4` is an ancestor of
`b4f8c415`, and the Separation and Selection trees are identical at
those two commits. Cross-model review is not independent human peer
review. Finite computations establish only the finite facts they print.
The transferred statements remain **Paper proof**, using the already
reviewed B1, B2 and C paper proofs as inputs.

## 0. Pins and compared sources

| File | Blob at `e80f37e4` |
| --- | --- |
| Transfers.md | `8b35a6021dfa7af3dd13cce634dec14d4b87f820` |
| transfers.py | `e376ed46bb5f3ec640303684065511cb4a102a7d` |
| transfers_expected.txt | `675e2aa079e972f8afb867b9afb996bfda376ae8` |
| Separation/README.md | `2a99e2730893bf18f539df4df38d1db60dd7d70a` |
| Separation/Log.md | `53a50312883ac724743fed9295214d0b00287579` |
| Early/README.md | `8fafcf05085cb7f2cf186ecbf32180ebaf8dfa14` |
| Early/Interface.md | `08ed787b1d7cd46c400867b53f618a93c4836e5b` |
| Wide/README.md | `9c0c681db253469c24c05883263b62de9c933c15` |
| Wide/Interface.md | `9e26bef8a618cbb983f54c8d9195992efd21f179` |

The C input tree `2122d3fb` is exactly the Separation tree at the
[C recheck](C-recheck-1.md) pin `4398667f` and at the transfer parent.
The Early and Wide trees named in Transfers.md §7 match `02472f79` and
`e80f37e4`. Wide §§1–4 are the text accepted by the
[B2 mathematical review](B2-review.md); the later Wide diff through
`02472f79` is the schoolbook and incremental-history repair required by
the [B2 cost review](B2-cost.md). Early §5 already records the
[B1 review](B1-review.md) correction that births of labels 1 and 2 are
not the LS-44 births. The [B1 computation audit](B1-computation.md)
certifies the Early shell-two labels used below.

## 1. Challenge table

| Obligation | Verdict | Evidence |
| --- | --- | --- |
| Compatible pins of B1, B2 and C | Pass | Trees and ancestor checks in §0 |
| Seed schedule and LS-44 history | Pass | Seed edits only the returned labels of slots 1, 3, 5 |
| Seed affine translation and height | Pass | Δ ∈ V, clearing 1215, height 1247 for unit columns |
| Early history, extra column, restart at 729 | Pass | Early §§2–4 and C’s onset `r_0 ≥ 729` |
| Wide/WideFast schedules and clocks | Pass | Own widths, least assigned radix, `r_f` on WideFast |
| Wide cutoff constants versus §§2–4 | Pass | Independent reconstruction of Z and the full average |
| Single ordinary logarithm or π | Pass | Hermite extension of Log.md |
| Mixed endpoint lists | Pass as a conditional statement | §2 of the note |
| Digit precision, quotients, near-length onset | Pass | Box `16A`, translated Seed pair, restarted Early pair |
| Effective constants and unary lengths | Pass | Total-degree LS-47 encoding; primitive recursion |
| Isolated Hail replay, both modes | Pass | 407 LF bytes, matching hashes |
| Original constants, Lean, benchmark change | Not claimed | Transfers.md §§0 and 6 |

## 2. Schedules and histories

The four selectors are not identified. Seed runs zero-background LS-44
with its own past and then returns labels 0, 1, 2 at slots 1, 3, 5.
Early forces zeros through slot 7, uses width 3 on shell 2, then resumes
the LS-44 rule on the realized past, reading three columns while width
is two and returning to unmodified LS-44 from stage 729. Wide and
WideFast use `N = 3^r` with widths
`max(1, max_{i≤r} floor(i/J_i))` and `max(1, floor(r/96))`. Direct
evaluation gives first width two at stages 4 and 192. Slot 1 has label
0 on every stream. These are the schedules in the B interfaces.

C’s bound is a theorem about the LS-44 stream. It may be applied to
Seed only after translating the polynomial back to that stream. It may
be applied to Early only after checking that the LS-44 restoration
estimates survive the new history. It may not be copied onto Wide:
the width, test family, grid, decoder and full-mean conversion are
different. Transfers.md keeps those three routes separate and asserts
no mixed tuple across selectors.

The B1 open question, whether C’s height inflation survives the Seed
translation, is exactly the Seed calculation in §3 below.

## 3. Seed: affine translation

The only changed slots are 3 and 5, with weights `2/81` and `2/1215`.
For a frozen integer row the displacement is

```math
\Delta = \frac{30(v_1-v_0)+2(v_2-v_0)}{1215}.
```

This lies in the column-difference space. Rank zero forces `Δ = 0`.
Translation by `Δ` is therefore an automorphism of the affine chart,
with inverse translation by `−Δ`. Complementary indicators keep
`x+y = L` after the actual Seed shift. An off-chart shift of one
coordinate can destroy that relation, and `(x+c)^2 − x^2` need not be
rational. The note correctly translates the input, not the output.

For columns of height at most `A`, each coordinate of `1215 Δ` is an
integer of absolute value at most `64A`. Clearing therefore produces
an integer polynomial of height at most `S(1215+64A)^D`. For distinct
leaves the columns are unit vectors, so each coordinate of `1215 Δ`
has absolute value at most 32 and the tighter factor `1247 = 1215+32`
is valid. An independent expansion of `(1215 x_0 − 32)(1215 x_1 + 30)`
has one-norm `1 552 515 ≤ 1247^2`. Since `1215 < 2^{11}`, dividing the
C bound at the new height costs `11D` bits. The table exponent
`B(d, D, S 1247^D, I) + 11D` is therefore a valid uniform majorant.
The same clearing applied to both components of a quotient, with the
splice chosen after clearing, is the correct Seed input to the digit
argument.

C already recorded this finite-edit route. The new step is the checked
height and the comparison with B1’s actual Seed labels.

## 4. Early: restart and C’s onset

Early’s shell-two blocks are 012, 120, 102. Forcing the middle block to
012 changes the last winner to 021, as the B1 certificate records.
From stage 3 the LS-44 cuts resume on that past. Labels through 101
are therefore the shell-two labels together with later zeros, which is
all the finite `W_0` prefix needs.

The restart lemma supplies the centered `2/r` estimate, the exact
lower-cut intercept, the common shell-start slope, and truncation from
the current shell onward, uniformly in a frozen history whose labels
fit the current width. C’s restoration uses precisely those charges.
Every call to C’s `M` has

```math
K_0 \ge (4bgZ)^8 > 9, \qquad r_0 \ge K_0^3 \ge 729,
```

so the Early restart at 729 is already inside C’s onset. From 729 the
algorithm is LS-44 on the Early past, and `floor(r^{1/3}) ≥ 9`, so the
cube-root parameters agree with LS-44. The transferred exponent is
therefore the same `B(d,D,H,I)`, or `B_L` when `L` is present. There
is no claim that Early and LS-44 eventually share labels or embedded
fields. Labels 1 and 2 appear early, so LS-49’s birth hypothesis H4
still does not apply; the separation bound itself does not use those
birth scales.

## 5. Wide coordinates, clocks and the explicit cutoff

The note uses Wide §§1–2: one label stream, ordinary radices, the
paired weight at 5, and periodic residues on Wide only. WideFast keeps
`j ≤ 239` and requires a supplied onset `r_f` for subclass (1) on the
whole stack. Projection onto independent rows gives the rational
parametrization

```math
X_s = C_s y_s + (1-C_s R_s) v_{s,a} S_s.
```

A full-rank block has no endpoint offset, even if the anchor is
nonzero. Remaining offsets become coefficient variables. Clearing and
the payment `bl(||C||_1 16^{deg C})` are valid because every listed
endpoint has absolute value less than 16.

The descent chooses a remaining source of least assigned radix, a
nonzero partial, and a directional derivative along an actual
difference through `J`. Dropping an absent radix before that choice is
necessary: the polynomial `x_2 − x_2 + x_3` otherwise has no witness
on the required source.

The cutoff in §3 is a new majorant of Wide (4)–(6), not a reuse of
C’s `M`. With `δ = 1/(4Y)` and `c_q ≤ 16`, the displayed

```math
C_* = 10^7 p Q^6 (b+4)(1+D_*+4Y)·17
```

majorizes Wide’s mesh constant. The budget onset `J_r ≥ 64^3` gives
centered product cost at most `10/r^2`. The inequalities
`q^{2L_w} ≤ √N` and `L_w ≤ r` follow from `J_r ≥ 24 Q M` on Wide and
from `239^{12} < 3^{96}` on WideFast. The slope comparison
`2 d A U (T+1)/r ≤ 1/(2Y)` follows from `r_0 ≥ 4 d A U (T+1) Y`.
The residual is zero for ordinary tests and at most `1/(6bg)` for
periodic tests with `M = 6 b g p P_0`. The remaining charges fit in
`Z/√w`:

- mesh `M C_* √L_w / w ≤ 2 M^2 C_* / √w`;
- `E_1 ≤ 768 D_* Q^3 r / √N` after `s ≤ 2r`, `L ≤ r` and `N ≥ r^4`;
- sampling `1/w + √(B_*/w)`;
- omissions at most `(8Q+2) r / N`;
- restoration `B_r`, `F_r` and `20(1+3L)/D`.

Then `w ≥ (6 b g Z)^2` gives shell error `1/(3bg)`. At most
`Q 3^{r_0}+1` starts precede the tested shells, and the tested scales
sum to at most `3 α m / 2`. For `m ≥ 2g(Q 3^{r_0}+1)` the full average
has modulus at most `1/g`. The default onset is enormous, including
`2^{2^{J_*}}`, but it is an explicit integer. The optional search for
the first admissible width is also effective.

For the linear example `x+1` the reconstructed values are
`C_* = 51 307 020 000 000` and `Z = 102 614 062 966 532`, matching the
note. The unary template occupies 20 bits inside the 28-bit cap. The
LS-47 header with only `L` occupies 7 bits.

WideFast singleton stacks of `d` distinct source-label pairs satisfy
(1) from `r_f = 96 max(1, d^2)`, because then `w ≥ d^2` and
`w^d ≤ 2^{16w}`. The finite counter-example at `w = 96 · 2^{40}` has
residue size `2^{20}` and fails every allowed modulus. That is a
coverage failure, not a normality statement.

## 6. Single endpoints and mixed coefficients

The integer and ln 2 base cases are C and Log.md. For one ordinary
logarithm `z = log(u/v)` in lowest terms, the factors `u e^{−α} − v`
replace `2 e^{−α} − 1`. The empty-subset coefficient is nonzero modulo
`u` when `gcd(u,v)=1`. For π, the even integer polynomial
`P(ix) P(−ix)` is separated at `iπ` by factors `e^{−α}+1`, whose
zero-sum coefficients are positive, and one divides by
`|P(−π)| ≤ (D+1) H 4^D`. The remainder comparison is the Log.md chain
with `B` in place of `3^D`. The resulting `Λ(D,H)` is primitive
recursive and does not search at the endpoint value.

The checker’s two collision controls are the scaled roots of
`x(x^2−1)` at `u/v = 3/2` and of `(x^2+1)^2`. The zero-subset
coefficients are 13 and 6. In the first case `13 ≡ (−2)^3 (mod 3)`.
In the second every listed coefficient is 1.

A finite list of endpoints is not given an unconditional joint
`Λ`. The note asks for a separation bound on every nonzero integer
polynomial value in that list, or for decisions on the finitely many
coefficient tests actually used. Formal collection is correctly
refused as a substitute: the radix-3 logarithm minus twice its
period-one total is the recorded example. This matches dispatch C’s
requirement that coefficients in a larger field expose their own
separation cost.

## 7. Digit precision and effective constants

Quotient evaluation uses the projected Wide coordinates, the
translated Seed pair on the old stream, or the restarted Early pair.
The Wide tail envelope `16 A 2^{−h}` matches the slot-weight bound in
Wide §2. With truncation through `l + 6 + bl(A)`, that tail is at most
`2^{−l−2}`. The enclosure choice
`l = t + 2β + bl(2C(1+V))` is the C argument with `V = S(16A)^D` on
Wide and `V = S A^D` on Seed and Early.

A nearest integer produces a nonzero cleared polynomial, so every
radix boundary is decided once the working precision exceeds the
corresponding separation. Rational outputs use exact division.
Several endpoints still need a rationality decision.

For a nonconstant image the note first removes absent blocks by
matching coefficients, avoiding a substitution such as `x y / y`.
The derivative numerator has degree `2D` and height `4 A D S^2`.
The LS-44 splice and product-rule jets are unchanged. The run
comparison `h/4` against `3h/16` for `h ≥ 8` is the C argument. The
resulting near-single-length precision is a sufficient cutoff, not a
first-digit theorem.

The cost sentences inherit B1’s `n^{7+o(1)}` evaluation on Seed and
Early and the repaired Wide counts `n^{3+σ+o(1)}`. Those are
asymptotic bounds in numerical precision, with enormous fixed
constants from the separation onset. No polynomial cost in the bit
length of the precision is claimed.

All displayed exponents are built from bounded arithmetic, factorials,
bit length and a finite degree unrolling. They do not call a selector
or search at the value being separated.

## 8. Finite certificate

The checker uses only the proved initial labels: Seed `{3:1, 5:2}`,
Early `012120102` on slots 9 through 25, Wide slot 83 with label 1
from the identity first block of shell 4, and WideFast zeros through
101. An independent rational reconstruction of the same prefixes
gives the four floors of `10^{41}/W_0` printed in Transfers.md §7.
For Wide, the tail after slot 83 still straddles a reciprocal
boundary; exactly one of slots 85 and 87 then has label 0, and the
bounds `W_0 ≥` prefix + weight(87) and
`W_0 ≤` prefix + weight(85) + tail(87) resolve the floor without the
next decision.

These floors are finite prefix facts. They do not certify a late
selector decision or an infinite separation statement.

## 9. Isolated Hail replay

The working tree stores the checker files with CRLF. The git blobs
are LF and match the hashes printed in the note. I extracted those
blobs, copied only `transfers.py` and `transfers_expected.txt` over
private SSH into a mode-restricted temporary directory on Hail, ran
both isolated modes, and deleted the directory. Python 3.14.4 was
used. No WSL.

```sh
python3 -I -B transfers.py >plain
python3 -I -B -O transfers.py >opt
cmp plain opt
cmp plain transfers_expected.txt
sha256sum transfers.py plain opt transfers_expected.txt
```

Both processes exited 0. The outputs were byte-identical to each
other and to the fixture.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| transfers.py | 4762 | `fdfc893365bfc535516b3885e884c92c040ede023dbae6dcdc72fbe0768e14fb` |
| transfers_expected.txt | 407 | `965e53ee44d62b703f19ba6917614cd1b60a791d4525cce95cbacfd023c43e49` |
| plain | 407 | `965e53ee44d62b703f19ba6917614cd1b60a791d4525cce95cbacfd023c43e49` |
| opt | 407 | `965e53ee44d62b703f19ba6917614cd1b60a791d4525cce95cbacfd023c43e49` |

Changing the Wide floor’s last digit from 5 to 4 failed comparison
against both outputs. The checker raises `ArithmeticError` rather
than using `assert`, so `-O` is not a silent weakening.

A second isolated Hail directory ran an independent floor script that
imports nothing from the reviewed checker. Both modes printed the
same four floors and `INDEP_OK`. That script’s SHA-256 was
`de07b5affbbcd43a37a8856afc4a69cce9677cbcb84aad448f2479b8f5e9691a`.
Its 206-byte output had SHA-256
`77d0fb83e8bee3877526f69c580abdc0cb40a1c72c6240cd8da3061ce04bacf9`.

## 10. Minimum repairs

None. The following distinctions are already in the note and should
be kept: Seed translates on the old run; Early restarts; Wide uses
its own cutoff; mixed endpoints stay conditional; finite floors are
finite; cross-model review is not independent human peer review.

Optional clarifications, not required for the verdict: the table
factor 1247 is the unit-column bound, while `1215+64A` is the
general-column bound; the checker assumes the B1 and Wide identity
labels rather than recomputing a late selector.

## 11. Limitations

I used the written B1, B2 and C paper proofs and their existing
reviews. I reconstructed the Seed height, the Early onset comparison,
the Wide `Z` account, the single-endpoint Hermite constants and the
digit-precision reductions. I did not rerun a late LS-44, Early, Wide
or WideFast selector, extract digits of a constructed value, or
formalize the transfer in Lean. The enormous default onsets remain
impractical. A theorem about these constructed subsums is not a digit
theorem for the unchanged totals.
