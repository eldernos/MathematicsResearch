# Running the mathematical toolbox

The toolbox takes finite inputs, emits JSON and uses Python 3.11 or later. Run it from a repository checkout with the standard library. The stationary command uses the exact Phase 29 verifier in the same script directory. Integer counts and rational outputs are exact. Entropy fields ending in `_approx` use floating-point logarithms. [Tool source](../../scripts/research_tools.py) · [Tests](../../scripts/test_research_tools.py)

## Finite digit measurements

```sh
python3 -B scripts/research_tools.py digits 00101101 --radix 2 --width 3 --orbit-precision 4
```

There are seven complete pair starts. The pair `01` occurs three times, and the pair collision probability is `15/49`. The exact extreme discrepancy of the five four-digit orbit approximations is `7/20`. For any number with the supplied eight initial digits, the tool encloses the discrepancy of its first five shifts in `[9/40, 19/40]`.

The counts overlap and normalize by the number of complete starts. The program reports digits, pairs and the requested width. Digits use `0` through `9` and uppercase `A` through `Z`. With precision *p* each truncated point differs from its true point by at most *b*⁻ᵖ in the ordinary unit interval. Enlarging or shrinking an interval at both ends gives a discrepancy error at most 2*b*⁻ᵖ. The count of shifts is the number of supplied digits minus *p* plus one. The input has at most 100,000 digits, with word width at most 32 and orbit precision at most 256. These are finite sample statistics. [Common-model conventions](../phase29/distributional-constraint-synthesis.md#1-a1-symbolic-common-model-framework)

## Exact stationary certificates

Save the following JSON as `stationary.json`.

```json
{
  "radix": 2,
  "width": 2,
  "bounds": [{"word": "01", "lower": "1/4"}],
  "law": {"00": "1/2", "01": "1/4", "10": "1/4"},
  "claim": {
    "type": "minimum", "word": "10", "value": "1/4",
    "equalities": [0, 1], "inequalities": [1]
  }
}
```

```sh
python3 -B scripts/research_tools.py stationary stationary.json
```

The tool verifies the exact minimum `1/4` for `10`. Stationary flow makes the masses of `01` and `10` equal, and the supplied law realizes equality in the bound.

Use `{"type": "feasible"}` to check just the proposed law. Use `{"type": "infeasible", "equalities": [...], "inequalities": [...]}` to check an exact Farkas contradiction without a proposed law. A cylinder bound uses a word of length at most the width and exactly one of `lower` and `upper`. Omitted full-width words in the law have zero mass. Multiply the normalization equation first, followed by the incoming-minus-outgoing flow equations in lexical order. The final flow equation is redundant and omitted. Supply the inequality multipliers in input order. Upper bounds are negated to the verifier's greater-than-or-equal convention. Coefficients and weights are integers or rational strings. The verifier accepts at most 256 full-width words and 128 cylinder bounds. A feasible stationary law certifies compatibility of the stated finite constraints. An arithmetic application also needs a proof that the prescribed orbit satisfies those constraints on a common limit. [GF-76 certificate and stationary extension](../phase29/distributional-constraint-synthesis.md#3-a3-exact-rational-lp-dual-certificate-engine--stationary-markov-extension)

## Rational frontiers

```sh
python3 -B scripts/research_tools.py frontier --example ln2 --levels 4 --width 2
```

At level two the available bounds permit `10` and `11` as the first two binary digits. The four lower approximations give the combined enclosure `[661/960, 721/960]`. More levels can resolve a word whose allowed list has two entries.

The `ln2` example uses the first *k*+2 Taylor terms at level *k*. Its remaining tail is at most 2⁻ᵏ⁻²/( *k*+3), within the required half-place budget. The `cycle` example uses the exact rational 1/3 as a lower approximation at every level. The `champernowne` example uses successive truncations of the concatenation of positive integers in binary, a normal control. These enclosures are supplied by the constructions. A custom input is a JSON array of 2 through 256 rational lower approximations *q*ₖ in nondecreasing order. Its hypothesis is that a common real lies in the closed interval from *q*ₖ to *q*ₖ + *b*⁻ᵏ⁻¹ at each level. The tool intersects all enclosures, returns each exact scaled residual band and lists the possible prefix corrections and words. The endpoint convention uses the canonical radix expansion (terminating digits at an exact boundary). The tool certifies digits for every real in the resulting enclosure. [Convergence dynamics and calibrations](../phase30/README.md)

## Arrivals and carries

```sh
python3 -B scripts/research_tools.py arrivals --example squarefree --length 4 --stretch 1
```

In this example two unit arrivals meet at column one. They produce an integer carry. The terminating fractional digits are `0110`, and the exact sum with its integer part is `11/8`.

The `ordinary` coefficients count divisors. The `squarefree` coefficients count squarefree divisors. A custom input supplies a JSON array of nonnegative integer coefficients *a*₁ through *a*ₘ. The finite sum is Σ *a*ⱼ *b*⁻ˢʲ, where *s* is the stretch. Each nonzero raw coefficient digit is tagged with its source. The program reports coincident columns, groups arrivals, propagates carries to the left and checks equality of the reconstructed and direct sums exactly. At most 512 coefficients are allowed, each below 10³², with *ms* ≤ 2048. An infinite Lambert expansion can have additional carries from its tail. [Many-source arithmetic](../phase34/many-source.md) · [Exact carry proofs](../phase34/spacer-and-carry.md)

Run `python3 -B -m unittest discover -s scripts -p test_research_tools.py -v` to reproduce the tool checks.

## Rational-affine word transfer

```sh
python3 -B scripts/phase35_affine_transfer.py --certificate 2 1 3 0 3 1
```

The arguments are the radix, slope numerator, slope denominator, rational shift, target length and target index. This example targets `001` in *x*/3. It finds a source cylinder of length 17 and index 8968. Its three branch rows have delays 3, 8 and 13. A complete source occurrence in any finite window forces the target inside that window, with charge at most three. The program verifies the images of both source endpoints by exact arithmetic. Run it without arguments for the finite replay suite. The command is bounded to small explicit certificates. The existence theorem applies to arbitrary fixed rational parameters. [Transfer proof and applications](affine-transfer.md#finite-rational-certificate) · [Certificate program](../../scripts/phase35_affine_transfer.py)

## Cap-with-overflow carry and borrow closure

```sh
python3 -B scripts/research_tools.py closure --mode carry --radix 2 --raw-cap 4 --carry-cap 2 --input closure.json
```

The `closure` subcommand checks exact rational conservation and dual feasibility for capped raw/carry transition laws (`--mode carry`) and the 8-state signed-borrow transducer (`--mode signed-borrow`). The split-cap overflow identities (`S1` raw overflow and `S2` carry overflow) mirror the kernel-verified lemmas in `NormalityChecker/CarryClosure.lean`. It verifies finite-cap stationary constraints and dual bounds; establishing the corresponding asymptotic bounds on an actual arithmetic orbit requires a separate proof. [Constraint closure note](../phase36/constraint-closure.md) · [Lean formalization](../../NormalityChecker/CarryClosure.lean)
