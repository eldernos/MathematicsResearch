# Finite windows that control every later prefix

**Kernel-verified arithmetic instance.** Write the binary expansions of 1, 2, 3, … one after another, giving 1 10 11 100 101 …. Let *B*(*N*) be the number of ones minus the number of zeros in the expansions of all positive integers below *N*. Then *B*(1) = 0 and, for every *n* ≥ 1,

```math
B(2n)=2B(n)+1,\qquad B(2n+1)=B(n)+B(n+1).
```

If *pn* ≤ *qB*(*n*) for every integer *n* in [*N*₀, 2*N*₀], where *N*₀ and *q* are positive, then *pm* ≤ *qB*(*m*) for **every** integer *m* ≥ *N*₀. Checking the integer cutoffs from 171 through 342 proves, for all *m* ≥ 171,

```math
\frac{85}{171}\,m\le B(m)\le m-1.
```

Equality holds on the left at *m* = 171, and on the right whenever *m* is a power of two. The finite observation supplies the constant 85/171 and the recurrence carries it forward.

The recurrence is proved from the binary expansions in [Phase89PersistenceBinary.lean](../../../NormalityChecker/Phase89PersistenceBinary.lean). Appending a digit to the expansion of *n* changes its excess of ones by +1 or −1, and these changes cancel when both extensions 2*n* and 2*n* + 1 are included. The missing expansion of zero leaves the constant +1. The odd case uses both *n* and *n* + 1, so the checked window includes its right endpoint 2*N*₀.

## Cutoffs inside an integer

Let *e* be the excess of ones over zeros in a prefix of length *M*. If the prefix contains the expansions of all positive integers below 2ˢ⁺¹, then

```math
(s+1)\,|e|\le 4M.
```

This holds at every later digit cutoff, including one inside an integer (`binary_digit_balance`), and it does not use a certificate. It gives digit frequency 1/2 in the limit as a written consequence. A second theorem, `ones_exceed_zeros`, uses the window from 43 through 86 to show that *e* > 0 at every digit cutoff after the expansion of 42. The start 43 comes from the proof. In the finite scan below, *e* > 0 already holds at every nonempty cutoff.

## General persistence theorems

These are implications in [Phase89Persistence.lean](../../../NormalityChecker/Phase89Persistence.lean). *E* is any real sequence on the natural numbers.

**Weighted update.** For a decidable property of positions, let *P*(*N*) be its frequency among the first *N* positions and *P*(*N*, *M*) its frequency among the next *M*. For *N* > 0 and every *M* ≥ 0,

```math
P(N+M)-P(N)=\frac{M}{N+M}\bigl(P(N,M)-P(N)\bigr).
```

`frequency_envelope` gives the resulting extreme values and `opposite_futures` attains both of them. `abs_windowFreq_succ_sub_le` bounds a one-step change by 1/(*N* + 1).

**All later lengths.** `all_prefix_persistence` has these premises, each required for every *n* ≥ *N*₀ > 0 where *n* occurs.

- *E*(2*n*) ≤ *E*(*n*) + η(*n*), and *E*(*n* + 1) ≤ *E*(*n*) + 1/(*n* + 1).
- η is nonincreasing from *N*₀ onward, and every finite sum of η(2ⁱ*N*₀) over 0 ≤ *i* < *j* is at most *T*.
- *E*(*n*) ≤ *B* at every integer of the closed window [*N*₀, 2*N*₀].

Its conclusion, for every *m* ≥ *N*₀, is

```math
E(m)\le B+T+\frac{1}{N_0}.
```

The remaining implications are as follows.

| Theorem | Changed premise | Conclusion |
| --- | --- | --- |
| `scale_envelope` | Even step *E*(2*n*) ≤ ρ*E*(*n*) + η(*n*). Odd step uses the larger of *E*(*n*) and *E*(*n* + 1). Any ρ ≥ 0 | *E*(*m*) ≤ *a*(*j*) on the shell from 2ʲ*N*₀ to 2ʲ⁺¹*N*₀, when *a*(0) bounds the window and ρ*a*(*j*) + η(2ʲ*N*₀) ≤ *a*(*j* + 1) |
| `contraction_persistence` | 0 ≤ ρ < 1, and ε ≥ 0 bounds η(*N*₀) + 1/(2*N*₀ + 1) | *E*(*m*) ≤ ρʲ*B* + ε/(1 − ρ) on that shell |
| `log_square_persistence` | *N*₀ ≥ 2, *C* ≥ 0, η(*n*) = *C*/(log *n*)² with natural logarithm | *T* = *C*/(log *N*₀)² + *C*/(log 2 · log *N*₀) |
| `retained_mass` | *A* is nondecreasing and *A*(2ʲ*N*₀) ≥ *c*2ʲ*N*₀ for every *j*, with *c* ≥ 0 | *A*(*m*) ≥ *cm*/2 for every *m* ≥ *N*₀ |

The proof halves *m* until it enters the initial window. An odd length costs at most 1/(2*n* + 1), and the sum of these costs over the scales is at most 1/*N*₀. For the logarithmic error, consecutive terms are bounded by a telescoping difference of reciprocals.

**What is discharged.** The arithmetic instance applies `scale_envelope` with *E*(*n*) = −*B*(*n*)/*n*, ρ = 1 and η = 0. Its transfer premises follow from the two exact identities. The Lipschitz, contraction, logarithmic and retained-mass theorems have no arithmetic instance here. Applying them to another number requires its transfer estimate, with a known onset and constants.

## The certificate

A record in [Phase89Certificate.lean](../../../NormalityChecker/Phase89Certificate.lean) holds four numbers, namely the start *N*₀, the claimed state *B*(*N*₀), and the numerator and denominator of the slope. The checker recomputes the state from the first integer, requires a positive start and denominator, and tests the slope at each integer cutoff in the closed window. `SlopeCertificate.check_sound` proves the state and the bound at all later integer cutoffs from acceptance alone. No field mentions a value beyond the window. `SlopeCertificate.check_sound_digits` transfers the bound to a cutoff inside an integer at the cost of one expansion.

| Start | Certified slope | Distance below 1/2 | Digits used through the window |
| ---: | ---: | ---: | ---: |
| 6 | 5/11 | 1/22 | 33 |
| 43 | 21/43 | 1/86 | 475 |
| 171 | 85/171 | 1/342 | 2,567 |

A window starting at *N*₀ uses 2*N*₀ + 1 cutoffs, *O*(*N*₀ log *N*₀) digit steps, and a running state of *O*(log *N*₀) bits.

## Controls

The proofs are in [Phase89CertificateControls.lean](../../../NormalityChecker/Phase89CertificateControls.lean).

| Weakened input | Exact failure |
| --- | --- |
| Prefix only | Any prefix extends by all ones or all zeros, attaining opposite extremes |
| Certified digits followed by *M* ≥ 21 zeros | The excess is at most 0, and the string is no longer a prefix of the integer word |
| Dyadic endpoints of a constructed word | Frequency 1/2 at 2ʲ⁺¹ and 2/3 at 3·2ʲ⁺¹ for every *j* ≥ 0 |
| Powers of two for the integer word | 8*B*(2ᵏ) ≥ 7·2ᵏ for every *k* ≥ 3, while *B*(11) = 5. The full window rejects slope 7/8 |
| Transfer valid only after an uncertified onset | A sequence equals 0 on the window and 1 at every later index |
| Dropping the +1 from an upper bound | The largest ratio *B*(*n*)/*n* on [3, 6] is 3/4, while *B*(8)/8 = 7/8 |
| Altered records | Slope 1/2 in place of 21/43, state 20 or 22 in place of 21, zero denominator and zero start are rejected |

The prefix and its zero continuation agree on all certified digits. The field that separates them is the transfer law for every later integer.

## Comparison and scope

- [Phase 88](../../phase88/Discrepancy/Lean.md) bounds the gap from maximum discrepancy using spaced displacement hits. It assumes a gap budget and has an onset that depends on those inputs. The result here has an explicit onset and no analytic premise, and it concerns one digit count of one word.
- `concatExcess_bounds` gives 0 ≤ *B*(*m*) ≤ *m* − 1 with no window. The certificate improves only the lower constant.
- Sums of binary digits over initial segments have a classical exact theory due to Trollope and Delange, and concatenated integers go back to Champernowne. No novelty is claimed for the recurrence or the digit balance. No literature search was made for this note.
- The word is treated as a list of digits. No theorem here identifies it with the expansion of a real number, and none concerns longer words, interval discrepancy or normality.
- Nothing here supplies a transfer estimate for π, *e*, ln 2, ln 3, √2, arctan(1/2) or the golden ratio. No benchmark status changes.
- Decimal inputs, rational enclosures, carries from real approximations and orbit intervals from contract G1 are outside these modules.

## Replay

The base is `44e76ecf6e7057de095171fda54229e70e298da3` and the toolchain is Lean 4.36.0. The Hail scratch directory received a `cp -a --reflink=auto` copy of `.lake` from `~/p88-coord-bfd69d25/final-dee9ec83ea`. The modules import only Mathlib and each other. From a checkout with that cache run

```sh
set -eu
export PATH="$HOME/.elan/bin:$PATH"
modules=(Phase89Persistence Phase89PersistenceBinary Phase89Certificate
  Phase89CertificateControls)
for m in "${modules[@]}"; do
  lake env lean -DwarningAsError=true \
    -o ".lake/build/lib/lean/NormalityChecker/$m.olean" "NormalityChecker/$m.lean"
done
{
  echo 'import NormalityChecker.Phase89CertificateControls'
  echo 'open NormalityChecker.Phase89Persistence'
  for m in "${modules[@]}"; do
    sed -nE 's/^theorem ([^ :({\[]+).*/#check @\1\n#print axioms \1/p' \
      "NormalityChecker/$m.lean"
  done
} > Phase89Audit.lean
lake env lean -DwarningAsError=true Phase89Audit.lean > Phase89Audit.log
for m in "${modules[@]}"; do lake env leanchecker -v "NormalityChecker.$m"; done
sha256sum Phase89Audit.log NormalityChecker/Phase89*.lean
```

The four fatal-warning compilations and four `leanchecker` replays exited with status 0. The audit covers all 53 public theorems. Every axiom set is contained in `propext`, `Classical.choice` and `Quot.sound`. The finite checks use `decide +kernel`, which adds no axiom.

| File | SHA-256 with LF line endings |
| --- | --- |
| Phase89Persistence.lean | 54094a6ebb2eb93a501ae8b825858efba8637bb9170930974dc4e7b91008ebc3 |
| Phase89PersistenceBinary.lean | 52679eeeac62b5e6a4ccab747fc5050b82be2704a4aa6feb00b608b4906ff782 |
| Phase89Certificate.lean | d1feb8bf6441dde8b506c4e2fd3c0c13fe1518c5390d085b067d15b753ce7532 |
| Phase89CertificateControls.lean | 5f438660a643f9fe254b5d0e417ba1210e648c318ada983c9db440263ab40b0e |
| Phase89Audit.log | df0ee19539cf21b769d548d51c227540128f0e688486860ab3ccf6ef19bfc783 |

**Finite computation.** A separate Python program built the literal digit string of the integers below 4096, with 45,057 digits. It checked both recurrences for 1 ≤ *n* < 2048, the accepted and rejected records, the later slopes through 4096, the digit balance at each eligible cutoff for 0 ≤ *s* ≤ 11, and the dyadic control for 0 ≤ *j* ≤ 9. Runs with `python3 -I -B` and `python3 -I -B -O` exited with status 0 and gave identical output. The program lives in the scratch directory and is not committed, since this task was limited to the Lean modules and this note.
